Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# SessionStart stdout is model-visible hook protocol output. Keep human-readable
# collector logs on stderr so Codex can parse the JSON response reliably.
function Write-HookJson {
    param(
        [string]$SystemMessage,
        [string]$AdditionalContext
    )

    $payload = @{
        continue = $true
        systemMessage = $SystemMessage
        hookSpecificOutput = @{
            hookEventName = "SessionStart"
            additionalContext = $AdditionalContext
        }
    }

    $json = $payload | ConvertTo-Json -Depth 8 -Compress
    [Console]::Out.WriteLine($json)
}

function Write-HookError {
    param([string]$Message)
    [Console]::Error.WriteLine($Message)
}

try {
    $repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
    Set-Location $repoRoot

    $collector = Join-Path $repoRoot "harness/startup/collect-startup-context.ps1"
    $output = & $collector 2>&1
    foreach ($line in $output) {
        Write-HookError $line
    }

    $snapshotPath = Join-Path $repoRoot ".codex/cache/startup-context.md"
    $context = @"
InventoryFlow SessionStart hook refreshed the startup context snapshot.

Before planning or editing, read:
- AGENTS.md
- docs/plans/development-progress.md
- docs/harness/context-map.md
- .codex/cache/startup-context.md

The snapshot contains current system information, installed tool versions, project signals, and a shallow directory overview. Treat it as local runtime context, not committed project truth.
"@

    Write-HookJson `
        -SystemMessage "InventoryFlow startup context refreshed: $snapshotPath" `
        -AdditionalContext $context
}
catch {
    Write-HookError "[InventoryFlow startup] SessionStart context refresh failed: $($_.Exception.Message)"

    $context = @"
InventoryFlow SessionStart hook attempted to refresh startup context but failed.

Continue with the durable startup reads:
- AGENTS.md
- docs/plans/development-progress.md
- docs/harness/context-map.md

If startup context is needed, diagnose harness/hooks/codex-session-start-hook.ps1 and harness/startup/collect-startup-context.ps1 before relying on cached local data.
"@

    Write-HookJson `
        -SystemMessage "InventoryFlow startup context refresh failed; see hook stderr." `
        -AdditionalContext $context
}
