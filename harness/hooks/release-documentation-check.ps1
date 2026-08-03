param(
    [string] $Branch = ""
)

$ErrorActionPreference = "Stop"

if (-not $Branch) {
    $Branch = (git branch --show-current).Trim()
}

if ($Branch -notmatch '^release/(?<Version>[^/]+)$') {
    Write-Output "[InventoryFlow release docs] Skipped: current branch is $Branch."
    exit 0
}

$version = $Matches.Version
$expectedBaseline = "release/$version"
$requiredFiles = @("README.md", "docs/guide/index.html")
$requiredMarkers = @(
    "InventoryFlow",
    $expectedBaseline,
    "harness",
    "release"
)

foreach ($file in $requiredFiles) {
    if (-not (Test-Path -LiteralPath $file)) {
        throw "Required release documentation is missing: $file"
    }
    $content = Get-Content -Raw -LiteralPath $file
    foreach ($marker in $requiredMarkers) {
        if ($content -notmatch [regex]::Escape($marker)) {
            throw "Release documentation marker '$marker' is missing from $file."
        }
    }
    Write-Output "[InventoryFlow release docs] Verified $file for $expectedBaseline."
}

Write-Output "[InventoryFlow release docs] Release documentation contract passed."
