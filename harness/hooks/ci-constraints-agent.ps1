param(
    [switch]$Staged
)

$ErrorActionPreference = "Stop"
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
    $PSNativeCommandUseErrorActionPreference = $false
}

function Write-Agent {
    param([string]$Message)
    Write-Host "[InventoryFlow CI agent] $Message"
}

function Get-RepoRoot {
    $root = git rev-parse --show-toplevel 2>$null
    if (-not $root) {
        throw "Not inside a Git repository."
    }
    return (Resolve-Path $root).Path
}

function Get-ChangedWorkflowFiles {
    param([switch]$Staged)
    if ($Staged) {
        $files = @(cmd.exe /d /c "git diff --cached --name-only --diff-filter=ACMRT 2>nul")
    } else {
        $files = @(cmd.exe /d /c "git diff --name-only --diff-filter=ACMRT 2>nul"; cmd.exe /d /c "git ls-files --others --exclude-standard 2>nul")
    }
    return @($files | Where-Object {
        ($_ -like ".github/workflows/*.yml" -or $_ -like ".github/workflows/*.yaml") -and
        (Test-Path -LiteralPath $_)
    })
}

function Add-Finding {
    param(
        [System.Collections.Generic.List[string]]$Findings,
        [string]$File,
        [string]$Message
    )
    $Findings.Add("${File}: $Message") | Out-Null
}

function Test-CiWorkflowConstraints {
    param([string[]]$Files)
    $findings = [System.Collections.Generic.List[string]]::new()

    foreach ($file in $Files) {
        $text = Get-Content -Raw -LiteralPath $file
        if ($text -notmatch '(?m)^\s*name\s*:') {
            Add-Finding $findings $file "Workflow must declare a name."
        }
        if ($text -notmatch '(?m)^\s*on\s*:') {
            Add-Finding $findings $file "Workflow must declare triggers with an on: block."
        }
        if ($text -notmatch '(?m)^\s*permissions\s*:') {
            Add-Finding $findings $file "Workflow must declare least-privilege permissions."
        }
        if ($text -match '(?m)^\s*permissions\s*:\s*write-all\s*$') {
            Add-Finding $findings $file "Workflow must not use permissions: write-all."
        }
        if ($text -match '(?m)^\s*pull_request_target\s*:') {
            Add-Finding $findings $file "Do not use pull_request_target without explicit harness approval."
        }
        if ($text -match 'git\s+push\s+origin\s+(main|master)') {
            Add-Finding $findings $file "Workflow must not push directly to main/master."
        }
        if ($text -match '--dangerously-bypass-approvals-and-sandbox') {
            Add-Finding $findings $file "Workflow must not bypass Codex approvals or sandboxing."
        }
        if ($text -match '(?i)(password|secret|token|api[_-]?key)\s*:\s*["''][^"'']+["'']') {
            Add-Finding $findings $file "Workflow appears to contain an inline secret; use repository secrets."
        }
    }

    if ($findings.Count -gt 0) {
        Write-Agent "CI constraint check found $($findings.Count) issue(s):"
        $findings | ForEach-Object { Write-Host "  $_" }
        exit 1
    }

    Write-Agent "CI workflow constraints passed for $($Files.Count) file(s)."
}

try {
    $repoRoot = Get-RepoRoot
    Set-Location $repoRoot
    $workflowFiles = Get-ChangedWorkflowFiles -Staged:$Staged
    if ($workflowFiles.Count -eq 0) {
        Write-Agent "CI constraint check skipped: no changed GitHub workflow files."
        exit 0
    }
    Test-CiWorkflowConstraints $workflowFiles
} catch {
    Write-Host "[InventoryFlow CI agent] checks failed: $($_.Exception.Message)"
    exit 1
}
