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

$statuses = @(1..60 | ForEach-Object {
    try {
        (Invoke-WebRequest -UseBasicParsing "$BaseUrl/api/health").StatusCode
    } catch {
        [int]$_.Exception.Response.StatusCode
    }
})
$statusGroups = $statuses | Group-Object | Sort-Object Name
$statusGroups | ForEach-Object { Write-Output "[InventoryFlow traffic test] overload status $($_.Name)=$($_.Count)" }
if (($statuses -contains 503) -eq $false) {
    throw 'Overload verification expected at least one 503 response from the admission limit.'
}
if (($statuses | Where-Object { $_ -notin @(200, 503) }).Count -gt 0) {
    throw 'Overload verification observed an unexpected HTTP status.'
}
