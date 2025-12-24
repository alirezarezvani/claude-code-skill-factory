# How to Use Export Formatter

Hey Claude—I just added the "export-formatter" skill. Can you generate all export formats for this prompt sequence?

## What This Skill Does

Export Formatter converts validated prompt sequences into multiple production-ready export formats:
- JSON (machine-readable)
- Markdown (human-readable)
- v0.dev optimized
- Lovable optimized
- Individual prompt files
- Architecture reference
- QA validation report

## Example Invocations

### Example 1: All Formats
```
Hey Claude—I just added the "export-formatter" skill. Can you generate all export formats?

[Paste complete processing data from all skills]
```

### Example 2: Platform-Specific
```
Hey Claude—I just added the "export-formatter" skill. Can you generate just the v0.dev format?

[Paste prompt sequence data]
```

### Example 3: Documentation Only
```
Hey Claude—I just added the "export-formatter" skill. Can you create the Markdown documentation and QA report?

[Paste prompts and validation]
```

### Example 4: Individual Prompt Files
```
Hey Claude—I just added the "export-formatter" skill. Can you export each prompt as a separate file?

[Paste prompt sequence]
```

## What You'll Get

```
output/
├── prompt-sequence.json          # Complete specification
├── prompt-sequence.md            # Usage guide
├── v0-optimized.json             # v0.dev format
├── lovable-formatted.json        # Lovable format
├── component-architecture.json   # Architecture docs
├── qa-validation-report.md       # QA findings
├── output-manifest.json          # File inventory
└── raw-prompts/
    ├── 00-system-prompt.md
    ├── 01-layout-shell.md
    └── ...
```

## Format Selection

Use specific formats based on your needs:

- **prompt-sequence.json**: Version control, CI/CD, programmatic processing
- **prompt-sequence.md**: Team documentation, onboarding, print reference
- **v0-optimized.json**: Direct import to v0.dev
- **lovable-formatted.json**: Full-stack apps in Lovable
- **raw-prompts/**: Execute one step at a time, version control individual prompts

## Usage After Export

1. **Open output-manifest.json**: Review what was generated
2. **Read prompt-sequence.md**: Get usage instructions
3. **Check qa-validation-report.md**: Verify quality score
4. **Start with raw-prompts/00-system-prompt.md**: Run in v0.dev/Lovable
5. **Execute in order**: 01, 02, 03, etc.

## Common Issues

**"Missing required data"**: Run all previous skills first to generate complete data

**"Cannot write to output directory"**: Check permissions, create output/ manually

**Platform format not working**: Use generic format and adjust manually

## Integration

**Input From**:
- All skills (prd-parser, component-analyzer, prompt-generator, validation-qa)

**Output**:
- Files written to output/ directory
- Manifest returned for verification

This is the final step before using prompts in AI coding platforms.
