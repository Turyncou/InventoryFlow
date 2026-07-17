param(
    [ValidateSet('smoke', 'load', 'stress')]
    [string]$Profile = 'smoke',
    [string]$BaseUrl = 'http://host.docker.internal:18080'
)

$ErrorActionPreference = 'Stop'
$scriptPath = Join-Path $PSScriptRoot 'k6\server-load-test.js'

if (-not (Test-Path -LiteralPath $scriptPath)) {
    throw "k6 script was not found: $scriptPath"
}

Write-Output "[InventoryFlow load test] profile=$Profile baseUrl=$BaseUrl"
Get-Content -Raw -LiteralPath $scriptPath |
    docker run --rm -i `
        --add-host=host.docker.internal:host-gateway `
        --env "BASE_URL=$BaseUrl" `
        --env "K6_PROFILE=$Profile" `
        grafana/k6 run -

if ($LASTEXITCODE -ne 0) {
    throw "k6 load test failed with exit code $LASTEXITCODE"
}
