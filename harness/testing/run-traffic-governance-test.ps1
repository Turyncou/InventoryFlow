param(
    [string]$BaseUrl = 'http://localhost:8081',
    [string]$EnvFile = '.env.production',
    [string]$ProjectName = 'inventoryflow-traffic'
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $EnvFile)) {
    if (Test-Path -LiteralPath '.env.production.example') {
        $EnvFile = '.env.production.example'
        Write-Warning "Using .env.production.example because .env.production was not found."
    } else {
        throw "Environment file was not found: $EnvFile"
    }
}

$services = @(docker compose -p $ProjectName --env-file $EnvFile -f deploy\compose.traffic-governance.yml ps --status running --services)
foreach ($service in @('postgres-traffic', 'backend-a', 'backend-b', 'traffic-frontend')) {
    if ($services -notcontains $service) {
        throw "Traffic governance service is not running: $service"
    }
}

Write-Output "[InventoryFlow traffic test] baseUrl=$BaseUrl"
Get-Content -Raw -LiteralPath 'harness\testing\k6\traffic-governance-test.js' |
    docker run --rm -i `
        --add-host=host.docker.internal:host-gateway `
        --env "BASE_URL=$($BaseUrl.Replace('localhost', 'host.docker.internal'))" `
        grafana/k6 run -

if ($LASTEXITCODE -ne 0) {
    throw "Traffic governance test failed with exit code $LASTEXITCODE"
}
