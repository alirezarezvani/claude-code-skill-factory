# hook__export-notification

Notifies users when export generation completes with a comprehensive summary including file listings, usage instructions, and quality metrics.

## Purpose

This hook runs after export generation (via hook__export-generation) and provides the user with a detailed summary of what was generated, how to use each file, and next steps.

## Notification Content

The notification includes:

1. **Generated Files** - Complete file listing with descriptions
2. **Usage Instructions** - How to use each output format
3. **Quality Metrics** - Overall QA score, issue count
4. **Next Steps** - Suggested actions (review, deploy, iterate)

## Installation

### Project-level

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__export-notification/export-notification.py .claude/hooks/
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
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/export-notification.py\"",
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
cp generated-hooks/hook__export-notification/export-notification.py ~/.claude/hooks/
```

## Example Output

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📦 EXPORT GENERATION COMPLETE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📁 Location: output/

📄 Generated Files (9):

  1. context.md
     Complete workflow context with all sections

  2. prompt-sequence.json
     Machine-readable prompt sequence for scripting

  3. prompt-sequence.md
     Human-readable prompt documentation

  4. v0-optimized.json
     Prompts formatted for v0.dev import

  5. lovable-formatted.json
     Prompts formatted for Lovable platform

  6. qa-report.md
     Quality assurance report with findings

  7. architecture.json
     Architecture documentation and dependencies

  8. raw-prompts/
     Individual prompt files (12 files)

  9. manifest.json
     Export manifest with checksums

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 USAGE INSTRUCTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  For v0.dev:
    → Import: output/v0-optimized.json

  For Lovable:
    → Import: output/lovable-formatted.json

  For manual use:
    → Review: output/raw-prompts/

  For scripting:
    → Parse: output/prompt-sequence.json

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 QUALITY METRICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Overall Score: 92/100
  Issues Found: 3 (minor)
  Coverage: 100%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 NEXT STEPS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  1. Review the generated files in output/
  2. Import to v0.dev or Lovable as needed
  3. Deploy prompts to your target platform
  4. For issues, refer to qa-report.md for details
```

## Configuration

Environment variables:

- `OUTPUT_DIR`: Output directory path (default: `output/`)
- `SHOW_QUALITY_METRICS`: Include quality metrics (default: `true`)
- `SHOW_NEXT_STEPS`: Include next steps section (default: `true`)
- `NOTIFICATION_STYLE`: Output style (`full`, `compact`, `minimal`)

## Related Hooks

- `hook__export-generation` - Generates the export artifacts
- `hook__telemetry-metrics` - Tracks quality metrics
- `hook__workflow-state-transition` - Validates state transitions
