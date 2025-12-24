---
name: export-formatter
description: Implementation formatter that converts validated prompt sequences into multiple export formats (JSON, Markdown, v0, Lovable, individual files) ready for any platform
---

# Export Formatter

This skill serves as the final packaging engine, converting validated prompt sequences into multiple production-ready export formats for use across different AI coding platforms.

## Purpose

Export Formatter transforms processed data into user-ready artifacts:
- **Machine-Readable**: JSON files for programmatic access
- **Human-Readable**: Markdown with usage guides
- **Platform-Optimized**: v0.dev and Lovable specific formats
- **Individual Files**: Separated prompts for step-by-step execution
- **Architecture Reference**: Complete component documentation
- **QA Report**: Validation findings and recommendations

## Capabilities

### Format Generation
- **prompt-sequence.json**: Complete machine-readable specification
- **prompt-sequence.md**: Human-readable with inline usage guide
- **v0-optimized.json**: v0.dev browser-based format
- **lovable-formatted.json**: Lovable full-stack format
- **raw-prompts/**: Individual .md files per prompt step
- **component-architecture.json**: Architecture reference documentation
- **qa-validation-report.md**: Human-readable QA findings
- **output-manifest.json**: Complete file inventory

### Format Features

**JSON Formats**:
- Structured data for programmatic processing
- Complete metadata and configuration
- Nested object hierarchy
- Type-safe schema definitions

**Markdown Formats**:
- Human-readable documentation
- Inline usage instructions
- Code block formatting for prompts
- Table of contents navigation
- Platform-specific guidance

**Platform-Optimized**:
- v0.dev: Browser-focused, UI component priority
- Lovable: Full-stack with backend integration
- Generic: Platform-agnostic fallback

### Directory Structure

```
output/
├── prompt-sequence.json          # Complete specification
├── prompt-sequence.md            # Human-readable guide
├── v0-optimized.json             # v0.dev format
├── lovable-formatted.json        # Lovable format
├── component-architecture.json   # Architecture reference
├── qa-validation-report.md       # QA findings
├── output-manifest.json          # File inventory
└── raw-prompts/
    ├── 01-system-prompt.md
    ├── 02-layout-shell.md
    ├── 03-metrics-dashboard.md
    └── ...
```

## Input Requirements

### Complete Processing Data

```json
{
  "prd": { ... },                    # From prd-parser
  "architecture": { ... },            # From component-analyzer
  "prompts": { ... },                 # From prompt-generator
  "validation": { ... },              # From validation-qa
  "metadata": {
    "generated_at": "ISO 8601",
    "version": "1.0.0"
  }
}
```

### Optional Configuration

```json
{
  "formats": ["json", "markdown", "v0", "lovable", "raw"],
  "include_qa_report": true,
  "include_architecture": true,
  "output_directory": "output/"
}
```

## Output Format

### output-manifest.json Schema

```json
{
  "generated_at": "ISO 8601 timestamp",
  "total_files": 8,
  "formats": ["json", "markdown", "v0", "lovable"],
  "files": [
    {
      "name": "prompt-sequence.json",
      "type": "application/json",
      "description": "Complete prompt sequence specification",
      "size_bytes": 4500
    },
    {
      "name": "prompt-sequence.md",
      "type": "text/markdown",
      "description": "Human-readable usage guide",
      "size_bytes": 3200
    }
  ],
  "validation_summary": {
    "overall_score": 94,
    "status": "APPROVED",
    "total_issues": 0
  }
}
```

## How to Use

### Basic Export (All Formats)
```
Hey Claude—I just added the "export-formatter" skill. Can you generate all export formats for this prompt sequence?

[Paste complete processing data]
```

### Platform-Specific Export
```
Hey Claude—I just added the "export-formatter" skill. Can you generate just the v0.dev optimized format?

[Paste prompts and metadata]
```

### Human-Readable Documentation
```
Hey Claude—I just added the "export-formatter" skill. Can you create a Markdown guide for using these prompts?

[Paste prompts and validation report]
```

### Individual Prompt Files
```
Hey Claude—I just added the "export-formatter" skill. Can you export each prompt as a separate Markdown file in a raw-prompts/ directory?

[Paste prompt sequence]
```

## Scripts

### export_formatter.py

Main export engine with multi-format generation.

**Key Functions**:
- `export_all(data: Dict, config: Dict = None) -> Dict`: Generate all formats
- `export_json(data: Dict) -> str`: Generate JSON format
- `export_markdown(data: Dict) -> str`: Generate Markdown format
- `export_v0(data: Dict) -> str`: Generate v0.dev optimized format
- `export_lovable(data: Dict) -> str`: Generate Lovable format
- `export_raw_prompts(data: Dict, output_dir: str) -> List[str]: Export individual files
- `generate_manifest(files: List[Dict], validation: Dict) -> Dict`: Create manifest

**Classes**:
```python
class ExportFormatter:
    def __init__(self, data: Dict, config: Dict = None):
        self.data = data
        self.config = config or {}
        self.output_files = []

    def generate_all(self, output_dir: str = "output/") -> Dict:
        """Generate all configured export formats"""
        pass
```

### json_formatter.py

JSON format generation with schema validation.

**Key Functions**:
- `format_sequence_json(prompts: Dict) -> str`: Format prompt sequence as JSON
- `format_architecture_json(arch: Dict) -> str`: Format architecture as JSON
- `format_validation_json(validation: Dict) -> str`: Format validation as JSON
- `validate_json_schema(json_str: str) -> bool`: Validate JSON structure

### markdown_formatter.py

Markdown format generation for human readability.

**Key Functions**:
- `format_sequence_markdown(data: Dict) -> str`: Format complete guide
- `format_prompt_card(prompt: Dict, step: int) -> str`: Format single prompt
- `generate_toc(prompts: List[Dict]) -> str`: Generate table of contents
- `format_usage_instructions(data: Dict) -> str`: Add usage guide

**Markdown Structure**:
```markdown
# Prompt Sequence Export

## Overview
[Project summary]

## Table of Contents
[Auto-generated TOC]

## Prerequisites
[Tech stack, platforms, etc.]

## System Prompt
[System prompt content]

## Prompt Sequence
[Step-by-step prompts]

## QA Report
[Validation summary]

## Usage Instructions
[How to use in v0.dev/Lovable]
```

### platform_optimizer.py

Platform-specific format optimization.

**Key Functions**:
- `optimize_for_v0(prompts: Dict) -> Dict`: v0.dev optimization
- `optimize_for_lovable(prompts: Dict) -> Dict`: Lovable optimization
- `add_platform_hints(prompt: str, platform: str) -> str`: Add platform notes
- `adjust_for_capabilities(prompts: Dict, capabilities: List[str]) -> Dict`: Match platform features

**Platform Optimizations**:
- **v0.dev**: Focus on UI components, visual feedback, single-file constraints
- **Lovable**: Include backend prompts, database schema, API endpoints
- **Generic**: Platform-agnostic, comprehensive context

### file_writer.py

File I/O for writing exported formats.

**Key Functions**:
- `write_file(path: str, content: str) -> bool`: Write single file
- `write_directory(base_path: str, files: Dict[str, str]) -> List[str]: Write multiple files
- `ensure_directory(path: str) -> bool`: Create directory if needed
- `get_file_size(path: str) -> int`: Get file size in bytes

## Best Practices

### Export Workflow
1. **Validate First**: Ensure validation-qa returned APPROVED or CONDITIONAL
2. **Choose Formats**: Select relevant formats (don't need all)
3. **Check Output**: Review generated files for correctness
4. **Test Prompts**: Run first few prompts in target platform
5. **Iterate**: Regenerate if issues found

### File Organization
- Use consistent `output/` directory
- Keep raw prompts in subdirectory
- Name files clearly with purpose
- Include manifest for inventory

### Platform Selection
- **v0.dev**: Use for UI-heavy, frontend-only projects
- **Lovable**: Use for full-stack apps with backend
- **Generic**: Use for flexibility or uncertain platform

## Limitations

### Input Dependencies
- Requires complete processing data from all previous skills
- Validation result strongly recommended (for QA report inclusion)
- Metadata needed for proper documentation

### Scope Boundaries
- Does NOT execute prompts (only formats them)
- Does NOT interact with AI platforms (user does that)
- Does NOT validate generated code (platform's responsibility)
- Does NOT handle version control or git operations

### When NOT to Use This Skill
- To generate new prompts (use prompt-generator instead)
- To execute prompts (use v0.dev/Lovable instead)
- To validate quality (use validation-qa instead)
- Without complete data (run previous skills first)

### Known Constraints
- Platform optimizations are best-effort (may need manual adjustment)
- Markdown formatting assumes standard CommonMark
- JSON output may be large for complex projects
- File writing requires appropriate permissions

## Integration

**Input From**:
- `prd-parser` (SARA) - PRD analysis for documentation
- `component-analyzer` (THOMAS) - Architecture reference
- `prompt-generator` (DONNA) - Prompt sequence
- `validation-qa` (RACHEL) - QA report

**Output**:
- Written files to output/ directory
- Returns manifest with file inventory

**Common Workflow**:
```
[All previous skills] → Complete Processing Data
    ↓
export-formatter
    ↓
output/
    ├── prompt-sequence.json
    ├── prompt-sequence.md
    ├── v0-optimized.json
    ├── lovable-formatted.json
    ├── component-architecture.json
    ├── qa-validation-report.md
    ├── output-manifest.json
    └── raw-prompts/
        ├── *.md
        └── ...
```

## File Format Details

### prompt-sequence.json
Complete specification with all prompts, metadata, and validation.

**Use Cases**:
- Programmatic prompt processing
- CI/CD integration
- Version control for prompt sequences
- Backup and archival

### prompt-sequence.md
Human-readable guide with usage instructions.

**Use Cases**:
- Developer onboarding
- Documentation
- Print reference
- Sharing with team

### v0-optimized.json
Optimized for v0.dev browser-based AI coding.

**Use Cases**:
- Direct import to v0.dev
- UI-focused development
- Rapid prototyping
- Single-page applications

### lovable-formatted.json
Optimized for Lovable full-stack development.

**Use Cases**:
- Full-stack applications
- Backend + frontend
- Database integration
- Deployment-ready apps

### raw-prompts/*.md
Individual prompt files for step-by-step execution.

**Use Cases**:
- Execute one prompt at a time
- Version control individual prompts
- Team collaboration
- Iterative development

## Error Handling

### Common Errors and Solutions

**Error**: "Missing required data field"
- **Cause**: Incomplete processing data
- **Solution**: Run all previous skills to generate complete data

**Error**: "Cannot write to output directory"
- **Cause**: Permission issue or directory doesn't exist
- **Solution**: Check permissions, create directory manually

**Error**: "Platform optimization failed"
- **Cause**: Unknown platform specified
- **Solution**: Use v0, lovable, or generic

**Error**: "JSON validation failed"
- **Cause**: Generated JSON has structural issues
- **Solution**: Check input data for inconsistencies

## Performance Considerations

- **Generation Time**: ~2-4 seconds for all formats (10-15 prompts)
- **Memory Usage**: ~100-200MB for typical export
- **Disk Usage**: ~50-150KB for JSON, ~100-300KB for Markdown
- **File Count**: 8-15 files depending on configuration

## Version

**Current Version**: 1.0.0
**Last Updated**: December 2024
**Compatibility**: Claude Code, Claude Apps (with Code Execution), API
