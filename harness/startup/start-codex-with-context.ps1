Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

$collector = Join-Path $PSScriptRoot "collect-startup-context.ps1"
try {
    & $collector
}
catch {
    Write-Error "[InventoryFlow startup] Failed to collect startup context: $($_.Exception.Message)"
    exit 1
}

Write-Output "[InventoryFlow startup] Starting Codex."
$CodexArgs = $args
if ($CodexArgs -and $CodexArgs.Count -gt 0) {
    & codex @CodexArgs
}
else {
    & codex
}
