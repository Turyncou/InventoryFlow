param(
    [string] $BaseUrl = "http://localhost:8080",
    [switch] $RunBusinessFlow
)

$ErrorActionPreference = "Stop"

function Invoke-Json($Method, $Uri, $Body) {
    $json = $Body | ConvertTo-Json -Compress
    return Invoke-RestMethod -Method $Method -Uri "$BaseUrl$Uri" -ContentType "application/json" -Body $json
}

$health = Invoke-RestMethod -Uri "$BaseUrl/api/health"
if ($health.status -ne "UP") { throw "Health check did not report UP." }

if (-not $RunBusinessFlow) {
    Write-Output "InventoryFlow production smoke passed: health-only check at $BaseUrl."
    Write-Output "Business-flow writes are disabled by default; use -RunBusinessFlow only against an isolated non-production database."
    exit 0
}

$suffix = [guid]::NewGuid().ToString("N").Substring(0, 8)
$product = Invoke-Json "Post" "/api/products" @{
    sku = "SMOKE-$suffix"
    name = "Portable smoke product"
    initialQuantity = 5
}
$order = Invoke-Json "Post" "/api/orders" @{
    sku = $product.sku
    quantity = 2
}
$paid = Invoke-Json "Post" "/api/payments/confirm" @{
    orderId = $order.id
    paymentId = "smoke-payment-$suffix"
}

if ($paid.status -ne "PAID") { throw "Payment smoke check did not reach PAID." }
Write-Output "InventoryFlow production smoke passed: $($product.sku), order $($order.id)."
