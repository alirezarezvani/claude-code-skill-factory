# hook__workflow-state-transition

Validates workflow state transitions in context.md to prevent invalid workflow state changes.

## Purpose

This hook monitors changes to the `Status` field in `context.md` files and validates that state transitions follow the approved workflow sequence. Invalid transitions are blocked before they can corrupt the workflow state.

## Valid State Transitions

```
START
  -> WAITING_FOR_SARA
  -> SARA_COMPLETED
  -> THOMAS_COMPLETED
  -> PROMPTS_GENERATED
  -> QA_APPROVED / QA_CONDITIONAL / QA_BLOCKED
  -> FINALIZING (after QA_APPROVED)
  -> COMPLETED
```

## Invalid Transitions Examples

- `WAITING_FOR_SARA` -> `PROMPTS_GENERATED` (cannot skip SARA analysis)
- `START` -> `QA_APPROVED` (cannot skip all analysis steps)
- `QA_CONDITIONAL` -> `COMPLETED` (must fix issues first)
- Any transition that skips required workflow steps

## Installation

### Option 1: Project-level installation

Copy the hook to your project's `.claude/hooks/` directory:

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__workflow-state-transition/workflow-state-transition.py .claude/hooks/
```

Add to `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/workflow-state-transition.py\""
          }
        ]
      }
    ]
  }
}
```

### Option 2: User-level installation

Copy to user hooks directory:

```bash
cp generated-hooks/hook__workflow-state-transition/workflow-state-transition.py ~/.claude/hooks/
```

Add to `~/.claude/settings.json` with the same configuration as above.

## Configuration

The hook can be configured via environment variables or by modifying the script:

- `CONTEXT_FILE_PATTERN`: Glob pattern for context files (default: `**/context.md`)
- `ENABLE_LOGGING`: Enable transition logging (default: `true`)
- `LOG_FILE`: Path to transition log file (default: `.claude/workflow-transitions.log`)

## Usage

The hook runs automatically on any `Write` or `Edit` tool use. It:

1. Receives hook input via stdin (JSON format)
2. Checks if the target file is a context.md file
3. Parses the current and new Status values
4. Validates the transition against allowed state machine
5. Blocks invalid transitions with exit code 2
6. Logs valid transitions with timestamps

## Example

```bash
# Attempting invalid transition
# Current: WAITING_FOR_SARA
# New: PROMPTS_GENERATED

# Hook blocks with message:
# Invalid state transition: WAITING_FOR_SARA -> PROMPTS_GENERATED
# Missing required steps: SARA_COMPLETED, THOMAS_COMPLETED
```

## Troubleshooting

If the hook isn't working:

1. Check that Python 3.7+ is installed: `python --version`
2. Verify the hook script is executable: `chmod +x .claude/hooks/workflow-state-transition.py`
3. Test with debug output: `ENABLE_LOGGING=true claude --debug`
4. Check the log file for errors: `.claude/workflow-transitions.log`

## Related Hooks

- `hook__context-integrity-check` - Validates context.md structure
- `hook__error-router` - Routes QA issues back to agents
- `hook__export-generation` - Generates artifacts on FINALIZING state
