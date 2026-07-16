$ErrorActionPreference = "Stop"

$root = git rev-parse --show-toplevel 2>$null
if (-not $root) {
    throw "Not inside a Git repository."
}

Set-Location $root
$current = git config --get core.hooksPath 2>$null
if ($current -eq ".githooks") {
    Write-Host "Configured Git hooks path: .githooks"
    return
}

git config core.hooksPath .githooks
if ($LASTEXITCODE -ne 0) {
    throw "Failed to configure core.hooksPath. Check write permission for .git/config."
}
Write-Host "Configured Git hooks path: .githooks"
