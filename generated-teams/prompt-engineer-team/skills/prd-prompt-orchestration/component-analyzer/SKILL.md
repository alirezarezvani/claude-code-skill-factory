---
name: component-analyzer
description: Implementation analyzer that decomposes feature requirements into UI components, data models, logic flows, and dependency graphs with build sequence generation
---

# Component Analyzer

This skill serves as the architectural analysis engine (THOMAS in the orchestration system). It transforms structured PRD requirements into a comprehensive component architecture blueprint, including component hierarchies, dependency graphs, data models, and build sequences for prompt generation.

## Purpose

Component Analyzer bridges the gap between business requirements and technical implementation by:
- **Decomposing Features**: Breaking down features into implementable UI components
- **Mapping Dependencies**: Identifying component relationships and build order
- **Defining Data Models**: Specifying entities, relationships, and schemas
- **Sequencing Build Order**: Creating optimal build sequence for prompt generation
- **Identifying Patterns**: Finding reusable components (cards, inputs, dropdowns)

## Capabilities

### Architecture Design
- **Component Hierarchy**: Creates tree structure of all UI components
- **Visual Representation**: Generates ASCII art or JSON tree diagrams
- **Component Types**: Categorizes into layouts, containers, interactive elements, data displays

### Dependency Analysis
- **Dependency Mapping**: What blocks what (component A requires component B)
- **Critical Path**: Identifies components that unlock others
- **Parallel Opportunities**: Finds components that can be built simultaneously

### Data Modeling
- **Entity Extraction**: Identifies core data entities from features
- **Relationship Mapping**: Defines one-to-one, one-to-many, many-to-many relationships
- **Schema Definition**: Specifies fields, types, and constraints
- **State Management**: Identifies shared vs. component-specific state

### Build Sequencing
- **Build Order**: Optimal sequence for implementing components
- **Prompt Generation Order**: Maps to v0/Lovable workflow (layout first)
- **Milestone Definition**: Creates checkpoints for validation

### Pattern Recognition
- **Reusable Components**: Identifies repeated patterns (cards, forms, tables)
- **Design System Alignment**: Maps components to standard UI patterns
- **Component Library**: Catalogs reusable components for efficiency

## Input Requirements

### Structured PRD Analysis (from prd-parser)

```json
{
  "business_intent": { ... },
  "personas": [ ... ],
  "features": {
    "must_have": [ ... ],
    "should_have": [ ... ]
  },
  "constraints": { ... }
}
```

### Technical Context (Optional but Recommended)
```json
{
  "tech_stack": {
    "framework": "React",
    "styling": "Tailwind CSS",
    "state_management": "Zustand",
    "data_fetching": "React Query"
  },
  "design_system": {
    "components": "shadcn/ui",
    "colors": "brand colors",
    "typography": "Inter"
  }
}
```

## Output Format

### Component Architecture JSON Schema

```json
{
  "metadata": {
    "total_components": 12,
    "max_depth": 4,
    "generated_at": "ISO 8601 timestamp"
  },
  "component_tree": {
    "name": "App",
    "type": "layout",
    "children": [
      {
        "name": "Header",
        "type": "container",
        "props": {},
        "children": [ ... ]
      }
    ]
  },
  "dependencies": [
    {
      "component": "CampaignList",
    "depends_on": ["CampaignCard", "FilterBar"],
      "reason": "Uses these as sub-components"
    }
  ],
  "data_models": [
    {
      "name": "Campaign",
      "fields": [
        {"name": "id", "type": "string", "required": true},
        {"name": "name", "type": "string", "required": true},
        {"name": "status", "type": "enum", "values": ["active", "paused"]}
      ],
      "relationships": [
        {"target": "Metrics", "type": "one-to-many"}
      ]
    }
  ],
  "build_sequence": [
    {
      "step": 1,
      "component": "LayoutShell",
      "description": "Base app layout with header and sidebar",
      "depends_on": [],
      "estimated_prompts": 1
    }
  ],
  "patterns": [
    {
      "name": "DataCard",
      "usage": 4,
      "components": ["ImpressionsCard", "ClicksCard", "ConversionsCard", "CostCard"]
    }
  ]
}
```

## How to Use

### Basic Usage
```
Hey Claude—I just added the "component-analyzer" skill. Can you analyze this PRD and create the component architecture?

[Paste PRD or use output from prd-parser]
```

### With Tech Stack
```
Hey Claude—I just added the "component-analyzer" skill. Can you design the component architecture for this PRD? We're using React with Tailwind CSS and shadcn/ui.

[Paste PRD]
```

### Dependency Analysis Focus
```
Hey Claude—I just added the "component-analyzer" skill. Can you map out all component dependencies and identify the critical build path?

[Paste PRD or JSON output from prd-parser]
```

### Data Model Design
```
Hey Claude—I just added the "component-analyzer" skill. Can you extract and define all data models from these requirements?

[Paste PRD]
```

## Scripts

### component_analyzer.py

Main analysis engine for component architecture generation.

**Key Functions**:
- `analyze_architecture(prd_analysis: Dict) -> Dict`: Main entry point
- `build_component_tree(features: List[Dict]) -> Dict`: Creates component hierarchy
- `map_dependencies(components: List[Dict]) -> List[Dict]`: Identifies dependencies
- `define_data_models(features: List[Dict]) -> List[Dict]`: Extracts data entities
- `sequence_build_order(components: List[Dict], dependencies: List[Dict]) -> List[Dict]`: Creates build sequence
- `identify_patterns(components: List[Dict]) -> List[Dict]`: Finds reusable components

**Classes**:
```python
class Component:
    def __init__(self, name: str, type: str, props: Dict = None):
        self.name = name
        self.type = type  # layout, container, element, data
        self.props = props or {}
        self.children = []
        self.dependencies = []

class ComponentAnalyzer:
    def __init__(self, prd_analysis: Dict, tech_stack: Dict = None):
        self.prd = prd_analysis
        self.tech_stack = tech_stack or {}
        self.components = []
        self.data_models = []

    def analyze(self) -> Dict:
        """Execute complete architecture analysis"""
        pass
```

### dependency_mapper.py

Maps component dependencies and build relationships.

**Key Functions**:
- `extract_dependencies(component: Component, all_components: List[Component]) -> List[str]`: Finds direct dependencies
- `build_dependency_graph(components: List[Component]) -> Dict`: Creates dependency graph
- `find_critical_path(graph: Dict) -> List[str]`: Identifies critical build path
- `detect_cycles(graph: Dict) -> List[List[str]]`: Finds circular dependencies
- `suggest_build_order(graph: Dict) -> List[List[str]]`: Groups components by build level

### data_modeler.py

Extracts and defines data models from features.

**Key Functions**:
- `extract_entities(features: List[Dict]) -> List[Entity]`: Identifies data entities
- `infer_relationships(entities: List[Entity]) -> List[Relationship]`: Maps relationships
- `define_schemas(entities: List[Entity]) -> List[Schema]`: Creates database schemas
- `identify_state_requirements(models: List[Entity]) -> Dict`: Maps state management needs

**Entity Types Detected**:
- Nouns in feature descriptions (User, Campaign, Metric)
- Objects in data flows (Report, Dashboard, Settings)
- External entities (Platform, Account, Integration)

### build_sequencer.py

Generates optimal build sequence for implementation.

**Key Functions**:
- `topological_sort(components: List[Component], dependencies: List[Dict]) -> List[Component]`: Orders components
- `group_by_level(sorted_components: List[Component]) -> List[List[Component]]`: Groups by dependency level
- `generate_build_steps(groups: List[List[Component]]) -> List[BuildStep]`: Creates build steps
- `estimate_prompts_per_step(step: BuildStep) -> int`: Estimates prompts needed
- `validate_sequence(sequence: List[BuildStep]) -> bool`: Checks for invalid dependencies

### pattern_detector.py

Identifies reusable component patterns.

**Key Functions**:
- `detect_card_patterns(components: List[Component]) -> List[Pattern]`: Finds card-like components
- `detect_form_patterns(components: List[Component]) -> List[Pattern]`: Finds form patterns
- `detect_table_patterns(components: List[Component]) -> List[Pattern]`: Finds table patterns
- `suggest_abstraction(pattern: Pattern) -> Component`: Suggests reusable component

**Common Patterns**:
- **DataCard**: Display metrics with labels and values
- **FormField**: Input with label, validation, error message
- **TableRow**: Repeating row structure for data tables
- **Modal**: Overlay container with header, body, footer
- **Dropdown**: Select input with options

## Best Practices

### Input Preparation
1. **Use Structured Output**: Feed from prd-parser for best results
2. **Specify Tech Stack**: Include framework, styling, state management
3. **Define Design System**: Specify component library (shadcn/ui, MUI, etc.)
4. **Prioritize Features**: Ensure MUST features are marked

### Architecture Review
1. **Check Tree Depth**: Deep trees (>5 levels) may indicate over-nesting
2. **Validate Dependencies**: Ensure no circular dependencies exist
3. **Review Data Models**: Confirm all entities have required fields
4. **Verify Build Sequence**: Ensure dependencies are satisfied

### Prompt Generation Alignment
1. **Layout First**: Build sequence should start with shell/layout
2. **Component Order**: Build parent before children
3. **Data Flow**: Build data sources before data consumers
4. **Incremental**: Each step should build on previous

## Limitations

### Input Dependencies
- Requires structured PRD analysis (use prd-parser first)
- Tech stack assumptions affect component design
- Design system knowledge improves pattern detection

### Scope Boundaries
- Does NOT generate actual code (use prompt-generator for that)
- Does NOT estimate development time or resources
- Does NOT create database migrations (only schema definitions)
- Does NOT handle authentication implementation details

### When NOT to Use This Skill
- For actual code generation (use prompt-generator instead)
- For API design (use api-designer skill instead)
- For database schema migration (use database-migration tools)
- When PRD lacks technical context (add tech stack first)

### Known Constraints
- Component patterns are based on common React/UI patterns
- Dependency detection assumes typical React component composition
- Data model inference relies on feature description quality

## Integration

**Input From**:
- `prd-parser` (SARA) - Provides structured feature requirements

**Output Feeds Into**:
- `prompt-generator` (DONNA) - Uses component tree and build sequence
- `processing-logger` - Writes architecture to context.md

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
    ↓
Prompt Sequence
```

## Component Type Categories

### Layout Components
- App Shell, Page Container, Section, Grid, Flex

### Container Components
- Header, Sidebar, Footer, Modal, Panel, Card

### Interactive Components
- Button, Input, Dropdown, Toggle, Slider, Form

### Data Display Components
- Table, List, Chart, Metric, Badge, Tag

### Navigation Components
- Link, Breadcrumb, Tabs, Menu, Pagination

## Error Handling

### Common Errors and Solutions

**Error**: "No components detected"
- **Cause**: Features are too abstract or lack UI descriptions
- **Solution**: Add UI-specific descriptions to features

**Error**: "Circular dependency detected"
- **Cause**: Components reference each other
- **Solution**: Refactor to share state through parent or context

**Error**: "Unable to infer data model"
- **Cause**: Features don't reference specific entities
- **Solution**: Explicitly describe data entities and their fields

**Error**: "Build sequence validation failed"
- **Cause**: Dependency graph is inconsistent
- **Solution**: Review and correct dependency mappings

## Performance Considerations

- **Processing Time**: ~3-7 seconds for typical architecture (10-20 components)
- **Memory Usage**: ~100-200MB for average PRD
- **Component Count**: Typically 1-2 components per feature
- **Tree Depth**: Usually 3-5 levels for well-architected apps

## Version

**Current Version**: 1.0.0
**Last Updated**: December 2024
**Compatibility**: Claude Code, Claude Apps (with Code Execution), API
