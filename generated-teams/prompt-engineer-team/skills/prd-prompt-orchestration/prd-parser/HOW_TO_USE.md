# How to Use PRD Parser

Hey Claude—I just added the "prd-parser" skill. Can you analyze this PRD and extract structured requirements?

## What This Skill Does

PRD Parser (SARA) is the first-stage processing agent that transforms raw Product Requirements Documents into structured JSON analysis. It extracts business intent, user personas, feature priorities (MoSCoW), constraints, risks, and ambiguities.

## Example Invocations

### Example 1: Complete PRD Analysis
```
Hey Claude—I just added the "prd-parser" skill. Can you analyze this PRD and give me the structured JSON output?

[Paste your PRD content]
```

### Example 2: Feature Prioritization Focus
```
Hey Claude—I just added the "prd-parser" skill. Can you parse this PRD and focus on classifying all features using MoSCoW? I need to know what's in MVP (MUST) vs. backlog.

[Paste your PRD content]
```

### Example 3: Risk and Ambiguity Detection
```
Hey Claude—I just added the "prd-parser" skill. Can you identify all risks and ambiguities in this requirements document? Flag anything that needs clarification before we start development.

[Paste your PRD content]
```

### Example 4: Persona Extraction
```
Hey Claude—I just added the "prd-parser" skill. Can you extract user personas from this PRD and map out their customer journeys?

[Paste your PRD content]
```

## What to Provide

- **PRD Document**: Raw text, Markdown, or document content describing your product
- **Minimum Elements**: Product name/description, at least one feature, target users (recommended)

## What You'll Get

- **Business Intent**: Problem statement, value proposition, target market
- **User Personas**: Names, roles, goals, pain points, key behaviors
- **Feature Classification**: MoSCoW framework (MUST/SHOULD/COULD/WON'T)
- **Constraints**: Technical, business, regulatory, timeline limitations
- **Risks**: Categorized by severity with mitigation suggestions
- **Ambiguities**: Flagged vague terms with clarification suggestions
- **Confidence Score**: 0-1 rating indicating analysis quality

## Output Format

```json
{
  "metadata": {
    "prd_title": "Product Name",
    "extracted_at": "2024-12-24T10:00:00Z",
    "confidence_score": 0.85
  },
  "business_intent": { ... },
  "personas": [ ... ],
  "features": {
    "must_have": [ ... ],
    "should_have": [ ... ],
    "could_have": [ ... ],
    "wont_have": [ ... ]
  },
  "constraints": { ... },
  "risks": [ ... ],
  "assumptions": [ ... ],
  "ambiguities": [ ... ]
}
```

## Best Practices

1. **Use Markdown Format**: Clear headings give best extraction results
2. **Be Specific**: Replace vague terms ("fast", "responsive") with concrete metrics
3. **List Features**: Use bullet points for feature lists
4. **Define Personas**: Explicitly describe user types and goals
5. **Review Confidence Score**: If < 0.7, consider revising PRD for clarity

## Integration with Other Skills

The output from prd-parser feeds directly into:
- **component-analyzer** (THOMAS) - Uses features to design architecture
- **prompt-generator** (DONNA) - Creates implementation prompts
- **processing-logger** - Maintains shared context.md blackboard

## Common Issues

**Low Confidence Score**: Your PRD may be too ambiguous. Add clear sections for problem statement, features, and constraints.

**No Personas Detected**: Add an explicit "Target Users" or "Personas" section describing who will use the product.

**Zero MUST Features**: Mark core features with "critical", "essential", or "required" to indicate MVP scope.
