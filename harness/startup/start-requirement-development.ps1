param(
    [string]$Requirement = "",
    [string]$FeatureName = "",
    [string]$FeatureBranch = "",
    [string]$ReleaseBranch = "",
    [string]$TaskId = "",
    [ValidateSet("auto", "TurInv", "TurFro")]
    [string]$TaskPrefix = "auto",
    [switch]$ExtraWork,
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

function Get-TaskPrefixFromText {
    param([string]$Value)

    # Keep the regex source ASCII-safe so Windows PowerShell can parse it under
    # legacy code pages while still matching Chinese frontend terms.
    if ($Value -match "(?i)(frontend|front-end|ui|ux|browser|page|screen|component|react|vue|angular|playwright|storybook|\u9875\u9762|\u524d\u7aef|\u754c\u9762|\u7ec4\u4ef6|\u6d4f\u89c8\u5668|\u53ef\u89c6\u5316|\u64cd\u4f5c\u53f0)") {
        return "TurFro"
    }
    return "TurInv"
}

function Get-TaskPrefix {
    if (-not [string]::IsNullOrWhiteSpace($TaskId) -and $TaskId -match "^(TurInv|TurFro)-\d+$") {
        return $Matches[1]
    }
    if ($TaskPrefix -ne "auto") {
        return $TaskPrefix
    }
    return Get-TaskPrefixFromText "$Requirement $FeatureName"
}

function Get-NextTaskId {
    param([string]$Prefix)

    $subjects = & git log --all --pretty=format:%s 2>$null
    $max = 0
    foreach ($subject in $subjects) {
        if ($subject -match "$Prefix-(\d+)") {
            $value = [int]$Matches[1]
            if ($value -gt $max) {
                $max = $value
            }
        }
    }
    return "$Prefix-{0:D3}" -f ($max + 1)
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

function Remove-OriginPrefix {
    param([string]$Branch)
    return (($Branch -replace "^remotes/origin/", "") -replace "^origin/", "").Trim()
}

function Get-BranchList {
    param([string]$Pattern)

    $branches = @()
    $raw = & git branch --all --list $Pattern
    $raw += & git branch --all --list "remotes/origin/$Pattern"
    foreach ($line in $raw) {
        $name = ($line -replace "^\*", "").Trim()
        if ([string]::IsNullOrWhiteSpace($name)) {
            continue
        }
        if ($name -like "remotes/origin/HEAD*") {
            continue
        }
        $branches += (Remove-OriginPrefix $name)
    }
    return $branches | Sort-Object -Unique
}

function Get-FeatureSlugFromBranch {
    param([string]$Branch)

    $name = (Remove-OriginPrefix $Branch) -replace "^feature/", ""
    return ($name -replace "^(TurInv|TurFro)-\d+-", "")
}

function Get-TaskIdFromBranch {
    param([string]$Branch)

    if ($Branch -match "(TurInv|TurFro)-(\d+)") {
        return "$($Matches[1])-$($Matches[2])"
    }
    return ""
}

function Get-Tokens {
    param([string]$Value)

    $normalized = $Value.ToLowerInvariant() -replace "[^a-z0-9]+", " "
    return @($normalized.Split(" ", [System.StringSplitOptions]::RemoveEmptyEntries) |
        Where-Object { $_.Length -ge 3 } |
        Sort-Object -Unique)
}

function Get-TokenSimilarity {
    param(
        [string]$Left,
        [string]$Right
    )

    $leftTokens = @(Get-Tokens $Left)
    $rightTokens = @(Get-Tokens $Right)
    if ($leftTokens.Count -eq 0 -or $rightTokens.Count -eq 0) {
        return 0
    }

    $intersection = @($leftTokens | Where-Object { $rightTokens -contains $_ })
    $union = @($leftTokens + $rightTokens | Sort-Object -Unique)
    if ($union.Count -eq 0) {
        return 0
    }
    return ($intersection.Count / $union.Count)
}

function Find-SimilarFeatureBranch {
    param(
        [string]$RequirementText,
        [string]$FeatureNameHint
    )

    $query = "$RequirementText $FeatureNameHint"
    $bestBranch = ""
    $bestScore = 0
    foreach ($branch in Get-BranchList "feature/*") {
        $slug = Get-FeatureSlugFromBranch $branch
        $score = Get-TokenSimilarity $query $slug
        if ($score -gt $bestScore) {
            $bestScore = $score
            $bestBranch = $branch
        }
    }

    if ($bestScore -ge 0.34) {
        return $bestBranch
    }
    return ""
}

function Get-DefaultReleaseBranch {
    $current = (& git branch --show-current).Trim()
    if ($current -like "release/*") {
        return $current
    }

    $releaseBranches = @(Get-BranchList "release/*")
    if ($releaseBranches.Count -gt 0) {
        return ($releaseBranches | Sort-Object -Descending | Select-Object -First 1)
    }

    return "release/next"
}

function Find-TaskIdForFeatureSlug {
    param([string]$Slug)

    foreach ($branch in Get-BranchList "work/*") {
        if ($branch -like "*-$Slug" -or $branch -like "*-$Slug-extra") {
            $task = Get-TaskIdFromBranch $branch
            if (-not [string]::IsNullOrWhiteSpace($task)) {
                return $task
            }
        }
    }
    return ""
}

function Ensure-ReleaseBranch {
    param([string]$Branch)

    if (Test-BranchExists $Branch) {
        Switch-Branch $Branch
        return
    }

    $base = "main"
    if (-not (Test-BranchExists $base)) {
        $base = "master"
    }
    if (-not (Test-BranchExists $base)) {
        throw "Cannot create $Branch because neither main nor master exists."
    }

    Switch-Branch $base
    Invoke-Git @("switch", "-c", $Branch)
}

if (-not $AllowDirty) {
    $dirty = & git status --porcelain
    if ($dirty) {
        throw "Working tree is not clean. Commit, stash, or rerun with -AllowDirty."
    }
}

$collector = Join-Path $PSScriptRoot "collect-startup-context.ps1"
& $collector

$initialBranch = (& git branch --show-current).Trim()
$resolvedExistingFeature = ""
$resolvedReleaseBranch = $ReleaseBranch
$resolutionReason = ""
$resolvedTaskPrefix = Get-TaskPrefix

if (-not [string]::IsNullOrWhiteSpace($FeatureBranch)) {
    $resolvedExistingFeature = Remove-OriginPrefix $FeatureBranch
    if ($resolvedExistingFeature -notlike "feature/*") {
        throw "FeatureBranch must be feature/*, got: $resolvedExistingFeature"
    }
    $resolutionReason = "feature branch supplied by model"
}
else {
    $resolvedExistingFeature = Find-SimilarFeatureBranch $Requirement $FeatureName
    if (-not [string]::IsNullOrWhiteSpace($resolvedExistingFeature)) {
        $resolutionReason = "similar existing feature branch detected"
    }
}

if (-not [string]::IsNullOrWhiteSpace($resolvedExistingFeature)) {
    $targetFeatureBranch = $resolvedExistingFeature
    $existingTaskId = Get-TaskIdFromBranch $targetFeatureBranch
    if (-not [string]::IsNullOrWhiteSpace($existingTaskId)) {
        $TaskId = $existingTaskId
    }
    $slug = Get-FeatureSlugFromBranch $targetFeatureBranch
    if ([string]::IsNullOrWhiteSpace($TaskId)) {
        $TaskId = Find-TaskIdForFeatureSlug $slug
    }
    if ([string]::IsNullOrWhiteSpace($TaskId)) {
        $TaskId = Get-NextTaskId $resolvedTaskPrefix
    }
}
else {
    if ([string]::IsNullOrWhiteSpace($TaskId)) {
        $TaskId = Get-NextTaskId $resolvedTaskPrefix
    }
    if ([string]::IsNullOrWhiteSpace($FeatureName)) {
        $FeatureName = $Requirement
    }
    $slug = Get-Slug $FeatureName
    $targetFeatureBranch = "feature/$TaskId-$slug"
    $resolutionReason = "new feature branch"
}

$branchBase = "$TaskId-$slug"
$workBranch = "work/$branchBase"
if ($ExtraWork) {
    $workBranch = "$workBranch-extra"
}

if (-not $NoBranch) {
    if (Test-BranchExists $targetFeatureBranch) {
        Switch-Branch $targetFeatureBranch
    }
    else {
        $baseBranch = $resolvedReleaseBranch
        if ([string]::IsNullOrWhiteSpace($baseBranch)) {
            $baseBranch = Get-DefaultReleaseBranch
        }
        if ($baseBranch -notlike "release/*") {
            throw "ReleaseBranch must be release/*, got: $baseBranch"
        }
        $resolvedReleaseBranch = $baseBranch
        Ensure-ReleaseBranch $baseBranch
        Invoke-Git @("switch", "-c", $targetFeatureBranch)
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
$featureBranchDisplay = $FeatureBranch
if ([string]::IsNullOrWhiteSpace($featureBranchDisplay)) { $featureBranchDisplay = "(none)" }
$resolvedExistingFeatureDisplay = $resolvedExistingFeature
if ([string]::IsNullOrWhiteSpace($resolvedExistingFeatureDisplay)) { $resolvedExistingFeatureDisplay = "(none)" }
$resolvedReleaseBranchDisplay = $resolvedReleaseBranch
if ([string]::IsNullOrWhiteSpace($resolvedReleaseBranchDisplay)) { $resolvedReleaseBranchDisplay = "(none)" }
$frontendRequiredReading = ""
if ($TaskId -match "^TurFro-") {
    $frontendRequiredReading = @"
- .agents/agents/frontend-development-agent.md
- .agents/agents/ui-acceptance-agent.md
"@
}

$content = @"
# Requirement Development Start

Generated: $now

## Requirement

$Requirement

## Branches

- Feature branch: $targetFeatureBranch
- Work branch: $workBranch
- Current branch after command: $currentBranch
- Initial branch: $initialBranch

## Resolution

- Resolution reason: $resolutionReason
- Feature hint: $FeatureName
- Supplied feature branch: $featureBranchDisplay
- Reused feature branch: $resolvedExistingFeatureDisplay
- Release branch: $resolvedReleaseBranchDisplay
- Extra work branch: $ExtraWork
- Task prefix: $resolvedTaskPrefix

## Startup Context

- Local snapshot: .codex/cache/startup-context.md
- Stable tool inventory: docs/standards/project-tool-inventory.md

## Required Reading

- AGENTS.md
- docs/harness/context-map.md
- docs/domain/domain-rules.md
- docs/domain/invariants.md
- docs/domain/state-machine.md
- docs/engineering/technical-guidelines.md
- docs/engineering/verification.md
$frontendRequiredReading

## Next Steps

- Clarify acceptance criteria and non-goals.
- Choose the responsible role agent.
- Write or update feature design under docs/design/.
- Implement on the work branch only.
- Run verification before MR.
- Run self-learning review after feature completion.
"@

Set-Content -LiteralPath $planPath -Value $content -Encoding UTF8

Write-Output "[InventoryFlow requirement] Task: $TaskId"
Write-Output "[InventoryFlow requirement] Feature branch: $targetFeatureBranch"
Write-Output "[InventoryFlow requirement] Work branch: $workBranch"
Write-Output "[InventoryFlow requirement] Plan: $planPath"
