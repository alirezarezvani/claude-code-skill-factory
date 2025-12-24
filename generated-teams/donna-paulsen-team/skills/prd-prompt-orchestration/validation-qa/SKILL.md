---
name: validation-qa
description: Quality validator that validates prompt sequences against original PRD requirements with comprehensive scoring algorithm (completeness, clarity, consistency, executability) and approval decision logic
---

# Validation QA

This skill serves as the quality gate (RACHEL in the orchestration system). It validates generated prompt sequences against original PRD requirements to ensure all business needs are addressed before implementation begins.

## Purpose

Validation QA ensures prompt sequence quality by:
- **Coverage Verification**: All PRD requirements explicitly addressed in prompts
- **Consistency Checking**: Alignment with business intent and design system
- **Executability Validation**: Prompts are ready to use in v0/Lovable
- **Scoring Algorithm**: Four-metric quality scoring (0-100%)
- **Issue Categorization**: Critical/high/medium severity classification
- **Approval Decision**: APPROVED ≥90%, CONDITIONAL 75-89%, BLOCKED <75%

## Capabilities

### Coverage Analysis
- **Feature Coverage**: Each MUST/SHOULD feature has corresponding prompt
- **Persona Coverage**: All user personas addressed in UX
- **Constraint Coverage**: Technical constraints reflected in prompts
- **Platform Alignment**: Prompts optimized for target platform

### Consistency Verification
- **Business Intent Alignment**: Prompts support stated value proposition
- **Design System Consistency**: All prompts reference same design system
- **Tech Stack Alignment**: Consistent framework and tooling across prompts
- **Terminology Consistency**: Component names match architecture

### Executability Validation
- **Prompt Clarity**: Each prompt has clear, actionable task
- **Dependency Chain**: Dependencies satisfied by previous steps
- **Platform Compatibility**: Prompts work with chosen AI platform
- **Output Specification**: Expected deliverables clearly stated

### Quality Scoring

**Four Metrics (0-25 points each)**:
1. **Completeness** (25): All PRD features and constraints addressed
2. **Clarity** (25): Prompts are unambiguous and actionable
3. **Consistency** (25): Aligned with intent, design system, tech stack
4. **Executability** (25): Ready to use in target platform

**Overall Score**: Sum of four metrics (0-100)

### Approval Decision Logic

| Score Range | Status | Action |
|-------------|--------|--------|
| 90-100% | APPROVED | Proceed to implementation |
| 75-89% | CONDITIONAL | Review recommendations, address critical issues |
| 0-74% | BLOCKED | Must fix before proceeding |

### Issue Categorization

- **Critical**: Blocks implementation (missing MUST features, broken dependencies)
- **High**: Significant quality issue (ambiguous prompts, inconsistent design system)
- **Medium**: Minor improvements needed (better examples, clearer constraints)

## Input Requirements

### Prompt Sequence (from prompt-generator)

```json
{
  "system_prompt": { ... },
  "prompts": [
    {
      "step": 1,
      "name": "Component Name",
      "prompt": "...",
      "expected_output": [...]
    }
  ]
}
```

### PRD Analysis (from prd-parser)

```json
{
  "business_intent": { ... },
  "features": { ... },
  "constraints": { ... },
  "personas": [ ... ]
}
```

### Component Architecture (from component-analyzer)

```json
{
  "component_tree": { ... },
  "build_sequence": [ ... ],
  "data_models": [ ... ]
}
```

## Output Format

### Validation Report JSON Schema

```json
{
  "metadata": {
    "validated_at": "ISO 8601 timestamp",
    "total_prompts": 7,
    "target_platform": "v0.dev"
  },
  "scores": {
    "completeness": {
      "score": 22,
      "max": 25,
      "details": "Missing 1 SHOULD feature prompt"
    },
    "clarity": {
      "score": 24,
      "max": 25,
      "details": "Most prompts clear, 1 ambiguous"
    },
    "consistency": {
      "score": 25,
      "max": 25,
      "details": "Perfect alignment with PRD and design system"
    },
    "executability": {
      "score": 23,
      "max": 25,
      "details": "All prompts executable, 2 could be improved"
    },
    "overall": {
      "score": 94,
      "max": 100,
      "percentage": 94
    }
  },
  "issues": [
    {
      "category": "completeness",
      "severity": "medium",
      "prompt_step": 5,
      "description": "SHOULD feature 'Custom dashboard' not explicitly addressed",
      "recommendation": "Add prompt for custom dashboard creation or explain why deferred"
    }
  ],
  "approval_status": "APPROVED",
  "recommendations": [
    "Consider adding explicit prompt for custom dashboard creation",
    "All MUST features covered - ready for implementation",
    "Design system references are consistent across all prompts"
  ]
}
```

## How to Use

### Basic Validation
```
Hey Claude—I just added the "validation-qa" skill. Can you validate this prompt sequence against the PRD?

[Paste prompt sequence, PRD analysis, and component architecture]
```

### Full Quality Report
```
Hey Claude—I just added the "validation-qa" skill. Can you run a comprehensive QA check on these prompts? I need scores and issue reports.

[Paste all inputs]
```

### Coverage Check Only
```
Hey Claude—I just added the "validation-qa" skill. Can you check if all MUST features from the PRD are covered in the prompt sequence?

[Paste PRD and prompt sequence]
```

### Executability Review
```
Hey Claude—I just added the "validation-qa" skill. Can you review these prompts for v0.dev compatibility and clarity?

[Paste prompt sequence with platform="v0.dev"]
```

## Scripts

### validation_qa.py

Main validation engine with scoring algorithm.

**Key Functions**:
- `validate(prompt_sequence: Dict, prd: Dict, architecture: Dict) -> Dict`: Main entry point
- `score_completeness(prompts: Dict, prd: Dict) -> Dict`: Completeness metric (0-25)
- `score_clarity(prompts: Dict) -> Dict`: Clarity metric (0-25)
- `score_consistency(prompts: Dict, prd: Dict, architecture: Dict) -> Dict`: Consistency metric (0-25)
- `score_executability(prompts: Dict, platform: str) -> Dict`: Executability metric (0-25)
- `calculate_approval(scores: Dict) -> str`: Determine approval status
- `generate_recommendations(scores: Dict, issues: List[Dict]) -> List[str]`: Actionable recommendations

**Classes**:
```python
class ValidationQA:
    def __init__(
        self,
        prompt_sequence: Dict,
        prd_analysis: Dict,
        architecture: Dict
    ):
        self.prompts = prompt_sequence
        self.prd = prd_analysis
        self.architecture = architecture
        self.issues = []

    def validate(self) -> Dict:
        """Run complete validation pipeline"""
        pass
```

### coverage_checker.py

Verifies all PRD requirements are covered in prompts.

**Key Functions**:
- `check_feature_coverage(prompts: Dict, features: Dict) -> List[Dict]: Find missing features
- `check_constraint_coverage(prompts: Dict, constraints: Dict) -> List[Dict]: Find missing constraints
- `check_persona_coverage(prompts: Dict, personas: List[Dict]) -> List[Dict]: Find missing personas
- `generate_coverage_report(coverage: Dict) -> str`: Human-readable coverage report

### consistency_checker.py

Validates alignment across prompts and with PRD.

**Key Functions**:
- `check_business_intent_alignment(prompts: Dict, intent: Dict) -> List[Dict]: Verify intent coverage
- `check_design_system_consistency(prompts: Dict) -> List[Dict]: Verify consistent design system
- `check_tech_stack_consistency(prompts: Dict, tech_stack: Dict) -> List[Dict]: Verify consistent tools
- `check_terminology_consistency(prompts: Dict, architecture: Dict) -> List[Dict]: Verify naming

### executability_validator.py

Validates prompts are ready to execute in target platform.

**Key Functions**:
- `validate_prompt_clarity(prompt: str) -> Dict`: Check for ambiguity
- `validate_dependency_chain(prompts: List[Dict]) -> List[Dict]: Check dependencies satisfied
- `validate_platform_compatibility(prompt: str, platform: str) -> Dict`: Check platform support
- `validate_output_specification(prompt: Dict) -> Dict`: Check expected outputs defined

### issue_classifier.py

Categorizes issues by severity and type.

**Key Functions**:
- `classify_issue(issue: Dict) -> str`: Determine severity (critical/high/medium)
- `generate_issue_description(issue: Dict) -> str`: Human-readable description
- `suggest_fix(issue: Dict) -> str`: Actionable fix recommendation

**Severity Rules**:
- **Critical**: Missing MUST feature, broken dependency chain, platform incompatibility
- **High**: Missing SHOULD feature, ambiguous critical prompt, design system inconsistency
- **Medium**: Missing COULD feature, slightly ambiguous prompt, minor inconsistency

## Best Practices

### Review Process
1. **Check Overall Score**: ≥90% for APPROVED status
2. **Review Critical Issues**: Must address before proceeding
3. **Read Recommendations**: Understand what to improve
4. **Validate Fixes**: Re-run validation after making changes

### Common Issues
- **Missing Feature Coverage**: Add prompt or document why not needed
- **Ambiguous Prompts**: Add specific deliverables and examples
- **Inconsistent Design System**: Ensure all prompts reference same library
- **Broken Dependencies**: Reorder prompts or add missing steps

### Quality Improvement
- **Iterate**: Run validation, fix issues, re-run
- **Focus on Critical**: Fix critical issues before high/medium
- **Document Decisions**: Explain why certain features are deferred
- **Get Human Review**: For CONDITIONAL scores, get second opinion

## Limitations

### Input Dependencies
- Requires complete prompt sequence from prompt-generator
- Needs PRD analysis and component architecture for context
- Platform specification required for executability check

### Scope Boundaries
- Does NOT execute prompts (only validates their quality)
- Does NOT generate code (validation only)
- Does NOT estimate implementation time
- Does NOT replace human judgment for complex decisions

### When NOT to Use This Skill
- To generate new prompts (use prompt-generator instead)
- To execute prompts (use v0.dev/Lovable instead)
- To create PRD (use prd-parser to analyze, not create)
- Without complete inputs (all three required)

### Known Constraints
- Scoring is based on heuristics, not actual execution
- Platform compatibility assumes standard platform capabilities
- Ambiguity detection uses pattern matching (may miss nuanced issues)
- Human judgment recommended for edge cases

## Integration

**Input From**:
- `prompt-generator` (DONNA) - Prompt sequence to validate
- `prd-parser` (SARA) - PRD requirements for coverage check
- `component-analyzer` (THOMAS) - Architecture for consistency check

**Output Feeds Into**:
- `export-formatter` - Includes validation report in exports
- `processing-logger` - Writes validation to context.md

**Common Workflow**:
```
PRD → prd-parser
    ↓
Component Architecture → component-analyzer
    ↓
Prompt Sequence → prompt-generator
    ↓
Validation QA → validation-qa
    ↓
[APPROVED?] → Yes → export-formatter → Implementation
              ↓
              No → Fix issues → Re-validate
```

## Quality Score Interpretation

| Score | Quality Level | Action Required |
|-------|---------------|-----------------|
| 95-100 | Excellent | Proceed with confidence |
| 90-94 | Very Good | Minor improvements optional |
| 85-89 | Good | Address recommendations |
| 80-84 | Fair | Review and fix high-severity issues |
| 75-79 | Marginal | Significant improvements needed |
| <75 | Poor | Must fix before proceeding |

## Approval Status Actions

**APPROVED** (≥90%):
- Prompt sequence is production-ready
- All critical requirements met
- Proceed to export and implementation

**CONDITIONAL** (75-89%):
- Review all issues and recommendations
- Address critical and high-severity issues
- Re-run validation after fixes
- Consider human review for final decision

**BLOCKED** (<75%):
- Significant gaps or issues
- Must fix before any implementation
- Re-run complete generation if needed
- Do not proceed to export

## Error Handling

### Common Errors and Solutions

**Error**: "Missing prompt sequence input"
- **Cause**: No prompts provided to validate
- **Solution**: Run prompt-generator first

**Error**: "Cannot validate without PRD"
- **Cause**: PRD analysis not provided
- **Solution**: Run prd-parser first and include output

**Error**: "Architecture reference missing"
- **Cause**: Component architecture not provided
- **Solution**: Run component-analyzer first and include output

**Error**: "Unknown platform for executability check"
- **Cause**: Platform not specified or not recognized
- **Solution**: Specify v0.dev, lovable, cursor, or replit

## Performance Considerations

- **Validation Time**: ~3-5 seconds for full validation (10-15 prompts)
- **Memory Usage**: ~100-150MB for typical prompt sequence
- **Issue Detection**: Pattern-based with ~85% accuracy
- **Scoring**: Heuristic-based, calibrated against human reviews

## Version

**Current Version**: 1.0.0
**Last Updated**: December 2024
**Compatibility**: Claude Code, Claude Apps (with Code Execution), API
