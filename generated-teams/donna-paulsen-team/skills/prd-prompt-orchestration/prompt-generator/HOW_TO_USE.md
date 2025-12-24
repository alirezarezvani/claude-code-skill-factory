# How to Use Prompt Generator

Hey Claude—I just added the "prompt-generator" skill. Can you generate the prompt sequence for this architecture?

## What This Skill Does

Prompt Generator (DONNA) transforms component architecture into executable, step-by-step prompts optimized for AI coding platforms like v0.dev and Lovable.

## Example Invocations

### Example 1: Full Prompt Sequence
```
Hey Claude—I just added the "prompt-generator" skill. Can you generate the complete prompt sequence?

[Paste component-analyzer output and PRD analysis]
```

### Example 2: v0.dev Optimization
```
Hey Claude—I just added the "prompt-generator" skill. Can you generate prompts optimized for v0.dev?

[Paste architecture]
```

### Example 3: System Prompt Only
```
Hey Claude—I just added the "prompt-generator" skill. Can you create just the system prompt? We're using React, Tailwind, and shadcn/ui.

[Paste tech stack details]
```

### Example 4: Lovable Full-Stack
```
Hey Claude—I just added the "prompt-generator" skill. Can you generate prompts for Lovable with full-stack capabilities?

[Paste architecture with backend components]
```

## What to Provide

- **Component Architecture**: JSON from component-analyzer (recommended)
- **PRD Analysis**: JSON from prd-parser (for business context)
- **Tech Stack**: Framework, styling, components library (optional, has defaults)

## What You'll Get

- **System Prompt**: Project context, tech stack, design principles
- **Step-by-Step Prompts**: One per component with clear instructions
- **Design References**: Links to component library documentation
- **Expected Outputs**: List of files/components each prompt generates
- **Platform Notes**: Optimization tips for target platform

## Output Format

```json
{
  "metadata": {
    "total_prompts": 7,
    "target_platform": "v0.dev"
  },
  "system_prompt": {
    "title": "Project Context",
    "prompt": "...",
    "design_system": "https://ui.shadcn.com"
  },
  "prompts": [
    {
      "step": 1,
      "name": "Create App Shell",
      "prompt": "...",
      "depends_on": [],
      "expected_output": [...],
      "design_notes": {...},
      "examples": [...]
    }
  ]
}
```

## Using Generated Prompts

1. **Start with System Prompt**: Run this first to establish project context
2. **Follow Sequence**: Run prompts in numerical order (step 1, 2, 3...)
3. **Copy to Platform**: Paste each prompt into v0.dev, Lovable, or chosen platform
4. **Iterate**: If a prompt fails, refine and re-run

## Platform-Specific Tips

### v0.dev
- Keep prompts focused (one component at a time)
- Use visual preview to validate immediately
- Reference shadcn/ui components frequently
- Start with layout before detailed components

### Lovable
- Can handle multi-component prompts
- Specify backend requirements clearly
- Use for full-stack features with API/database
- Good for complete feature implementations

### Cursor
- Reference specific files for context
- Good for refactoring existing code
- Use for complex multi-file changes
- Leverage codebase awareness

### Replit
- Quick prototyping focus
- Emphasize visual feedback
- Keep prompts simple and direct
- Good for learning and experimentation

## Best Practices

1. **Follow the Sequence**: Don't skip steps—each builds on previous
2. **Read Context First**: Each prompt includes what was built previously
3. **Check Expected Output**: Verify you got what was expected
4. **Use Design References**: Click the component library links
5. **Follow Constraints**: They're there for quality and consistency

## Common Issues

**Prompt doesn't generate expected files**: The AI platform may have interpreted differently. Try rephrasing or being more specific.

**Platform ignores design system references**: Some platforms prioritize their own components. Adapt as needed.

**Step fails due to missing dependencies**: A previous step may not have completed correctly. Go back and verify.

## Integration

**Input From**:
- `component-analyzer` (THOMAS) - Component tree and build sequence
- `prd-parser` (SARA) - Business context and personas

**Output Feeds Into**:
- `validation-qa` (RACHEL) - Quality validation
- `export-formatter` - Multiple export formats

The prompt sequence is what you'll actually run in v0.dev or Lovable to generate your application code.
