# How to Use Validation QA

Hey Claude—I just added the "validation-qa" skill. Can you validate this prompt sequence against the PRD?

## What This Skill Does

Validation QA (RACHEL) is the quality gate that validates generated prompt sequences against original PRD requirements. It scores on four metrics and provides approval status.

## Example Invocations

### Example 1: Full Validation
```
Hey Claude—I just added the "validation-qa" skill. Can you run a comprehensive QA check on these prompts?

[Paste prompt sequence, PRD analysis, and component architecture]
```

### Example 2: Coverage Check
```
Hey Claude—I just added the "validation-qa" skill. Can you check if all MUST features are covered?

[Paste PRD and prompt sequence]
```

### Example 3: Executability Review
```
Hey Claude—I just added the "validation-qa" skill. Are these prompts ready for v0.dev?

[Paste prompt sequence]
```

## What to Provide

- **Prompt Sequence**: JSON from prompt-generator (required)
- **PRD Analysis**: JSON from prd-parser (required)
- **Component Architecture**: JSON from component-analyzer (required)

## What You'll Get

- **Four Metric Scores** (0-25 each): Completeness, Clarity, Consistency, Executability
- **Overall Score** (0-100): Sum of all metrics
- **Issues List**: Categorized by severity (critical/high/medium)
- **Approval Status**: APPROVED ≥90%, CONDITIONAL 75-89%, BLOCKED <75%
- **Recommendations**: Actionable next steps

## Understanding Scores

| Score Range | Status | Meaning |
|-------------|--------|---------|
| 95-100 | Excellent | Production-ready, proceed confidently |
| 90-94 | Very Good | Ready for implementation |
| 85-89 | Good | Address recommendations |
| 80-84 | Fair | Fix high-severity issues |
| 75-79 | Marginal | Significant improvements needed |
| <75 | Poor | Must fix before proceeding |

## Approval Actions

**APPROVED** (≥90%):
- All critical requirements met
- Prompt sequence is production-ready
- Proceed to export and implementation

**CONDITIONAL** (75-89%):
- Review issues and recommendations
- Address critical and high-severity items
- Re-run validation after fixes

**BLOCKED** (<75%):
- Significant gaps or issues
- Must fix before any implementation
- Consider regenerating prompt sequence

## Common Issues

**Missing MUST features**: Add prompt for each MUST feature or document why deferred

**Broken dependencies**: Add missing step prompts or remove dependency references

**Ambiguous prompts**: Replace vague terms with specific deliverables

**Inconsistent design system**: Ensure all prompts reference same component library

## Integration

**Input From**:
- `prompt-generator` (DONNA) - Prompt sequence to validate
- `prd-parser` (SARA) - Requirements for coverage check
- `component-analyzer` (THOMAS) - Architecture for consistency

**Output Feeds Into**:
- `export-formatter` - Includes validation in exports
- `processing-logger` - Writes validation to context.md

Run validation BEFORE exporting prompts for implementation.
