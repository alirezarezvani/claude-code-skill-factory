# How to Use Component Analyzer

Hey Claude—I just added the "component-analyzer" skill. Can you analyze this PRD and create the component architecture?

## What This Skill Does

Component Analyzer (THOMAS) transforms structured PRD requirements into comprehensive component architecture, including:
- Component hierarchy trees
- Dependency mappings
- Data model definitions
- Build sequences for implementation
- Reusable component patterns

## Example Invocations

### Example 1: Full Architecture Analysis
```
Hey Claude—I just added the "component-analyzer" skill. Can you analyze this PRD and generate the complete component architecture?

[Paste PRD or prd-parser JSON output]
```

### Example 2: With Tech Stack Specification
```
Hey Claude—I just added the "component-analyzer" skill. Can you design the component architecture? We're using React with Tailwind CSS, shadcn/ui components, and Zustand for state management.

[Paste PRD]
```

### Example 3: Dependency Mapping Focus
```
Hey Claude—I just added the "component-analyzer" skill. Can you map out all component dependencies and identify the critical build path?

[Paste PRD or prd-parser output]
```

### Example 4: Data Model Design
```
Hey Claude—I just added the "component-analyzer" skill. Can you extract and define all the data models from these requirements? I need entity relationships and field definitions.

[Paste PRD]
```

## What to Provide

- **PRD Analysis Output**: JSON from prd-parser (recommended)
- OR **Raw PRD Content**: Raw text PRD (will be parsed first)
- **Tech Stack** (Optional): Framework, styling, state management, component library

## What You'll Get

- **Component Tree**: Hierarchical structure of all UI components
- **Dependencies**: What each component depends on
- **Data Models**: Entities with fields, types, and relationships
- **Build Sequence**: Optimal order to build components
- **Patterns**: Reusable components identified

## Output Format

```json
{
  "metadata": {
    "total_components": 15,
    "max_depth": 4
  },
  "component_tree": { ... },
  "dependencies": [ ... ],
  "data_models": [ ... ],
  "build_sequence": [ ... ],
  "patterns": [ ... ]
}
```

## Best Practices

1. **Use prd-parser Output**: Get best results by feeding from prd-parser
2. **Specify Tech Stack**: Include React, Vue, Angular for better component design
3. **Define Design System**: Specify shadcn/ui, MUI, Chakra UI for pattern matching
4. **Review Build Sequence**: Verify dependencies make sense before implementation

## Integration with Other Skills

**Input From**:
- `prd-parser` (SARA) - Provides structured feature requirements

**Output Feeds Into**:
- `prompt-generator` (DONNA) - Uses component tree and build sequence
- `processing-logger` - Writes architecture to context.md blackboard

## Component Types Detected

- **Layout**: App shell, page containers, grids, sections
- **Container**: Cards, panels, modals, lists, tables
- **Element**: Buttons, inputs, forms, toggles, dropdowns
- **Data**: Charts, metrics, stats, indicators
- **Navigation**: Headers, sidebars, menus, breadcrumbs

## Build Sequence Strategy

1. **Layout First**: Build shell and navigation structure
2. **Atomic Components**: Build smallest reusable elements
3. **Composite Components**: Assemble containers from atoms
4. **Feature Components**: Complete feature implementations
5. **Integration**: Connect data sources and state

## Common Issues

**No components detected**: Features may be too abstract. Add UI-specific descriptions.

**Circular dependencies**: Components reference each other. Refactor to use shared state.

**Missing data models**: Features don't reference specific entities. Add entity descriptions.
