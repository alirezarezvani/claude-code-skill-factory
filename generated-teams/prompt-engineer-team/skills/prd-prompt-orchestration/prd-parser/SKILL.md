---
name: prd-parser
description: Strategic parser that extracts structured requirements, intent, personas, and priorities from raw PRD documents using MoSCoW framework and risk analysis
---

# PRD Parser

This skill serves as the first-stage processing engine for business requirements documents (PRDs). It transforms unstructured or semi-structured product requirements into structured JSON analysis that feeds downstream architecture and prompt generation agents.

## Purpose

PRD Parser (SARA in the orchestration system) analyzes raw PRD content to extract:
- **Business Intent** - WHY the product exists and what problem it solves
- **User Personas** - Who will use the product and their journeys
- **Feature Priorities** - MoSCoW framework classification (MUST/SHOULD/COULD/WON'T)
- **Constraints** - Technical, business, and regulatory limitations
- **Risks & Assumptions** - Ambiguities, dependencies, and potential blockers

## Capabilities

### Strategic Analysis
- **Intent Extraction**: Identifies core business value proposition and problem statements
- **Persona Discovery**: Extracts user types, roles, goals, and pain points
- **Customer Journey Mapping**: Maps user flows from onboarding through core workflows

### Feature Classification
- **MoSCoW Prioritization**: Classifies features into priority tiers
  - **MUST**: Core functionality - product cannot ship without
  - **SHOULD**: Important but not critical - can ship in v1.1 if needed
  - **COULD**: Nice-to-have - backlog items for future iterations
  - **WON'T**: Explicitly out of scope - documented for clarity

### Risk Detection
- **Ambiguity Flags**: Undefined metrics, vague requirements, subjective terms
- **Assumption Tracking**: Implicit dependencies and unstated requirements
- **Risk Categorization**: Technical, business, timeline, and resource risks

### Structure Validation
- **Completeness Check**: Verifies all PRD sections are present
- **Consistency Analysis**: Identifies conflicting requirements
- **Clarity Assessment**: Flags vague language requiring clarification

## Input Requirements

### Raw PRD Content

The skill accepts PRD documents in multiple formats:

**Markdown Format** (Preferred):
```
# Product Name
## Problem Statement
## Target Users
## Key Features
## Constraints
## Success Metrics
```

**Text/Document Format**:
- Unstructured text describing the product
- Meeting notes or requirement transcripts
- Competitive analysis with feature lists

### Minimum Required Elements
- Product name or description
- At least one feature or requirement
- Target user or use case (optional but recommended)

## Output Format

### Structured JSON Schema

```json
{
  "metadata": {
    "prd_title": "string",
    "extracted_at": "ISO 8601 timestamp",
    "confidence_score": 0.0-1.0
  },
  "business_intent": {
    "problem_statement": "string",
    "value_proposition": "string",
    "target_market": "string",
    "success_criteria": ["string"]
  },
  "personas": [
    {
      "name": "string",
      "role": "string",
      "goals": ["string"],
      "pain_points": ["string"],
      "key_behaviors": ["string"]
    }
  ],
  "features": {
    "must_have": [
      {
        "id": "string",
        "description": "string",
        "rationale": "string"
      }
    ],
    "should_have": [],
    "could_have": [],
    "wont_have": []
  },
  "constraints": {
    "technical": ["string"],
    "business": ["string"],
    "regulatory": ["string"],
    "timeline": ["string"]
  },
  "risks": [
    {
      "category": "technical|business|timeline|scope",
      "description": "string",
      "severity": "critical|high|medium|low",
      "mitigation": "string"
    }
  ],
  "assumptions": [
    {
      "description": "string",
      "validation_needed": "boolean"
    }
  ],
  "ambiguities": [
    {
      "location": "string",
      "issue": "string",
      "suggested_clarification": "string"
    }
  ]
}
```

## How to Use

### Basic Usage
```
Hey Claude—I just added the "prd-parser" skill. Can you analyze this PRD and extract the structured requirements?

[Paste PRD content or attach file]
```

### Feature Prioritization
```
Hey Claude—I just added the "prd-parser" skill. Can you parse this PRD and classify all features using MoSCoW prioritization? I need to know what's MUST vs. SHOULD for MVP.
```

### Risk Analysis
```
Hey Claude—I just added the "prd-parser" skill. Can you identify all ambiguities and risks in this requirements document? Flag anything that needs clarification before development starts.
```

### Persona Extraction
```
Hey Claude—I just added the "prd-parser" skill. Can you extract user personas from this PRD and map their customer journeys?
```

## Scripts

### prd_parser.py

Main parsing engine that extracts structured data from PRD documents.

**Key Functions**:
- `parse_prd(prd_content: str) -> Dict`: Main entry point for parsing
- `extract_intent(prd: str) -> Dict`: Analyzes problem statement and value proposition
- `extract_personas(prd: str) -> List[Dict]`: Identifies user types and their characteristics
- `classify_features(prd: str) -> Dict`: Applies MoSCoW framework to features
- `identify_constraints(prd: str) -> Dict`: Categorizes technical, business, and regulatory constraints
- `detect_risks(prd: str) -> List[Dict]`: Finds ambiguities, assumptions, and potential blockers
- `validate_completeness(prd: str) -> Dict`: Checks for missing PRD sections

**Classes**:
```python
class PRDParser:
    def __init__(self, prd_content: str):
        self.content = prd_content
        self.analysis = {}

    def parse(self) -> Dict:
        """Execute complete parsing pipeline"""
        pass

    def _extract_section(self, section_name: str) -> str:
        """Extract specific section from PRD"""
        pass

    def _classify_priority(self, feature_text: str) -> str:
        """Determine MoSCoW priority from language cues"""
        pass
```

### risk_analyzer.py

Specialized risk detection and ambiguity identification.

**Key Functions**:
- `detect_ambiguities(prd: str) -> List[Dict]`: Finds vague or undefined terms
- `extract_assumptions(prd: str) -> List[Dict]`: Identifies implicit dependencies
- `assess_risk_severity(risk_description: str) -> str`: Categorizes risk level
- `generate_mitigation(risk: Dict) -> str`: Suggests risk mitigation strategies

**Ambiguity Patterns Detected**:
- Subjective adjectives ("fast", "responsive", "intuitive")
- Undefined metrics ("scale well", "high performance")
- Missing definitions ("users", "customers", "data")
- Circular dependencies (feature A requires feature B requires feature A)

### persona_extractor.py

User persona and customer journey analysis.

**Key Functions**:
- `extract_persona_blocks(prd: str) -> List[str]`: Identifies persona descriptions
- `parse_persona_attributes(block: str) -> Dict`: Extracts goals, pains, behaviors
- `map_customer_journey(personas: List[Dict], features: List[Dict]) -> Dict`: Creates journey maps
- `identify_touchpoints(journey: Dict) -> List[str]`: Finds key user interactions

### moscow_classifier.py

Feature prioritization using MoSCoW framework.

**Key Functions**:
- `extract_features(prd: str) -> List[Dict]`: Identifies all feature descriptions
- `classify_moscow(feature: Dict) -> str`: Assigns priority based on language and context
- `validate_must_have_coverage(features: List[Dict]) -> bool`: Ensures MVP is complete
- `suggest_phasing(moscow_groups: Dict) -> Dict`: Proposes release phases

**Classification Rules**:
- **MUST**: "core", "essential", "primary", "critical", "required"
- **SHOULD**: "important", "valuable", "expected", "needed"
- **COULD**: "nice-to-have", "enhancement", "future", "option"
- **WON'T**: "out of scope", "not in this release", "later", "exclude"

## Best Practices

### Input Preparation
1. **Use Markdown**: Format PRD with clear headings for best extraction
2. **Be Specific**: Replace vague terms with concrete requirements
3. **List Features**: Use bullet points for feature lists
4. **Define Personas**: Explicitly describe user types and their goals

### Interpretation of Results
1. **Review Confidence Score**: Low scores indicate ambiguous PRD needing revision
2. **Address Ambiguities**: Resolve all flagged ambiguities before proceeding
3. **Validate Personas**: Ensure extracted personas match actual users
4. **Check MUST Features**: Verify these represent true MVP scope

### Integration with Downstream Skills
1. **Pass JSON Output**: Feed structured JSON directly to component-analyzer
2. **Include Metadata**: Preserve confidence scores for quality gates
3. **Track Iterations**: Log which ambiguities were resolved in each version

## Limitations

### Input Dependencies
- Requires reasonably structured PRD (complete gibberish cannot be parsed)
- Ambiguous source text produces low-confidence output
- Assumes PRD is written in English (limited support for other languages)

### Scope Boundaries
- Does NOT generate requirements (only extracts and structures existing ones)
- Does NOT make technical architecture decisions
- Does NOT estimate timelines or resource requirements
- Does NOT prioritize features against business value (only classifies stated priority)

### When NOT to Use This Skill
- For technical specification documents (use architecture-analyzer instead)
- For user story mapping (use agile/backlog skills instead)
- For sprint planning (use project management tools instead)
- When PRD is completely unstructured (consider rewriting PRD first)

### Known Constraints
- Persona extraction assumes explicit persona descriptions or clear user language
- Risk detection cannot identify domain-specific technical risks without context
- MoSCoW classification relies on language cues (may misclassify sarcastic or nuanced text)

## Integration

This skill is designed to work with other PRD Orchestration skills:

**Output Feeds Into**:
- `component-analyzer` (THOMAS) - Uses features and constraints to design architecture
- `processing-logger` - Writes analysis to context.md blackboard

**Common Workflow**:
```
PRD Document
    ↓
prd-parser (SARA)
    ↓
Structured JSON
    ↓
component-analyzer (THOMAS)
    ↓
Component Architecture
    ↓
prompt-generator (DONNA)
```

## Error Handling

### Common Errors and Solutions

**Error**: "Unable to identify business intent"
- **Cause**: PRD lacks clear problem statement or value proposition
- **Solution**: Add "Problem Statement" and "Solution" sections to PRD

**Error**: "No personas detected"
- **Cause**: PRD doesn't describe users or use cases
- **Solution**: Add user personas or target audience section

**Error**: "Ambiguity count exceeds threshold"
- **Cause**: PRD contains too many vague terms or undefined requirements
- **Solution**: Rewrite ambiguous sections with specific, measurable language

**Error**: "Zero MUST features detected"
- **Cause**: PRD lacks prioritization language
- **Solution**: Mark core features with "critical", "essential", or "required"

## Performance Considerations

- **Processing Time**: ~2-5 seconds for typical PRD (1000-3000 words)
- **Memory Usage**: ~50-100MB for average PRD
- **Token Count**: Output JSON is typically 20-40% of input token count
- **Confidence Threshold**: Recommend manual review if confidence < 0.7

## Version

**Current Version**: 1.0.0
**Last Updated**: December 2024
**Compatibility**: Claude Code, Claude Apps (with Code Execution), API
