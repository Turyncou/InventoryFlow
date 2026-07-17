param([switch]$Staged)

$ErrorActionPreference = "Stop"
$repoRoot = (git rev-parse --show-toplevel).Trim()
Set-Location $repoRoot

if ($Staged) {
    $files = @(git diff --cached --name-only --diff-filter=ACMRT)
} else {
    $files = @(git diff --name-only --diff-filter=ACMRT) + @(git ls-files --others --exclude-standard)
}
$frontendFiles = @($files | Where-Object {
    $_ -match "^frontend/" -and
    $_ -notmatch "^frontend/(node_modules|dist)/" -and
    $_ -match "\.(html?|css|js|jsx|ts|tsx|json)$"
})
if ($frontendFiles.Count -eq 0) {
    Write-Host "[InventoryFlow frontend agent] Frontend check skipped: no changed frontend source files."
    exit 0
}

$violations = New-Object System.Collections.Generic.List[string]
foreach ($file in $frontendFiles) {
    if (-not (Test-Path -LiteralPath $file)) { continue }
    $text = Get-Content -Raw -Encoding UTF8 -LiteralPath $file
    foreach ($pattern in @("\beval\s*\(", "\bnew\s+Function\s*\(", "document\.write\s*\(", "javascript:\s*", "dangerouslySetInnerHTML")) {
        if ($text -match $pattern) { $violations.Add("$file matches forbidden pattern: $pattern") }
    }
    if ($file -match "\.html?$" -and $text -notmatch "(?i)<!doctype html>") { $violations.Add("$file must declare <!doctype html>") }
    if ($file -match "\.html?$" -and $text -notmatch "(?i)<html[^>]+lang=") { $violations.Add("$file must declare an html lang attribute") }
}
if ($violations.Count -gt 0) {
    $violations | ForEach-Object { Write-Host "[InventoryFlow frontend agent] $_" }
    throw "Frontend standard check failed."
}

$packagePath = "frontend/package.json"
if (Test-Path -LiteralPath $packagePath) {
    $package = Get-Content -Raw -Encoding UTF8 -LiteralPath $packagePath | ConvertFrom-Json
    if (-not (Get-Command npm -ErrorAction SilentlyContinue)) { throw "npm is required when frontend/package.json exists." }
    Push-Location frontend
    foreach ($scriptName in @("lint", "typecheck", "test", "build")) {
        $scripts = $package.scripts.PSObject.Properties.Name
        if ($scripts -contains $scriptName) {
            Write-Host "[InventoryFlow frontend agent] Running npm run $scriptName."
            npm run $scriptName
            if ($LASTEXITCODE -ne 0) { throw "npm run $scriptName failed." }
        } else {
            Write-Host "[InventoryFlow frontend agent] npm $scriptName skipped: script not defined."
        }
    }
    Pop-Location
} else {
    Write-Host "[InventoryFlow frontend agent] Package checks skipped: no frontend/package.json yet."
}
Write-Host "[InventoryFlow frontend agent] Frontend standard check passed: $($frontendFiles.Count) source file(s)."
