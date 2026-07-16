Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# SessionStart runs before the model can make tool calls. This hook therefore
# does not scan the project itself. It injects a first-turn instruction so the
# model actively scans InventoryFlow before handling the user's request.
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

    [Console]::Out.WriteLine(($payload | ConvertTo-Json -Depth 8 -Compress))
}

$context = @"
InventoryFlow startup rule:

On the first user turn after this startup or resume, before answering the user's request or editing files, the model must actively gather project context with tool calls.

Required first-turn scan:
1. Refresh local startup context by running:
   powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/collect-startup-context.ps1
2. Read:
   - AGENTS.md
   - docs/plans/development-progress.md
   - docs/harness/context-map.md
   - .codex/cache/startup-context.md
3. Check current branch and worktree state with:
   git status --short --branch
4. Then continue with the user's original request using the routed project documents.

Do not treat this hook as the scanner. The scan must be performed by the model during the first user turn.
"@

Write-HookJson `
    -SystemMessage "InventoryFlow startup scan instruction installed for the first user turn." `
    -AdditionalContext $context
