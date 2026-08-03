param(
    [ValidateSet("quick", "syntax", "security", "functional", "pre-commit", "commit-msg", "pre-push", "stop")]
    [string]$Mode = "quick",
    [string]$CommitMessagePath = ""
)

$ErrorActionPreference = "Stop"
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
    $PSNativeCommandUseErrorActionPreference = $false
}

function Write-Check {
    param([string]$Message)
    Write-Host "[InventoryFlow hook] $Message"
}

function Get-RepoRoot {
    $root = git rev-parse --show-toplevel 2>$null
    if (-not $root) {
        throw "Not inside a Git repository."
    }
    return (Resolve-Path $root).Path
}

function Assert-InRepo {
    param([string]$RepoRoot)
    $current = (Resolve-Path (Get-Location)).Path
    if (-not $current.StartsWith($RepoRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Current directory is outside repository root: $current"
    }
}

function Get-ChangedFiles {
    param([switch]$Staged)
    if ($Staged) {
        return @(cmd.exe /d /c "git diff --cached --name-only --diff-filter=ACMRT 2>nul")
    }
    return @(cmd.exe /d /c "git diff --name-only --diff-filter=ACMRT 2>nul"; cmd.exe /d /c "git ls-files --others --exclude-standard 2>nul")
}

function Assert-BranchPolicy {
    param([switch]$ForPush)
    $taskPattern = "(TurInv|TurFro)-\d+"
    $branch = (git branch --show-current).Trim()
    if (-not $branch) {
        throw "Detached HEAD is not allowed for autonomous work."
    }
    if ($branch -in @("master", "main")) {
        throw "Agents must not commit or push directly on $branch."
    }
    if ($ForPush) {
        if ($branch -notmatch "^(work|bugfix|feature|release)/") {
            throw "Push branch must be work/*, bugfix/*, feature/*, or release/*. Current: $branch"
        }
    } elseif ($branch -match "^release/" -and (Test-Path -LiteralPath (git rev-parse --git-path MERGE_HEAD))) {
        Write-Check "Release merge commit allowed on $branch."
    } elseif ($branch -notmatch "^(work|bugfix)/") {
        throw "Repository changes must be committed from work/* or bugfix/* branches. Current: $branch"
    }
    if ($branch -match "^feature/") {
        if ($branch -notmatch "^feature/$taskPattern-[a-z0-9][a-z0-9-]*$") {
            throw "Feature branches must be named feature/<TurInv|TurFro>-###-<feature-name>. Current: $branch"
        }
    }
    if ($branch -match "^work/") {
        if ($branch -notmatch "^work/$taskPattern-[a-z0-9][a-z0-9-]*(-extra)?$") {
            throw "Work branches must be named work/<TurInv|TurFro>-###-<feature-name> or work/<TurInv|TurFro>-###-<feature-name>-extra. Current: $branch"
        }
        if ($branch -match "-v\d+$") {
            throw "Do not use version suffixes for parallel work branches. Use the -extra suffix for the second work branch."
        }
    }
    if ($branch -match "^bugfix/") {
        if ($branch -notmatch "^bugfix/$taskPattern-[a-z0-9][a-z0-9-]*$") {
            throw "Bugfix branches must reuse the owning feature task number: bugfix/<TurInv|TurFro>-###-<feature-name>-<bug-name>. Current: $branch"
        }
    }
    if ($branch -match "^(work|bugfix)/") {
        $containsHead = @(git branch --contains HEAD --format "%(refname:short)" 2>$null)
        $featureContains = @($containsHead | Where-Object { $_ -match "^feature/" })
        $otherDevelopmentContains = @($containsHead | Where-Object { $_ -match "^(work|bugfix)/" -and $_ -ne $branch })
        if ($featureContains.Count -eq 0 -and $otherDevelopmentContains.Count -gt 0) {
            throw "work/* and bugfix/* branches must be created from the matching feature/* branch. Containing development branch(es): $($otherDevelopmentContains -join ', ')"
        }
    }
    Write-Check "Branch policy ok: $branch"
}

function Assert-CommitMessage {
    param([string]$Path)
    if (-not $Path -or -not (Test-Path -LiteralPath $Path)) {
        throw "Commit message file was not provided."
    }
    $message = Get-Content -Raw -Encoding UTF8 -LiteralPath $Path
    $lines = @($message -split "\r?\n")
    $allowedTypes = "feat|fix|test|docs|ci|build|refactor|style|perf|chore"
    if ($lines.Count -lt 1 -or $lines[0] -notmatch "^(TurInv|TurFro)-\d+\s+($allowedTypes)\s+`".+`"$") {
        throw 'Commit subject must match: <TurInv|TurFro>-[task-number] <type> "change summary"'
    }
    $reasonLabel = "$([char]0x539f)$([char]0x56e0):"
    $changeLabel = "$([char]0x6539)$([char]0x52a8):"
    $impactLabel = "$([char]0x5f71)$([char]0x54cd):"
    foreach ($label in @($reasonLabel, $changeLabel, $impactLabel)) {
        if (-not ($lines | Where-Object { $_.StartsWith($label) })) {
            throw "Commit message must include reason/change/impact lines using the required Chinese labels."
        }
    }
    Write-Check "Commit message format ok."
}

function Test-JsonFiles {
    param([string[]]$Files)
    $jsonFiles = @($Files | Where-Object { $_ -like "*.json" -and $_ -notmatch "(^|[\\/])package-lock\.json$" })
    $lockFiles = @($Files | Where-Object { $_ -match "(^|[\\/])package-lock\.json$" })
    if ($lockFiles.Count -gt 0) {
        Write-Check "JSON check delegated to npm: package-lock.json skipped for Windows PowerShell compatibility."
    }
    if ($jsonFiles.Count -eq 0) {
        Write-Check "JSON check skipped: no changed JSON files."
        return
    }
    foreach ($file in $jsonFiles) {
        if (Test-Path -LiteralPath $file) {
            Get-Content -Raw -LiteralPath $file | ConvertFrom-Json | Out-Null
            Write-Check "JSON ok: $file"
        }
    }
}

function Test-CodexPolicy {
    if (Test-Path -LiteralPath ".codex/config.toml") {
        $config = Get-Content -Raw -LiteralPath ".codex/config.toml"
        $usesDangerFullAccess = $config -match '(?m)^\s*sandbox_mode\s*=\s*"danger-full-access"\s*$'
        $usesApprovalPrompts = $config -match '(?m)^\s*approval_policy\s*=\s*"on-request"\s*$'
        if ($usesDangerFullAccess -and -not $usesApprovalPrompts) {
            throw ".codex/config.toml may use danger-full-access only with approval_policy = `"on-request`"."
        }
        if ($config -match "--dangerously-bypass-approvals-and-sandbox") {
            throw "Do not configure Codex to bypass approvals and sandboxing."
        }
    }
    Write-Check "Codex policy ok."
}

function Test-SecurityPatterns {
    param([string[]]$Files)
    $patterns = @(
        "AKIA[0-9A-Z]{16}",
        "-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
        "(?i)(api[_-]?key|secret|password)\s*=\s*['""][^'""]{12,}['""]"
    )
    foreach ($file in $Files) {
        if (-not (Test-Path -LiteralPath $file)) { continue }
        if ((Get-Item -LiteralPath $file).Length -gt 1048576) { continue }
        $text = Get-Content -Raw -LiteralPath $file -ErrorAction SilentlyContinue
        foreach ($pattern in $patterns) {
            if ($text -match $pattern) {
                throw "Potential secret detected in $file. Review before committing."
            }
        }
    }
    Write-Check "Security pattern check ok: $($Files.Count) file(s) scanned."
}

function Invoke-JavaSyntaxStyleAgent {
    param(
        [switch]$Staged,
        [switch]$Compile
    )
    $script = "harness/hooks/java-syntax-style-agent.ps1"
    if (-not (Test-Path -LiteralPath $script)) {
        throw "Java syntax/style agent script is missing: $script"
    }
    $args = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $script)
    if ($Staged) { $args += "-Staged" }
    if ($Compile) { $args += "-Compile" }
    Write-Check "Running Java syntax/style agent."
    powershell @args
    if ($LASTEXITCODE -ne 0) {
        throw "Java syntax/style agent failed with exit code $LASTEXITCODE."
    }
}

function Invoke-CiConstraintsAgent {
    param([switch]$Staged)
    $script = "harness/hooks/ci-constraints-agent.ps1"
    if (-not (Test-Path -LiteralPath $script)) {
        throw "CI constraints agent script is missing: $script"
    }
    $args = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $script)
    if ($Staged) { $args += "-Staged" }
    Write-Check "Running CI constraints agent."
    powershell @args
    if ($LASTEXITCODE -ne 0) {
        throw "CI constraints agent failed with exit code $LASTEXITCODE."
    }
}

function Invoke-FrontendStandardsAgent {
    param([switch]$Staged)
    $script = "harness/hooks/frontend-standards-agent.ps1"
    if (-not (Test-Path -LiteralPath $script)) { throw "Frontend standards agent script is missing: $script" }
    $args = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $script)
    if ($Staged) { $args += "-Staged" }
    Write-Check "Running frontend standards agent."
    powershell @args
    if ($LASTEXITCODE -ne 0) { throw "Frontend standards agent failed with exit code $LASTEXITCODE." }
}

function Invoke-FunctionalChecks {
    Invoke-JavaSyntaxStyleAgent -Compile
    if (Test-Path -LiteralPath "app/mvnw.cmd") {
        Push-Location app
        try {
            Write-Check "Running .\mvnw.cmd test"
            .\mvnw.cmd test
            if ($LASTEXITCODE -ne 0) {
                throw "Maven tests failed with exit code $LASTEXITCODE."
            }
        } finally {
            Pop-Location
        }
        return
    }
    if (Test-Path -LiteralPath "app/pom.xml") {
        Push-Location app
        try {
            Write-Check "Running mvn test"
            mvn test
            if ($LASTEXITCODE -ne 0) {
                throw "Maven tests failed with exit code $LASTEXITCODE."
            }
        } finally {
            Pop-Location
        }
        return
    }
    Write-Check "No app Maven project found; functional check skipped."
}

function Invoke-ReleaseDocumentationCheck {
    $script = "harness/hooks/release-documentation-check.ps1"
    if (-not (Test-Path -LiteralPath $script)) {
        throw "Release documentation check script is missing: $script"
    }
    Write-Check "Running release documentation check."
    powershell -NoProfile -ExecutionPolicy Bypass -File $script
    if ($LASTEXITCODE -ne 0) {
        throw "Release documentation check failed with exit code $LASTEXITCODE."
    }
}

try {
    $repoRoot = Get-RepoRoot
    Set-Location $repoRoot
    Assert-InRepo $repoRoot
    Write-Check "Starting $Mode checks."

    switch ($Mode) {
        "commit-msg" {
            Assert-CommitMessage $CommitMessagePath
        }
        "pre-commit" {
            Assert-BranchPolicy
            $files = Get-ChangedFiles -Staged
            Test-JsonFiles $files
            Test-CodexPolicy
            Invoke-JavaSyntaxStyleAgent -Staged
            Invoke-CiConstraintsAgent -Staged
            Invoke-FrontendStandardsAgent -Staged
            Test-SecurityPatterns $files
        }
        "pre-push" {
            Assert-BranchPolicy -ForPush
            Test-CodexPolicy
            $pushBranch = (git branch --show-current).Trim()
            if ($pushBranch -match "^release/") {
                Invoke-ReleaseDocumentationCheck
            }
        }
        "syntax" {
            $files = Get-ChangedFiles
            Test-JsonFiles $files
            Test-CodexPolicy
            Invoke-JavaSyntaxStyleAgent
            Invoke-CiConstraintsAgent
            Invoke-FrontendStandardsAgent
        }
        "security" {
            $files = Get-ChangedFiles
            Test-CodexPolicy
            Test-SecurityPatterns $files
        }
        "functional" {
            Invoke-FunctionalChecks
        }
        "stop" {
            $files = Get-ChangedFiles
            Test-JsonFiles $files
            Test-CodexPolicy
            Invoke-JavaSyntaxStyleAgent
            Invoke-CiConstraintsAgent
            Invoke-FrontendStandardsAgent
            Test-SecurityPatterns $files
            Invoke-FunctionalChecks
        }
        default {
            $files = Get-ChangedFiles
            Test-JsonFiles $files
            Test-CodexPolicy
            Test-SecurityPatterns $files
        }
    }

    Write-Check "$Mode checks passed."
} catch {
    Write-Host "[InventoryFlow hook] $Mode checks failed: $($_.Exception.Message)"
    exit 1
}
