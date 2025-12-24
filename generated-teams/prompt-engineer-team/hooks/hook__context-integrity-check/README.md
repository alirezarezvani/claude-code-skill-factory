# hook__context-integrity-check

Validates context.md structure and detects conflicts after each agent completion.

## Purpose

This hook runs after each agent completes their work to ensure the context.md file maintains structural integrity. It checks for required sections, status markers, conflicting information, timestamp ordering, and orphaned data.

## Validation Checks

### 1. Required Sections
- Status field
- Agent-specific section headers
- QA report section (if applicable)

### 2. Status Markers
- Each section has a corresponding Status marker
- Status values are valid
- Status progression is logical

### 3. Conflict Detection
- Contradictory statements
- Duplicate section definitions
- Mismatched agent outputs

### 4. Timestamp Validation
- Timestamps are in chronological order
- Timestamps are in valid format (ISO 8601)
- No future timestamps

### 5. Orphaned Data
- Unreferenced sections
- Dangling references
- Incomplete blocks

## Installation

### Project-level

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__context-integrity-check/context-integrity-check.py .claude/hooks/
```

Add to `.claude/settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/context-integrity-check.py\"",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

### User-level

```bash
cp generated-hooks/hook__context-integrity-check/context-integrity-check.py ~/.claude/hooks/
```

## Example Output

### Pass
```
✓ Context integrity check passed
  - Required sections: 5/5 present
  - Status markers: 5/5 valid
  - Timestamps: chronological
  - Conflicts: none detected
  - Orphaned data: none found
```

### Fail
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ CONTEXT INTEGRITY CHECK FAILED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🚨 Critical Issues:
  1. Missing required section: QA Report
  2. Invalid Status value: "IN_PROGRESS" (not a valid state)

⚠️  Warnings:
  1. Timestamp out of order: THOMAS completed before SARA
  2. Potential conflict in Architecture section

💡 Suggested Resolution:
  1. Add QA Report section with Status marker
  2. Use valid Status: START, WAITING_FOR_SARA, SARA_COMPLETED, etc.
  3. Verify agent execution order
  4. Review Architecture section for conflicting statements

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Configuration

Environment variables:

- `REQUIRED_SECTIONS`: Comma-separated list of required sections
- `ENFORCE_STRICT_ORDER`: Require strict timestamp ordering (default: `true`)
- `ALLOW_ORPHANS`: Allow unreferenced sections (default: `false`)
- `CHECKSUM_FILE`: Path to checksum cache for detecting changes

## Valid Status Values

```
START
WAITING_FOR_SARA
SARA_COMPLETED
THOMAS_COMPLETED
PROMPTS_GENERATED
QA_APPROVED
QA_CONDITIONAL
QA_BLOCKED
FINALIZING
COMPLETED
```

## Related Hooks

- `hook__workflow-state-transition` - Validates state transitions
- `hook__error-router` - Routes QA issues to agents
- `hook__telemetry-metrics` - Tracks quality metrics
