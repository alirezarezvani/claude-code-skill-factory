# hook__export-generation

Automatically generates all export artifacts when the workflow status changes to FINALIZING (after QA_APPROVED).

## Purpose

This hook detects when the `Status` field in `context.md` is set to "FINALIZING" and automatically triggers the export generation process. It calls `skill__export-formatter` to generate all production-ready output files.

## Generated Artifacts

When triggered, this hook generates 8+ files in the `output/` directory:

1. **context.md** - Complete context with all sections
2. **prompt-sequence.json** - Machine-readable prompt sequence
3. **prompt-sequence.md** - Human-readable prompt documentation
4. **v0-optimized.json** - Prompts formatted for v0.dev
5. **lovable-formatted.json** - Prompts formatted for Lovable
6. **qa-report.md** - Quality assurance report
7. **architecture.json** - Architecture documentation
8. **raw-prompts/** - Directory of individual prompt files
9. **manifest.json** - Output manifest with checksums

## Installation

### Project-level installation

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__export-generation/export-generation.py .claude/hooks/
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
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/export-generation.py\"",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

### User-level installation

```bash
cp generated-hooks/hook__export-generation/export-generation.py ~/.claude/hooks/
```

Add to `~/.claude/settings.json` with the same configuration.

## Configuration

Environment variables:

- `OUTPUT_DIR`: Output directory path (default: `output/`)
- `EXPORT_FORMATTER_SKILL`: Name of export formatter skill (default: `export-formatter`)
- `ENABLE_CHECKSUMS`: Enable file checksums (default: `true`)
- `CHECKSUM_ALGORITHM`: Hash algorithm (default: `sha256`)

## Usage

The hook runs automatically after any `Write` or `Edit` operation. It:

1. Checks if the target file is `context.md`
2. Parses the new Status value
3. If Status == "FINALIZING":
   - Gathers all processing data from context.md
   - Invokes the export-formatter skill
   - Generates all output artifacts
   - Creates output manifest with checksums
   - Saves to `output/` directory

## Example Output

```
📦 Export generation triggered: Status -> FINALIZING

Generating artifacts:
✓ context.md
✓ prompt-sequence.json
✓ prompt-sequence.md
✓ v0-optimized.json
✓ lovable-formatted.json
✓ qa-report.md
✓ architecture.json
✓ raw-prompts/ (12 files)
✓ manifest.json

📁 Output: output/
🔒 Checksums: sha256 verified
📊 Total files: 9
```

## Related Hooks

- `hook__workflow-state-transition` - Validates state transitions
- `hook__export-notification` - Notifies user when exports complete
- `hook__context-integrity-check` - Validates context structure before export

## Troubleshooting

**Hook doesn't trigger:**
- Verify Status is exactly "FINALIZING" (case-sensitive)
- Check file path ends with `context.md`
- Ensure hook is registered in settings

**Export fails:**
- Verify export-formatter skill is installed
- Check output directory permissions
- Review error logs with `claude --debug`
