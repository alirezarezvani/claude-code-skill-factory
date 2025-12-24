# hook__timeout-recovery

Detects stuck agents and provides recovery options when context.md isn't updated within the configured timeout period.

## Purpose

This hook monitors the `context.md` file modification timestamp during workflow execution. If an agent doesn't update the file within the timeout period (default 5 minutes), it detects which agent should be working and provides recovery options to get the workflow unstuck.

## How It Works

1. **Monitoring**: Tracks `context.md` modification time on each notification
2. **Timeout Detection**: Compares current time against last modification
3. **Agent Identification**: Determines which agent should be working based on current Status
4. **Recovery Options**: Provides options to retry, skip, restart, or manually intervene

## Installation

### Project-level

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__timeout-recovery/timeout-recovery.py .claude/hooks/
```

Add to `.claude/settings.json`:

```json
{
  "hooks": {
    "Notification": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/timeout-recovery.py\"",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

### User-level

```bash
cp generated-hooks/hook__timeout-recovery/timeout-recovery.py ~/.claude/hooks/
```

## Configuration

Environment variables:

- `TIMEOUT_SECONDS`: Timeout in seconds (default: `300` = 5 minutes)
- `CONTEXT_FILE`: Path to context.md (default: auto-detect)
- `ENABLE_AUTO_RECOVERY`: Attempt automatic recovery (default: `false`)
- `MAX_RETRIES`: Maximum retry attempts (default: `3`)

## Agent Status Mapping

| Current Status | Expected Agent | Description |
|----------------|----------------|-------------|
| `WAITING_FOR_SARA` | SARA | Strategy and requirements analysis |
| `SARA_COMPLETED` | THOMAS | Architecture and system design |
| `THOMAS_COMPLETED` | DONNA | Prompt generation |
| `QA_CONDITIONAL` | SARA/THOMAS/DONNA | Fixing QA issues |
| `QA_BLOCKED` | SARA/THOMAS/DONNA | Major fixes required |
| `FINALIZING` | Export system | Artifact generation |

## Example Output

### Timeout Detected

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ AGENT TIMEOUT DETECTED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Context File: context.md
Last Updated: 8 minutes ago
Timeout Threshold: 5 minutes

Current Status: THOMAS_COMPLETED
Expected Agent: DONNA (Prompt Generation)

🚨 Issue: DONNA appears to be stuck or unresponsive

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 RECOVERY OPTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Retry DONNA
   Re-invoke the DONNA agent to continue prompt generation.

   Command: /agent donna "Continue from where you left off. Generate the remaining prompts."

2. Skip to Next Agent
   Skip DONNA and proceed to QA with what's available.

   Command: Update Status to QA_APPROVED in context.md

3. Restart from Current Step
   Clear DONNA's work and restart prompt generation from scratch.

   Command: /agent donna "Restart prompt generation. Use the latest architecture from THOMAS."

4. Manual Intervention
   Take manual control to diagnose and fix the issue.

   Actions:
   - Review conversation transcript for errors
   - Check context.md for corruption
   - Verify agent instructions are clear

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 TIMEOUT LOG
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

2025-01-15 14:23:45 | Status: THOMAS_COMPLETED | Agent: DONNA | Timeout: 300s

💾 Timeout log: .claude/timeout-log.jsonl

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Recovery Actions

### Option 1: Retry Agent
Re-invokes the stuck agent with context preservation.

```bash
# Example retry command
/agent donna "Continue generating prompts. The last prompt you completed was #3. Continue with prompt #4."
```

### Option 2: Skip to Next
Updates Status to skip the current agent.

```bash
# Manual skip (edit context.md)
# Change: Status: THOMAS_COMPLETED
# To: Status: QA_APPROVED
```

### Option 3: Restart Step
Clears current agent's work and restarts.

```bash
# Example restart
/agent donna "Restart prompt generation. THOMAS's architecture is complete in context.md. Generate all prompts from the beginning."
```

### Option 4: Manual Intervention
User takes control to diagnose and fix.

## Troubleshooting

**False positives:**
- Increase `TIMEOUT_SECONDS` for complex tasks
- Some agents legitimately take longer (e.g., generating many prompts)

**Repeated timeouts:**
- Check if agent instructions are unclear
- Verify context.md doesn't have conflicting requirements
- Review error logs: `claude --debug`

**Recovery doesn't work:**
- Use `/clear` to reset the session
- Manually edit context.md to fix issues
- Restart the workflow from the beginning

## Related Hooks

- `hook__workflow-state-transition` - Validates state transitions
- `hook__context-integrity-check` - Validates structure
- `hook__telemetry-metrics` - Tracks timeout patterns
