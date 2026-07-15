param(
    [string]$Requirement = "",
    [string]$FeatureName = "",
    [string]$ReleaseBranch = "",
    [string]$TaskId = "",
    [string]$WorkName = "",
    [switch]$NoBranch,
    [switch]$AllowDirty
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

if ([string]::IsNullOrWhiteSpace($Requirement)) {
    throw "Requirement is required. Use -Requirement `"your requirement`"."
}

if ([string]::IsNullOrWhiteSpace($FeatureName)) {
    throw "FeatureName is required. Use -FeatureName `"stable-feature-name`"."
}

function Invoke-Git {
    param([string[]]$Arguments)
    & git @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "git $($Arguments -join ' ') failed with exit code $LASTEXITCODE"
    }
}

function Get-Slug {
    param([string]$Value)
    $slug = $Value.ToLowerInvariant() -replace "[^a-z0-9]+", "-"
    $slug = $slug.Trim("-")
    if ([string]::IsNullOrWhiteSpace($slug)) {
        return "requirement"
    }
    return $slug
}

function Get-NextTaskId {
    $subjects = & git log --all --pretty=format:%s 2>$null
    $max = 0
    foreach ($subject in $subjects) {
        if ($subject -match "TurInv-(\d+)") {
            $value = [int]$Matches[1]
            if ($value -gt $max) {
                $max = $value
            }
        }
    }
    return "TurInv-{0:D3}" -f ($max + 1)
}

function Test-BranchExists {
    param([string]$Branch)
    & git rev-parse --verify --quiet $Branch *> $null
    if ($LASTEXITCODE -eq 0) {
        return $true
    }
    & git rev-parse --verify --quiet "origin/$Branch" *> $null
    return $LASTEXITCODE -eq 0
}

function Switch-Branch {
    param([string]$Branch)
    & git rev-parse --verify --quiet $Branch *> $null
    if ($LASTEXITCODE -eq 0) {
        Invoke-Git @("switch", $Branch)
        return
    }
    & git rev-parse --verify --quiet "origin/$Branch" *> $null
    if ($LASTEXITCODE -eq 0) {
        Invoke-Git @("switch", "-c", $Branch, "--track", "origin/$Branch")
        return
    }
    throw "Branch does not exist: $Branch"
}

if (-not $AllowDirty) {
    $dirty = & git status --porcelain
    if ($dirty) {
        throw "Working tree is not clean. Commit, stash, or rerun with -AllowDirty."
    }
}

$collector = Join-Path $PSScriptRoot "collect-startup-context.ps1"
& $collector

if ([string]::IsNullOrWhiteSpace($TaskId)) {
    $TaskId = Get-NextTaskId
}

$slug = Get-Slug $FeatureName
$featureBranch = "feature/$slug"
if ([string]::IsNullOrWhiteSpace($WorkName)) {
    $workBranch = "work/$TaskId-$slug"
}
else {
    $workBranch = "work/$(Get-Slug $WorkName)"
}

$initialBranch = (& git branch --show-current).Trim()

if (-not $NoBranch) {
    if (Test-BranchExists $featureBranch) {
        Switch-Branch $featureBranch
    }
    else {
        $baseBranch = $ReleaseBranch
        if ([string]::IsNullOrWhiteSpace($baseBranch)) {
            if ($initialBranch -like "release/*") {
                $baseBranch = $initialBranch
            }
            else {
                throw "Feature branch $featureBranch does not exist. Provide -ReleaseBranch release/<version> or run from a release/* branch."
            }
        }
        if ($baseBranch -notlike "release/*") {
            throw "ReleaseBranch must be release/*, got: $baseBranch"
        }
        Switch-Branch $baseBranch
        Invoke-Git @("switch", "-c", $featureBranch)
    }

    if (Test-BranchExists $workBranch) {
        Switch-Branch $workBranch
    }
    else {
        Invoke-Git @("switch", "-c", $workBranch)
    }
}

$planDirectory = Join-Path $RepoRoot "docs\plans\requirements"
if (-not (Test-Path -LiteralPath $planDirectory)) {
    New-Item -ItemType Directory -Force -Path $planDirectory | Out-Null
}

$planPath = Join-Path $planDirectory "$TaskId-$slug.md"
$now = Get-Date -Format o
$currentBranch = (& git branch --show-current).Trim()

$content = @"
# Requirement Development Start

Generated: $now

## Requirement

$Requirement

## Branches

- Feature branch: `$featureBranch`
- Work branch: `$workBranch`
- Current branch after command: `$currentBranch`
- Initial branch: `$initialBranch`

## Startup Context

- Local snapshot: `.codex/cache/startup-context.md`
- Stable tool inventory: `docs/standards/project-tool-inventory.md`

## Required Reading

- `AGENTS.md`
- `docs/harness/context-map.md`
- `docs/domain/domain-rules.md`
- `docs/domain/invariants.md`
- `docs/domain/state-machine.md`
- `docs/engineering/technical-guidelines.md`
- `docs/engineering/verification.md`

## Next Steps

- Clarify acceptance criteria and non-goals.
- Choose the responsible role agent.
- Write or update feature design under `docs/design/`.
- Implement on the work branch only.
- Run verification before MR.
- Run self-learning review after feature completion.
"@

Set-Content -LiteralPath $planPath -Value $content -Encoding UTF8

Write-Output "[InventoryFlow requirement] Task: $TaskId"
Write-Output "[InventoryFlow requirement] Feature branch: $featureBranch"
Write-Output "[InventoryFlow requirement] Work branch: $workBranch"
Write-Output "[InventoryFlow requirement] Plan: $planPath"
