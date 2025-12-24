#!/usr/bin/env python3
"""
Component Analyzer - Implementation analyzer for component architecture design.

Decomposes feature requirements into UI components, data models, dependency graphs,
and build sequences for prompt generation.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Optional, Set, Tuple
import re
import json
from datetime import datetime
from dataclasses import dataclass, field
from collections import defaultdict, deque


@dataclass
class Component:
    """Represents a UI component in the architecture."""
    name: str
    type: str  # layout, container, element, data, navigation
    props: Dict[str, Any] = field(default_factory=dict)
    children: List['Component'] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    description: str = ""
    reusable: bool = False
    pattern: Optional[str] = None


@dataclass
class DataField:
    """Represents a field in a data model."""
    name: str
    type: str  # string, number, boolean, enum, array, object
    required: bool = True
    constraints: Dict[str, Any] = field(default_factory=dict)
    description: str = ""


@dataclass
class DataModel:
    """Represents a data entity/model."""
    name: str
    fields: List[DataField]
    relationships: List[Dict[str, str]] = field(default_factory=list)
    primary_key: str = "id"
    description: str = ""


@dataclass
class BuildStep:
    """Represents a step in the build sequence."""
    step: int
    component: str
    description: str
    depends_on: List[str] = field(default_factory=list)
    estimated_prompts: int = 1
    parallel_group: int = 0


@dataclass
class Pattern:
    """Represents a reusable component pattern."""
    name: str
    usage: int
    components: List[str]
    template_props: Dict[str, Any] = field(default_factory=dict)


class ComponentAnalyzer:
    """
    Analyzes PRD requirements and generates component architecture.

    Creates component hierarchies, dependency graphs, data models,
    and build sequences for implementation.
    """

    # Component type patterns
    LAYOUT_PATTERNS = [
        r'\b(app|shell|layout|container|page|wrapper|main)\b',
        r'\b(header|sidebar|footer|navigation)\b'
    ]
    CONTAINER_PATTERNS = [
        r'\b(card|panel|section|modal|dialog|drawer)\b',
        r'\b(list|grid|table|carousel)\b'
    ]
    ELEMENT_PATTERNS = [
        r'\b(button|input|field|form|select|dropdown)\b',
        r'\b(toggle|switch|slider|checkbox|radio)\b'
    ]
    DATA_PATTERNS = [
        r'\b(chart|graph|metric|stat|indicator)\b',
        r'\b(display|show|view|render)\s+\w+\s+(data|info|details)\b'
    ]

    # Data entity patterns (nouns in feature descriptions)
    ENTITY_PATTERNS = [
        r'\b(user|customer|account|profile)\b',
        r'\b(product|item|inventory|catalog)\b',
        r'\b(order|transaction|payment|invoice)\b',
        r'\b(campaign|ad|impression|click|conversion)\b',
        r'\b(report|dashboard|analytics|metric)\b'
    ]

    def __init__(self, prd_analysis: Dict[str, Any], tech_stack: Optional[Dict] = None):
        """
        Initialize the component analyzer.

        Args:
            prd_analysis: Structured PRD analysis from prd-parser
            tech_stack: Optional tech stack configuration
        """
        self.prd = prd_analysis
        self.tech_stack = tech_stack or {}
        self.components: List[Component] = []
        self.data_models: List[DataModel] = []
        self.dependencies: List[Dict[str, Any]] = []
        self.patterns: List[Pattern] = []

    def analyze(self) -> Dict[str, Any]:
        """
        Execute complete architecture analysis.

        Returns:
            Complete component architecture specification
        """
        # Extract features from PRD
        all_features = (
            self.prd.get("features", {}).get("must_have", []) +
            self.prd.get("features", {}).get("should_have", [])
        )

        # Build component tree from features
        component_tree = self._build_component_tree(all_features)

        # Map dependencies
        self.dependencies = self._map_dependencies(self.components)

        # Define data models
        self.data_models = self._define_data_models(all_features)

        # Sequence build order
        build_sequence = self._sequence_build_order(self.components, self.dependencies)

        # Identify patterns
        self.patterns = self._identify_patterns(self.components)

        return {
            "metadata": {
                "total_components": len(self.components),
                "max_depth": self._calculate_tree_depth(component_tree),
                "generated_at": datetime.now().isoformat()
            },
            "component_tree": self._serialize_tree(component_tree),
            "dependencies": self.dependencies,
            "data_models": [self._serialize_model(m) for m in self.data_models],
            "build_sequence": [self._serialize_build_step(s) for s in build_sequence],
            "patterns": [self._serialize_pattern(p) for p in self.patterns]
        }

    def _build_component_tree(self, features: List[Dict]) -> Component:
        """Build hierarchical component tree from features."""
        # Create root app component
        root = Component(
            name="App",
            type="layout",
            description="Root application component"
        )

        # Create layout shell
        shell = Component(
            name="LayoutShell",
            type="layout",
            description="Main layout with header, sidebar, and content area"
        )
        root.children.append(shell)

        # Add header
        header = self._create_component_from_feature("Header", "navigation", {})
        shell.children.append(header)

        # Add sidebar (if multiple main sections)
        if len(features) > 3:
            sidebar = self._create_component_from_feature("Sidebar", "navigation", {})
            shell.children.append(sidebar)

        # Add main content area
        main_content = Component(
            name="MainContent",
            type="container",
            description="Main content area"
        )
        shell.children.append(main_content)

        # Process features into components
        for feature in features:
            feature_components = self._feature_to_components(feature)
            main_content.children.extend(feature_components)
            self.components.extend(feature_components)

        self.components.extend([root, shell, header, main_content])
        return root

    def _create_component_from_feature(self, name: str, comp_type: str, props: Dict) -> Component:
        """Create a component with appropriate type and props."""
        return Component(
            name=name,
            type=comp_type,
            props=props,
            description=self._infer_description(name, comp_type)
        )

    def _feature_to_components(self, feature: Dict) -> List[Component]:
        """Convert a feature into one or more components."""
        description = feature.get("description", "")
        components = []

        # Determine component type from feature description
        comp_type = self._classify_component_type(description)

        # Create primary component
        comp_name = self._generate_component_name(description, comp_type)
        primary = Component(
            name=comp_name,
            type=comp_type,
            description=description
        )
        components.append(primary)

        # Add child components based on type
        if comp_type == "container":
            # Add common child elements
            if "form" in description.lower():
                components.extend(self._create_form_components(primary))
            elif "table" in description.lower() or "list" in description.lower():
                components.extend(self._create_table_components(primary))
            elif "dashboard" in description.lower():
                components.extend(self._create_dashboard_components(primary))

        return components

    def _classify_component_type(self, description: str) -> str:
        """Classify component type from description."""
        desc_lower = description.lower()

        for pattern in self.ELEMENT_PATTERNS:
            if re.search(pattern, desc_lower):
                return "element"

        for pattern in self.CONTAINER_PATTERNS:
            if re.search(pattern, desc_lower):
                return "container"

        for pattern in self.DATA_PATTERNS:
            if re.search(pattern, desc_lower):
                return "data"

        for pattern in self.LAYOUT_PATTERNS:
            if re.search(pattern, desc_lower):
                return "layout"

        return "container"  # Default

    def _generate_component_name(self, description: str, comp_type: str) -> str:
        """Generate a component name from description."""
        # Extract key nouns
        words = re.findall(r'\b[A-Z][a-z]+\b', description)

        if not words:
            words = description.split()[:3]

        # Filter out non-nouns and common words
        stop_words = {'the', 'a', 'an', 'for', 'with', 'and', 'or', 'to', 'from'}
        filtered = [w for w in words if w.lower() not in stop_words and len(w) > 2]

        if filtered:
            return ''.join(filtered) + comp_type.capitalize()

        return f"{comp_type.capitalize()}Component"

    def _infer_description(self, name: str, comp_type: str) -> str:
        """Generate a default description for a component."""
        type_descriptions = {
            "layout": f"Layout component for {name}",
            "container": f"Container component displaying {name}",
            "element": f"Interactive {name} element",
            "data": f"Data display component for {name}",
            "navigation": f"Navigation component for {name}"
        }
        return type_descriptions.get(comp_type, f"{name} component")

    def _create_form_components(self, parent: Component) -> List[Component]:
        """Create standard form child components."""
        return [
            Component(
                name=f"{parent.name}Field",
                type="element",
                description=f"Form field for {parent.name}"
            )
        ]

    def _create_table_components(self, parent: Component) -> List[Component]:
        """Create standard table child components."""
        return [
            Component(
                name=f"{parent.name}Header",
                type="element",
                description=f"Table header for {parent.name}"
            ),
            Component(
                name=f"{parent.name}Row",
                type="element",
                description=f"Table row for {parent.name}",
                reusable=True
            )
        ]

    def _create_dashboard_components(self, parent: Component) -> List[Component]:
        """Create standard dashboard child components."""
        metrics = ["Impressions", "Clicks", "Conversions", "Cost"]
        components = []

        for metric in metrics:
            components.append(Component(
                name=f"{metric}Card",
                type="data",
                description=f"Display {metric.lower()} metric",
                reusable=True,
                pattern="DataCard"
            ))

        return components

    def _map_dependencies(self, components: List[Component]) -> List[Dict[str, Any]]:
        """Map dependencies between components."""
        dependencies = []
        component_map = {c.name: c for c in components}

        for component in components:
            # Parent components depend on children
            for child in component.children:
                if child.name in component_map:
                    dependencies.append({
                        "component": component.name,
                        "depends_on": [child.name],
                        "reason": f"Contains {child.name} as child",
                        "type": "composition"
                    })

            # Container components may depend on data components
            if component.type == "container":
                data_children = [c for c in component.children if c.type == "data"]
                if data_children:
                    dependencies.append({
                        "component": component.name,
                        "depends_on": [c.name for c in data_children],
                        "reason": "Displays data from child components",
                        "type": "data_dependency"
                    })

        return dependencies

    def _define_data_models(self, features: List[Dict]) -> List[DataModel]:
        """Extract and define data models from features."""
        models = []
        entities_found = set()

        for feature in features:
            description = feature.get("description", "")

            # Find potential entities
            for pattern in self.ENTITY_PATTERNS:
                matches = re.findall(pattern, description, re.IGNORECASE)
                for match in matches:
                    entity_name = match.capitalize()
                    if entity_name not in entities_found:
                        entities_found.add(entity_name)
                        model = self._create_data_model(entity_name, description)
                        models.append(model)

        # Add common models if none found
        if not models:
            models.append(self._create_default_model())

        return models

    def _create_data_model(self, name: str, context: str) -> DataModel:
        """Create a data model from entity name and context."""
        # Infer fields from context
        fields = [
            DataField(name="id", type="string", required=True),
            DataField(name="name", type="string", required=True),
            DataField(name="createdAt", type="string", required=True, description="ISO timestamp")
        ]

        # Add type-specific fields
        if name == "User":
            fields.extend([
                DataField(name="email", type="string", required=True),
                DataField(name="role", type="string")
            ])
        elif name == "Campaign":
            fields.extend([
                DataField(name="status", type="enum", constraints={"values": ["active", "paused", "completed"]}),
                DataField(name="budget", type="number"),
                DataField(name="platform", type="string")
            ])
        elif "Metric" in name or name in ["Impressions", "Clicks", "Conversions"]:
            fields.extend([
                DataField(name="value", type="number", required=True),
                DataField(name="date", type="string"),
                DataField(name="change", type="number")
            ])

        return DataModel(
            name=name,
            fields=fields,
            description=f"{name} data model"
        )

    def _create_default_model(self) -> DataModel:
        """Create a default data model."""
        return DataModel(
            name="Item",
            fields=[
                DataField(name="id", type="string", required=True),
                DataField(name="title", type="string", required=True),
                DataField(name="description", type="string"),
                DataField(name="status", type="string")
            ],
            description="Default item model"
        )

    def _sequence_build_order(self, components: List[Component], dependencies: List[Dict]) -> List[BuildStep]:
        """Generate optimal build sequence."""
        # Topological sort
        sorted_components = self._topological_sort(components, dependencies)

        # Group by dependency level (what can be built in parallel)
        groups = self._group_by_level(sorted_components, dependencies)

        # Generate build steps
        sequence = []
        step_num = 1

        for group in groups:
            # Filter out root/container, focus on buildable components
            buildable = [c for c in group if c.type != "layout"]

            if not buildable:
                continue

            for component in buildable:
                # Find what this component depends on
                comp_deps = []
                for dep in dependencies:
                    if dep["component"] == component.name:
                        comp_deps = dep.get("depends_on", [])
                        break

                step = BuildStep(
                    step=step_num,
                    component=component.name,
                    description=component.description or f"Build {component.name}",
                    depends_on=comp_deps,
                    estimated_prompts=self._estimate_prompts(component),
                    parallel_group=len(groups) - list(groups).index(group)
                )
                sequence.append(step)
                step_num += 1

        return sequence

    def _topological_sort(self, components: List[Component], dependencies: List[Dict]) -> List[Component]:
        """Sort components by dependency order (Kahn's algorithm)."""
        # Build adjacency list and in-degree count
        in_degree = {c.name: 0 for c in components}
        adj_list = {c.name: [] for c in components}

        for dep in dependencies:
            for dep_name in dep.get("depends_on", []):
                if dep_name in adj_list:
                    adj_list[dep_name].append(dep["component"])
                    in_degree[dep["component"]] = in_degree.get(dep["component"], 0) + 1

        # Start with components having no dependencies
        queue = deque([name for name, degree in in_degree.items() if degree == 0])
        result = []

        while queue:
            name = queue.popleft()
            component = next((c for c in components if c.name == name), None)
            if component:
                result.append(component)

            for neighbor in adj_list[name]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        return result

    def _group_by_level(self, sorted_components: List[Component], dependencies: List[Dict]) -> List[List[Component]]:
        """Group components by dependency level for parallel build."""
        levels = []
        remaining = set(c.name for c in sorted_components)
        processed = set()

        while remaining - processed:
            # Find components with all dependencies processed
            current_level = []
            for name in remaining - processed:
                deps = set()
                for dep in dependencies:
                    if dep["component"] == name:
                        deps = set(dep.get("depends_on", []))
                        break

                if deps.issubset(processed):
                    component = next((c for c in sorted_components if c.name == name), None)
                    if component:
                        current_level.append(component)

            if not current_level:
                # Circular dependency or orphan, add remaining
                current_level = [c for c in sorted_components if c.name in (remaining - processed)]

            levels.append(current_level)
            processed.update(c.name for c in current_level)

        return levels

    def _estimate_prompts(self, component: Component) -> int:
        """Estimate number of prompts needed to build component."""
        # Base prompts
        base = 1

        # Add prompts for children
        if component.children:
            base += min(len(component.children), 3)

        # Add prompts for complex types
        if component.type == "data":
            base += 1
        elif component.type == "container" and len(component.children) > 2:
            base += 1

        return min(base, 5)  # Cap at 5 prompts per component

    def _identify_patterns(self, components: List[Component]) -> List[Pattern]:
        """Identify reusable component patterns."""
        patterns = []

        # Group by structural similarity
        card_components = [c for c in components if c.pattern == "DataCard"]
        if len(card_components) >= 2:
            patterns.append(Pattern(
                name="DataCard",
                usage=len(card_components),
                components=[c.name for c in card_components],
                template_props={
                    "title": "string",
                    "value": "number",
                    "change": "number (optional)",
                    "icon": "string (optional)"
                }
            ))

        # Find reusable row components
        row_components = [c for c in components if "Row" in c.name]
        if len(row_components) >= 2:
            patterns.append(Pattern(
                name="TableRow",
                usage=len(row_components),
                components=[c.name for c in row_components]
            ))

        # Find field components
        field_components = [c for c in components if "Field" in c.name]
        if len(field_components) >= 3:
            patterns.append(Pattern(
                name="FormField",
                usage=len(field_components),
                components=[c.name for c in field_components]
            ))

        return patterns

    def _calculate_tree_depth(self, root: Component) -> int:
        """Calculate maximum depth of component tree."""
        if not root.children:
            return 1
        return 1 + max((self._calculate_tree_depth(child) for child in root.children), default=0)

    def _serialize_tree(self, component: Component) -> Dict:
        """Serialize component tree to dict."""
        return {
            "name": component.name,
            "type": component.type,
            "description": component.description,
            "props": component.props,
            "children": [self._serialize_tree(child) for child in component.children]
        }

    def _serialize_model(self, model: DataModel) -> Dict:
        """Serialize data model to dict."""
        return {
            "name": model.name,
            "fields": [
                {
                    "name": f.name,
                    "type": f.type,
                    "required": f.required,
                    "constraints": f.constraints,
                    "description": f.description
                }
                for f in model.fields
            ],
            "relationships": model.relationships,
            "primary_key": model.primary_key,
            "description": model.description
        }

    def _serialize_build_step(self, step: BuildStep) -> Dict:
        """Serialize build step to dict."""
        return {
            "step": step.step,
            "component": step.component,
            "description": step.description,
            "depends_on": step.depends_on,
            "estimated_prompts": step.estimated_prompts,
            "parallel_group": step.parallel_group
        }

    def _serialize_pattern(self, pattern: Pattern) -> Dict:
        """Serialize pattern to dict."""
        return {
            "name": pattern.name,
            "usage": pattern.usage,
            "components": pattern.components,
            "template_props": pattern.template_props
        }


def main():
    """CLI entry point for component analysis."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python component_analyzer.py <prd_analysis.json>")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        prd_analysis = json.load(f)

    analyzer = ComponentAnalyzer(prd_analysis)
    result = analyzer.analyze()

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
