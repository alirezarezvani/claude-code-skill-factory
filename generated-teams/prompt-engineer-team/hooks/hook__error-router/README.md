# hook__error-router

Routes QA issues (QA_CONDITIONAL or QA_BLOCKED) back to the responsible agent for fixes.

## Purpose

When quality assurance identifies issues (Status set to QA_CONDITIONAL or QA_BLOCKED), this hook parses RACHEL's issue report and categorizes issues by responsible agent. It generates targeted fix requests for SARA, THOMAS, or DONNA with specific feedback.

## Agent Responsibilities

| Agent | Responsible For |
|-------|-----------------|
| **SARA** | Intent misalignment, missing personas, wrong priorities |
| **THOMAS** | Incomplete architecture, wrong dependencies, missing components |
| **DONNA** | Unclear prompts, missing examples, poor formatting |

## Installation

### Project-level

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__error-router/error-router.py .claude/hooks/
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
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/error-router.py\"",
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
cp generated-hooks/hook__error-router/error-router.py ~/.claude/hooks/
```

## Workflow

```
QA_CONDITIONAL/QA_BLOCKED detected
         ↓
Parse RACHEL's issue report
         ↓
Categorize by responsible agent
         ↓
Generate fix requests per agent
         ↓
Update iteration_number
         ↓
Route back to agents for fixes
         ↓
After fixes → Re-validate with RACHEL
         ↓
Loop until QA_APPROVED
```

## Example Output

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔄 QA ISSUE ROUTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Status: QA_CONDITIONAL
Iteration: 2

📋 Issues Detected: 3

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 SARA (Strategy & Requirements Analysis)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Issue: Intent misalignment in primary user persona

  Feedback from RACHEL:
    "The 'technical lead' persona doesn't match the stated
    goal of non-technical stakeholder communication.
    Consider 'product manager' or 'business analyst' instead."

  Action Required:
    → Update persona definitions in context.md
    → Re-align user stories with corrected persona

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🏗️  THOMAS (Technical Architecture & Design)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  No issues assigned to THOMAS

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✍️  DONNA (Documentation & Output Navigation)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Issue: Missing example in prompt 3

  Feedback from RACHEL:
    "Prompt 3 lacks a concrete example for the 'error handling'
    requirement. Add a specific code snippet demonstrating expected output."

  Action Required:
    → Add example to prompt-sequence.md prompt 3
    → Ensure example matches user persona level

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 NEXT STEPS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  1. SARA: Fix persona alignment
  2. DONNA: Add prompt example
  3. Re-submit to RACHEL for validation
  4. Status: QA_CONDITIONAL → QA_APPROVED

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Configuration

Environment variables:

- `ENABLE_ITERATION_TRACKING`: Track iteration numbers (default: `true`)
- `MAX_ITERATIONS`: Maximum iterations before requiring manual review (default: `5`)
- `BLOCKED_TIMEOUT`: How long to wait for fixes on BLOCKED status (default: `3600` seconds)

## Issue Categorization Rules

The hook uses pattern matching to categorize issues:

**SARA patterns:**
- `(?i)(persona|user|stakeholder|intent|goal|priority)`
- `(?i)(requirement.*missing|misalign|wrong.*target)`

**THOMAS patterns:**
- `(?i)(architecture|component|depend|integrat|stack)`
- `(?i)(missing.*component|wrong.*depend|incomplete.*arch)`

**DONNA patterns:**
- `(?i)(prompt|example|format|clarif|unclear)`
- `(?i)(missing.*example|poor.*format|unclear.*instruction)`

## Related Hooks

- `hook__workflow-state-transition` - Validates state transitions
- `hook__context-integrity-check` - Validates structure before fixes
- `hook__telemetry-metrics` - Tracks iteration counts
