$ErrorActionPreference = "Continue"

# Codex Stop hook stdout is an optional structured JSON response channel.
# Human-readable logs and tool output must not be written there, because
# non-empty non-JSON stdout is parsed as a Stop hook response and fails.
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$stateRoot = $env:TEMP
if (-not $stateRoot) {
    $stateRoot = $env:TMP
}
if (-not $stateRoot) {
    $stateRoot = $repoRoot
}
$stateDir = Join-Path $stateRoot "InventoryFlowCodexHooks"
$stderrLog = Join-Path $stateDir "stop-hook-stderr-latest.txt"
$checkScript = Join-Path $PSScriptRoot "inventoryflow-checks.ps1"
$output = & powershell -NoProfile -ExecutionPolicy Bypass -File $checkScript -Mode stop 2>&1
$status = $LASTEXITCODE
$outputText = ""

if (-not (Test-Path -LiteralPath $stateDir)) {
    New-Item -ItemType Directory -Force -Path $stateDir | Out-Null
}
Set-Content -LiteralPath $stderrLog -Value "" -Encoding UTF8

function Add-HookError {
    param([string]$Message)
    Add-Content -LiteralPath $stderrLog -Value $Message -Encoding UTF8
}

function Send-HookError {
    $cmd = "type `"$stderrLog`" 1>&2"
    & cmd.exe /d /c $cmd
}

function Write-HookJson {
    param([string]$Message)
    $response = @{
        continue = $true
        suppressOutput = $false
        systemMessage = $Message
    }
    $response | ConvertTo-Json -Compress
}

if ($output) {
    $outputText = $output -join [Environment]::NewLine
}

if ($status -ne 0) {
    Add-HookError "InventoryFlow Stop hook blocked completion."
    Add-HookError "Before continuing, tell the user in the conversation that the Stop hook failed and summarize the failing check."
    Add-HookError "Fix the failed repository checks before producing the final answer."
    Add-HookError "Run this command locally to reproduce:"
    Add-HookError "powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode stop"
    Add-HookError "Check output:"
    if ($outputText) {
        Add-HookError $outputText
    } else {
        Add-HookError "No check output was captured."
    }
    Send-HookError
    exit 2
}

if ($outputText) {
    Add-HookError $outputText
}

Send-HookError
Write-HookJson "InventoryFlow Hook Summary: Stop hook passed. Syntax/JSON check passed. Codex policy check passed. Security scan passed. Functional check skipped because no app Maven project exists. Mention this Hook Summary to the user in the final response."
exit 0
