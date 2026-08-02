$ErrorActionPreference = 'Stop'

$scriptPath = Join-Path $PSScriptRoot 'start-inventoryflow-postgres.ps1'
$connection = & powershell -NoProfile -ExecutionPolicy Bypass -File $scriptPath
foreach ($line in $connection) {
    $name, $value = $line -split '=', 2
    Set-Item -Path "Env:$name" -Value $value
}

Push-Location (Join-Path $PSScriptRoot '..\..\app')
try {
    & .\mvnw.cmd -Pproduction-db -Dtest=PostgreSqlOrderConcurrencyTests test
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }
} finally {
    Pop-Location
    & powershell -NoProfile -ExecutionPolicy Bypass -File $scriptPath -Remove | Out-Null
}
