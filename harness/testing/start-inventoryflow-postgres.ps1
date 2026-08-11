param(
    [switch]$Remove
)

$ErrorActionPreference = 'Stop'
$containerName = 'inventoryflow-postgres-test'
$image = 'postgres:16-alpine'
$port = 55432

if ($Remove) {
    $existing = docker ps -a --filter "name=^/$containerName$" --format '{{.Names}}'
    if ($existing -eq $containerName) {
        docker rm -f $containerName | Out-Null
    }
    exit 0
}

$existing = docker ps -a --filter "name=^/$containerName$" --format '{{.Names}}'
if ($existing -eq $containerName) {
    $running = docker inspect -f '{{.State.Running}}' $containerName
    if ($running -ne 'true') {
        docker start $containerName | Out-Null
    }
} else {
    docker run --detach --name $containerName `
        --publish "${port}:5432" `
        --env POSTGRES_DB=inventoryflow_test `
        --env POSTGRES_USER=inventoryflow_test `
        --env POSTGRES_PASSWORD=inventoryflow_test `
        --health-cmd='pg_isready -U inventoryflow_test -d inventoryflow_test' `
        --health-interval=2s --health-timeout=5s --health-retries=15 `
        $image | Out-Null
}

Write-Output "INVENTORYFLOW_POSTGRES_URL=jdbc:postgresql://localhost:$port/inventoryflow_test"
Write-Output 'INVENTORYFLOW_POSTGRES_USER=inventoryflow_test'
Write-Output 'INVENTORYFLOW_POSTGRES_PASSWORD=inventoryflow_test'
