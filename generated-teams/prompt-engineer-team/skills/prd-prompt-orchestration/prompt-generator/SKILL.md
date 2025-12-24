---
name: prompt-generator
description: Implementation generator that transforms component specifications into focused, step-by-step prompts with examples and constraints for AI coding platforms
---

# Prompt Generator

This skill serves as the implementation engine (DONNA in the orchestration system). It transforms component architecture and PRD analysis into executable, step-by-step prompts optimized for AI coding platforms like v0.dev and Lovable.

## Purpose

Prompt Generator bridges architecture and implementation by:
- **Generating System Prompt**: Establishes tech stack and design rules
- **Creating Layout Prompts**: Visual structure first (shell/app skeleton)
- **Building Feature Prompts**: One per component with clear deliverables
- **Adding Design References**: Includes design system links in every prompt
- **Optimizing for Platforms**: Tailors prompts for v0/Lovable compatibility

## Capabilities

### Prompt Generation
- **System Prompt**: Establishes project context, tech stack, design system
- **Skeleton/Layout**: Visual structure prompts (create app shell first)
- **Component Prompts**: Individual prompts for each buildable component
- **Feature Prompts**: Multi-component feature implementation
- **Refinement Prompts**: Iteration and polish prompts

### Prompt Structure
Each generated prompt includes:
- **Context**: Previous steps completed, what exists already
- **Task**: Clear description of what to build
- **Dependencies**: Components or data this prompt depends on
- **Expected Output**: Specific deliverables (files, components)
- **Design Notes**: Design system references, styling guidelines
- **Examples**: Sample code or similar component references
- **Constraints**: Technical limits, performance requirements

### Platform Optimization
- **v0.dev**: Optimized for browser-based AI coding
- **Lovable**: Full-stack application prompts
- **Cursor/ Windsurf**: IDE-integrated development
- **Replit**: Quick prototyping environment
- **Generic**: Platform-agnostic prompts

### Design System Integration
- **Component Library**: shadcn/ui, MUI, Chakra UI references
- **Styling**: Tailwind CSS, CSS Modules, styled-components
- **Icons**: Lucide React, Heroicons, Phosphor
- **Typography**: Font specifications and scale
- **Colors**: Brand color palette integration

## Input Requirements

### Component Architecture (from component-analyzer)

```json
{
  "component_tree": { ... },
  "build_sequence": [ ... ],
  "data_models": [ ... ],
  "patterns": [ ... ]
}
```

### PRD Analysis (from prd-parser)

```json
{
  "business_intent": { ... },
  "features": { ... },
  "constraints": { ... }
}
```

### Tech Stack Configuration

```json
{
  "framework": "React",
  "styling": "Tailwind CSS",
  "components": "shadcn/ui",
  "state": "Zustand",
  "icons": "Lucide React",
  "fonts": "Inter"
}
```

## Output Format

### Prompt Sequence JSON Schema

```json
{
  "metadata": {
    "total_prompts": 7,
    "target_platform": "v0.dev",
    "generated_at": "ISO 8601 timestamp"
  },
  "system_prompt": {
    "title": "Project Context",
    "prompt": "You are building [app] using [tech stack]...",
    "design_system": "https://ui.shadcn.com"
  },
  "prompts": [
    {
      "step": 1,
      "name": "Create App Shell",
      "prompt": "Create a React app with header, sidebar, and main content area...",
      "depends_on": [],
      "expected_output": [
        "App.tsx with layout structure",
        "Header component",
        "Sidebar component",
        "MainContent component"
      ],
      "design_notes": {
        "components": "shadcn/ui",
        "styling": "Tailwind CSS",
        "layout": "Responsive with mobile menu"
      },
      "examples": ["Link to shadcn sidebar example"],
      "constraints": ["Use flexbox for layout", "Mobile responsive breakpoint at 768px"]
    }
  ]
}
```

## How to Use

### Basic Usage
```
Hey Claude—I just added the "prompt-generator" skill. Can you generate the prompt sequence for this architecture?

[Paste component-analyzer output]
```

### With Platform Specification
```
Hey Claude—I just added the "prompt-generator" skill. Can you generate prompts optimized for v0.dev?

[Paste architecture and PRD analysis]
```

### System Prompt Only
```
Hey Claude—I just added the "prompt-generator" skill. Can you create the system prompt for this project? We're using React, Tailwind, and shadcn/ui.

[Paste tech stack details]
```

### Component-Specific Prompts
```
Hey Claude—I just added the "prompt-generator" skill. Can you generate prompts just for the dashboard components?

[Paste component tree]
```

## Scripts

### prompt_generator.py

Main prompt generation engine.

**Key Functions**:
- `generate_prompts(architecture: Dict, prd: Dict, tech_stack: Dict) -> Dict`: Main entry point
- `generate_system_prompt(prd: Dict, tech_stack: Dict) -> str`: Creates project context
- `generate_component_prompt(component: Dict, context: Dict) -> str`: Creates component prompt
- `add_design_references(prompt: str, design_system: str) -> str`: Adds design system links
- `optimize_for_platform(prompt: str, platform: str) -> str`: Tailors for specific platform

**Classes**:
```python
class PromptGenerator:
    def __init__(self, architecture: Dict, prd: Dict, tech_stack: Dict):
        self.architecture = architecture
        self.prd = prd
        self.tech_stack = tech_stack
        self.prompts = []

    def generate_all(self) -> Dict:
        """Generate complete prompt sequence"""
        pass

    def _build_context(self, step: int) -> str:
        """Build context string from previous steps"""
        pass
```

### prompt_templates.py

Pre-built prompt templates for common patterns.

**Key Functions**:
- `get_layout_prompt(layout_type: str) -> str`: Returns layout template
- `get_form_prompt(fields: List[Dict]) -> str`: Returns form template
- `get_table_prompt(columns: List[str]) -> str`: Returns table template
- `get_dashboard_prompt(metrics: List[str]) -> str`: Returns dashboard template
- `get_modal_prompt(content: str) -> str`: Returns modal template

**Templates Include**:
- **Layout Templates**: App shell, dashboard layout, auth layout
- **Component Templates**: Button, Input, Card, Modal, Dropdown
- **Data Templates**: Table, List, Chart, Metric Card
- **Form Templates**: Login form, signup form, settings form

### platform_optimizer.py

Optimizes prompts for specific AI coding platforms.

**Key Functions**:
- `optimize_for_v0(prompt: str) -> str`: Tailors for v0.dev
- `optimize_for_lovable(prompt: str) -> str`: Tailors for Lovable
- `optimize_for_cursor(prompt: str) -> str`: Tailors for Cursor
- `optimize_for_replit(prompt: str) -> str`: Tailors for Replit
- `get_platform_capabilities(platform: str) -> List[str]`: Returns platform feature list

**Platform Optimizations**:
- **v0.dev**: Browser-based, React-focused, visual preview
- **Lovable**: Full-stack, backend + frontend, deployment
- **Cursor**: IDE-integrated, file-aware, multi-file editing
- **Replit**: Quick prototyping, collaborative, instant preview

### design_system_integrator.py

Adds design system references to prompts.

**Key Functions**:
- `get_component_library_docs(library: str) -> str`: Returns documentation URL
- `get_styling_guidelines(framework: str) -> str`: Returns styling guidelines
- `get_icon_set_references(icon_set: str) -> str`: Returns icon documentation
- `generate_component_example(library: str, component: str) -> str`: Creates usage example

**Supported Libraries**:
- shadcn/ui (https://ui.shadcn.com)
- MUI (https://mui.com)
- Chakra UI (https://chakra-ui.com)
- Radix UI (https://www.radix-ui.com)
- Headless UI (https://headlessui.com)

## Best Practices

### Prompt Structure
1. **Start with Context**: What exists, what's been built
2. **Clear Task Description**: What to build in this prompt
3. **Specific Deliverables**: List exact files/components expected
4. **Design References**: Include design system links
5. **Examples**: Show similar components or code patterns
6. **Constraints**: List technical limits and requirements

### Generation Order
1. **System Prompt First**: Establish project context
2. **Layout Prompts**: Build shell/skeleton before features
3. **Component Prompts**: Build in dependency order
4. **Integration Prompts**: Connect components and data
5. **Polish Prompts**: Refine and optimize

### Platform-Specific Tips
- **v0.dev**: Keep prompts focused, one component at a time
- **Lovable**: Can handle multi-component, full-stack prompts
- **Cursor**: Reference specific files for context-aware editing
- **Replit**: Emphasize quick visual feedback

## Limitations

### Input Dependencies
- Requires component architecture from component-analyzer
- Needs PRD analysis for business context
- Tech stack specification improves quality

### Scope Boundaries
- Does NOT execute prompts (user runs them in chosen platform)
- Does NOT write actual code (generates prompts to generate code)
- Does NOT debug generated code (use platform's debugging tools)
- Does NOT handle backend implementation detail (unless specified)

### When NOT to Use This Skill
- For actual code generation (use the generated prompts in v0/Lovable instead)
- For API design (use dedicated API design tools)
- For database migration (use database migration tools)
- Without architecture input (run component-analyzer first)

### Known Constraints
- Prompts are optimized for specified platform
- Generated code quality depends on AI platform capabilities
- Complex features may require multiple iterations
- Design system integration assumes popular libraries

## Integration

**Input From**:
- `component-analyzer` (THOMAS) - Provides component tree and build sequence
- `prd-parser` (SARA) - Provides business context and constraints

**Output Feeds Into**:
- `validation-qa` (RACHEL) - Validates prompt quality
- `export-formatter` - Converts to multiple export formats
- `processing-logger` - Writes prompts to context.md

**Common Workflow**:
```
PRD Document
    ↓
prd-parser (SARA)
    ↓
Component Architecture (THOMAS)
    ↓
Prompt Generator (DONNA)
    ↓
Executable Prompts
    ↓
v0.dev / Lovable / Cursor
    ↓
Generated Code
```

## Prompt Quality Checklist

Each generated prompt should:
- [ ] Start with clear context (what exists, what's next)
- [ ] Have specific, actionable task description
- [ ] List expected deliverables (files, components)
- [ ] Include design system references
- [ ] Provide code examples or similar component links
- [ ] State constraints and requirements clearly
- [ ] Be optimized for target platform
- [ ] Build on previous prompts in sequence

## Error Handling

### Common Errors and Solutions

**Error**: "No components to generate prompts for"
- **Cause**: Component tree is empty or architecture incomplete
- **Solution**: Run component-analyzer first to generate architecture

**Error**: "Unknown design system library"
- **Cause**: Specified library not in supported list
- **Solution**: Use supported library (shadcn/ui, MUI, Chakra UI, etc.)

**Error**: "Platform optimization failed"
- **Cause**: Target platform not recognized
- **Solution**: Use supported platform (v0, lovable, cursor, replit, generic)

**Error**: "Missing tech stack configuration"
- **Cause**: Tech stack not provided or incomplete
- **Solution**: Specify framework, styling, and component library

## Performance Considerations

- **Generation Time**: ~5-10 seconds for full prompt sequence (10-15 prompts)
- **Prompt Count**: Usually 1 prompt per 2-3 components
- **Prompt Length**: 200-500 tokens per prompt (optimized for AI context)
- **Memory Usage**: ~150-250MB for typical architecture

## Version

**Current Version**: 1.0.0
**Last Updated**: December 2024
**Compatibility**: Claude Code, Claude Apps (with Code Execution), API
