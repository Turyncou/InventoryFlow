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

function Get-StopHookSummary {
    param([string]$CheckOutput)

    $parts = @("InventoryFlow Hook Summary: Stop hook passed.")

    if ($CheckOutput -match "JSON check skipped: no changed JSON files") {
        $parts += "JSON check skipped: no changed JSON files."
    } elseif ($CheckOutput -match "JSON ok:") {
        $parts += "JSON check passed."
    }

    if ($CheckOutput -match "Codex policy ok") {
        $parts += "Codex policy check passed."
    }

    if ($CheckOutput -match "Java syntax/style agent") {
        if ($CheckOutput -match "Static Java check skipped: no changed Java files") {
            $parts += "Java static check skipped: no changed Java files."
        } else {
            $parts += "Java syntax/style check passed."
        }
    }

    if ($CheckOutput -match "CI constraint check skipped: no changed GitHub workflow files") {
        $parts += "CI constraint check skipped: no changed GitHub workflow files."
    } elseif ($CheckOutput -match "CI constraints agent") {
        $parts += "CI constraint check passed."
    }

    if ($CheckOutput -match "Security pattern check ok") {
        $parts += "Security scan passed."
    }

    if ($CheckOutput -match "functional checks passed" -or
            (($CheckOutput -match 'Running \.\\mvnw\.cmd test|Running mvn test') -and
            ($CheckOutput -match "BUILD SUCCESS"))) {
        $parts += "Functional check passed."
    } elseif ($CheckOutput -match "No app Maven project found; functional check skipped") {
        $parts += "Functional check skipped because no app Maven project exists."
    }

    $parts += "Mention this Hook Summary to the user in the final response."
    return ($parts -join " ")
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
Write-HookJson (Get-StopHookSummary $outputText)
exit 0
