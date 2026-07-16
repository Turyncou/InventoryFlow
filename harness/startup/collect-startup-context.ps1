param(
    [string]$OutputPath = ".codex/cache/startup-context.md",
    [string]$InventoryPath = "docs/standards/project-tool-inventory.md",
    [int]$Depth = 2
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

function Add-Line {
    param(
        [System.Text.StringBuilder]$Builder,
        [string]$Line = ""
    )
    [void]$Builder.AppendLine($Line)
}

function Get-ToolVersion {
    param(
        [string]$Name,
        [string[]]$VersionArgs
    )

    $command = Get-Command $Name -ErrorAction SilentlyContinue
    if (-not $command) {
        return [pscustomobject]@{
            Name = $Name
            Path = ""
            Version = "not found"
        }
    }

    $version = "found"
    try {
        $previousPreference = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        try {
            $output = & $Name @VersionArgs 2>&1 | Select-Object -First 3
        }
        finally {
            $ErrorActionPreference = $previousPreference
        }
        if ($output) {
            $version = ($output -join " ").Trim()
        }
    }
    catch {
        $version = "found; version command failed: $($_.Exception.Message)"
    }

    return [pscustomobject]@{
        Name = $Name
        Path = $command.Source
        Version = $version
    }
}

function Get-ProjectSignal {
    param(
        [string]$Label,
        [string]$Path
    )

    return [pscustomobject]@{
        Label = $Label
        Path = $Path
        Present = Test-Path -LiteralPath $Path
    }
}

function Get-DirectoryOverview {
    param([int]$MaxDepth)

    $skip = @(".git", ".idea", ".codex/cache", "node_modules", "target", "build", ".gradle")
    $rootLength = $RepoRoot.Path.Length
    $items = Get-ChildItem -Force -Recurse -Depth $MaxDepth |
        Where-Object {
            $relative = $_.FullName.Substring($rootLength).TrimStart("\", "/")
            $relativeForMatch = $relative -replace "\\", "/"
            foreach ($entry in $skip) {
                if ($relativeForMatch -eq $entry -or $relativeForMatch.StartsWith("$entry/")) {
                    return $false
                }
            }
            return $true
        } |
        Sort-Object FullName |
        Select-Object -First 200

    foreach ($item in $items) {
        $relative = $item.FullName.Substring($rootLength).TrimStart("\", "/")
        if ($item.PSIsContainer) {
            "dir  $relative"
        }
        else {
            "file $relative"
        }
    }
}

$tools = @(
    (Get-ToolVersion "git" @("--version")),
    (Get-ToolVersion "codex" @("--version")),
    (Get-ToolVersion "java" @("-version")),
    (Get-ToolVersion "javac" @("-version")),
    (Get-ToolVersion "mvn" @("-version")),
    (Get-ToolVersion "gradle" @("--version")),
    (Get-ToolVersion "node" @("--version")),
    (Get-ToolVersion "npm" @("--version")),
    (Get-ToolVersion "pnpm" @("--version")),
    (Get-ToolVersion "docker" @("--version")),
    (Get-ToolVersion "python" @("--version")),
    (Get-ToolVersion "pwsh" @("--version"))
)

$signals = @(
    (Get-ProjectSignal "root Maven" "pom.xml"),
    (Get-ProjectSignal "app Maven" "app/pom.xml"),
    (Get-ProjectSignal "root Gradle" "build.gradle"),
    (Get-ProjectSignal "app Gradle" "app/build.gradle"),
    (Get-ProjectSignal "Node package" "package.json"),
    (Get-ProjectSignal "Docker Compose" "docker-compose.yml"),
    (Get-ProjectSignal "Codex config" ".codex/config.toml"),
    (Get-ProjectSignal "Codex hooks" ".codex/hooks.json"),
    (Get-ProjectSignal "Git hooks" ".githooks"),
    (Get-ProjectSignal "Role agents" ".agents/agents"),
    (Get-ProjectSignal "Project skills" ".agents/skills"),
    (Get-ProjectSignal "Harness scripts" "harness")
)

$builder = [System.Text.StringBuilder]::new()
Add-Line $builder "# Startup Context Snapshot"
Add-Line $builder
Add-Line $builder "Generated: $(Get-Date -Format o)"
Add-Line $builder "Repository: $($RepoRoot.Path)"
Add-Line $builder "User: $env:USERNAME"
Add-Line $builder "Machine: $env:COMPUTERNAME"
Add-Line $builder "OS: $([System.Environment]::OSVersion.VersionString)"
Add-Line $builder "PowerShell: $($PSVersionTable.PSVersion)"
Add-Line $builder
Add-Line $builder "This file is a local cache. Do not treat it as stable project truth."
Add-Line $builder "Stable project tool knowledge lives in ``$InventoryPath``."
Add-Line $builder
Add-Line $builder "## Installed Tools"
Add-Line $builder
Add-Line $builder "| Tool | Path | Version |"
Add-Line $builder "| --- | --- | --- |"
foreach ($tool in $tools) {
    $path = if ($tool.Path) { $tool.Path } else { "-" }
    $version = ($tool.Version -replace "\|", "/")
    Add-Line $builder "| $($tool.Name) | $path | $version |"
}
Add-Line $builder
Add-Line $builder "## Project Signals"
Add-Line $builder
Add-Line $builder "| Signal | Path | Present |"
Add-Line $builder "| --- | --- | --- |"
foreach ($signal in $signals) {
    Add-Line $builder "| $($signal.Label) | $($signal.Path) | $($signal.Present) |"
}
Add-Line $builder
Add-Line $builder "## Directory Overview"
Add-Line $builder
Add-Line $builder '```text'
foreach ($line in Get-DirectoryOverview $Depth) {
    Add-Line $builder $line
}
Add-Line $builder '```'
Add-Line $builder
Add-Line $builder "## Recommended Startup Reads"
Add-Line $builder
Add-Line $builder "- ``AGENTS.md``"
Add-Line $builder "- ``docs/plans/development-progress.md``"
Add-Line $builder "- ``docs/harness/context-map.md``"
Add-Line $builder "- ``docs/harness/user-commands.md``"
Add-Line $builder "- ``$InventoryPath``"
Add-Line $builder "- Task-specific documents routed by the context map"

$resolvedOutput = Join-Path $RepoRoot $OutputPath
$outputDirectory = Split-Path -Parent $resolvedOutput
if (-not (Test-Path -LiteralPath $outputDirectory)) {
    New-Item -ItemType Directory -Force -Path $outputDirectory | Out-Null
}

Set-Content -LiteralPath $resolvedOutput -Value $builder.ToString() -Encoding UTF8
Write-Output "[InventoryFlow startup] Wrote startup context: $resolvedOutput"
