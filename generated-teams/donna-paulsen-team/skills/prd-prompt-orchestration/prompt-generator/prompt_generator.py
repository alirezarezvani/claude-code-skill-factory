#!/usr/bin/env python3
"""
Prompt Generator - Implementation generator for creating executable prompts.

Transforms component architecture and PRD analysis into focused, step-by-step
prompts optimized for AI coding platforms like v0.dev and Lovable.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Optional
import json
from datetime import datetime
from dataclasses import dataclass, field


@dataclass
class PromptStep:
    """Represents a single prompt in the generation sequence."""
    step: int
    name: str
    prompt: str
    depends_on: List[str] = field(default_factory=list)
    expected_output: List[str] = field(default_factory=list)
    design_notes: Dict[str, str] = field(default_factory=dict)
    examples: List[str] = field(default_factory=list)
    constraints: List[str] = field(default_factory=list)
    platform_notes: str = ""


class PromptGenerator:
    """
    Generates executable prompts from component architecture.

    Creates system prompt, layout prompts, and component-specific prompts
    optimized for AI coding platforms.
    """

    # Design system documentation URLs
    DESIGN_SYSTEMS = {
        "shadcn/ui": "https://ui.shadcn.com",
        "mui": "https://mui.com",
        "chakra-ui": "https://chakra-ui.com",
        "radix-ui": "https://www.radix-ui.com",
        "headless-ui": "https://headlessui.com",
        "antd": "https://ant.design"
    }

    # Platform-specific optimizations
    PLATFORM_CAPABILITIES = {
        "v0.dev": {
            "description": "Browser-based React development with real-time preview",
            "strengths": ["UI components", "styling", "responsive design"],
            "limits": ["single file", "frontend-only", "no backend"]
        },
        "lovable": {
            "description": "Full-stack AI application builder with deployment",
            "strengths": ["full-stack", "database", "API", "deployment"],
            "limits": ["requires context", "multi-step complexity"]
        },
        "cursor": {
            "description": "AI-powered IDE with context-aware code generation",
            "strengths": ["multi-file", "codebase awareness", "refactoring"],
            "limits": ["IDE required", "file references needed"]
        },
        "replit": {
            "description": "Online IDE with collaborative AI coding",
            "strengths": ["quick prototyping", "collaboration", "instant preview"],
            "limits": ["smaller projects", "limited context"]
        }
    }

    def __init__(
        self,
        architecture: Dict[str, Any],
        prd_analysis: Dict[str, Any],
        tech_stack: Optional[Dict[str, str]] = None
    ):
        """
        Initialize the prompt generator.

        Args:
            architecture: Component architecture from component-analyzer
            prd_analysis: PRD analysis from prd-parser
            tech_stack: Tech stack configuration
        """
        self.architecture = architecture
        self.prd = prd_analysis
        self.tech_stack = tech_stack or {}
        self.prompts: List[PromptStep] = []

    def generate_all(
        self,
        target_platform: str = "v0.dev"
    ) -> Dict[str, Any]:
        """
        Generate complete prompt sequence.

        Args:
            target_platform: Target AI coding platform

        Returns:
            Complete prompt specification
        """
        # Generate system prompt
        system_prompt = self._generate_system_prompt()

        # Generate component prompts from build sequence
        build_sequence = self.architecture.get("build_sequence", [])
        component_tree = self.architecture.get("component_tree", {})
        patterns = self.architecture.get("patterns", [])

        for build_step in build_sequence:
            prompt = self._generate_component_prompt(
                build_step,
                component_tree,
                patterns,
                target_platform
            )
            self.prompts.append(prompt)

        return {
            "metadata": {
                "total_prompts": len(self.prompts) + 1,  # +1 for system prompt
                "target_platform": target_platform,
                "generated_at": datetime.now().isoformat()
            },
            "system_prompt": {
                "title": "Project Context & Setup",
                "prompt": system_prompt,
                "design_system": self.DESIGN_SYSTEMS.get(
                    self.tech_stack.get("components", "shadcn/ui"),
                    "https://ui.shadcn.com"
                )
            },
            "prompts": [self._serialize_prompt(p) for p in self.prompts]
        }

    def _generate_system_prompt(self) -> str:
        """Generate the system prompt establishing project context."""
        prd_title = self.prd.get("metadata", {}).get("prd_title", "this application")
        business_intent = self.prd.get("business_intent", {})
        personas = self.prd.get("personas", [])

        framework = self.tech_stack.get("framework", "React")
        styling = self.tech_stack.get("styling", "Tailwind CSS")
        components = self.tech_stack.get("components", "shadcn/ui")
        state = self.tech_stack.get("state", "React hooks")

        prompt = f"""# Project: {prd_title}

## Context
You are building a web application with the following context:

**Problem**: {business_intent.get("problem_statement", "Solve user problems through great software")}

**Solution**: {business_intent.get("value_proposition", "Provide value to users")}

## Technical Stack

- **Framework**: {framework}
- **Styling**: {styling}
- **Component Library**: {components} (https://ui.shadcn.com)
- **State Management**: {state}
- **Icons**: {self.tech_stack.get("icons", "Lucide React")}

## Design Principles

1. **Use {components} components**: Before building custom components, check if {components} has a suitable component
2. **Follow accessibility guidelines**: Ensure all components are keyboard navigable and screen-reader friendly
3. **Mobile-first responsive**: Design for mobile first, then enhance for larger screens
4. **Clean, maintainable code**: Use descriptive names, extract reusable logic, add comments for complex logic

## Code Style

- Use TypeScript for type safety
- Follow React best practices (hooks, functional components)
- Use {styling} utility classes for styling
- Keep components small and focused
- Extract reusable logic into custom hooks

## User Personas

"""

        for persona in personas[:3]:  # Limit to top 3 for context
            prompt += f"\n**{persona['name']}**: {persona.get('role', 'User')}\n"
            if persona.get('goals'):
                prompt += f"- Goals: {', '.join(persona['goals'][:2])}\n"

        return prompt

    def _generate_component_prompt(
        self,
        build_step: Dict[str, Any],
        component_tree: Dict[str, Any],
        patterns: List[Dict[str, Any]],
        platform: str
    ) -> PromptStep:
        """Generate a prompt for a single component build step."""

        component_name = build_step.get("component", "")
        description = build_step.get("description", "")
        depends_on = build_step.get("depends_on", [])
        step_num = build_step.get("step", 1)

        # Find component details
        component_info = self._find_component_in_tree(component_name, component_tree)

        # Build context from dependencies
        context = self._build_context_string(depends_on, step_num)

        # Generate main task prompt
        task_prompt = self._generate_task_prompt(
            component_name,
            description,
            component_info
        )

        # Expected outputs
        expected_outputs = self._generate_expected_outputs(
            component_name,
            component_info
        )

        # Design notes
        design_notes = self._generate_design_notes(component_name, component_info)

        # Examples
        examples = self._generate_examples(component_name, component_info, patterns)

        # Constraints
        constraints = self._generate_constraints(component_name, component_info)

        # Platform-specific notes
        platform_notes = self._get_platform_notes(platform, component_info)

        # Combine into full prompt
        full_prompt = f"""# Step {step_num}: {component_name}

## Context
{context}

## Task
{task_prompt}
"""

        if expected_outputs:
            full_prompt += f"""
## Expected Output
"""
            for output in expected_outputs:
                full_prompt += f"- {output}\n"

        if design_notes:
            full_prompt += f"""
## Design Notes
"""
            for key, value in design_notes.items():
                full_prompt += f"- **{key}**: {value}\n"

        if examples:
            full_prompt += f"""
## Reference Examples
"""
            for example in examples:
                full_prompt += f"- {example}\n"

        if constraints:
            full_prompt += f"""
## Constraints
"""
            for constraint in constraints:
                full_prompt += f"- {constraint}\n"

        if platform_notes:
            full_prompt += f"""
## Platform Notes ({platform})
{platform_notes}
"""

        return PromptStep(
            step=step_num,
            name=component_name,
            prompt=full_prompt.strip(),
            depends_on=depends_on,
            expected_output=expected_outputs,
            design_notes=design_notes,
            examples=examples,
            constraints=constraints,
            platform_notes=platform_notes
        )

    def _find_component_in_tree(
        self,
        component_name: str,
        tree: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Find component details in the component tree."""
        if tree.get("name") == component_name:
            return tree

        for child in tree.get("children", []):
            result = self._find_component_in_tree(component_name, child)
            if result:
                return result

        return None

    def _build_context_string(self, depends_on: List[str], current_step: int) -> str:
        """Build context string from dependencies."""
        if not depends_on:
            return "This is the first step. Create a new project."

        context = f"In previous steps, we created: {', '.join(depends_on)}. "
        context += f"Now build {self._get_ordinal(current_step)} component. "
        context += "Use the existing components as dependencies."
        return context

    def _get_ordinal(self, n: int) -> str:
        """Get ordinal suffix for number."""
        if 11 <= n <= 13:
            return f"{n}th"
        return {1: "1st", 2: "2nd", 3: "3rd"}.get(n % 10, f"{n}th") + " component"

    def _generate_task_prompt(
        self,
        component_name: str,
        description: str,
        component_info: Optional[Dict[str, Any]]
    ) -> str:
        """Generate the main task prompt."""
        comp_type = component_info.get("type", "container") if component_info else "container"

        type_instructions = {
            "layout": f"Create a layout component that provides structure for child components.",
            "container": f"Create a container component that displays content and may have child components.",
            "element": f"Create an interactive element component with proper event handling.",
            "data": f"Create a data display component that renders data in a user-friendly way.",
            "navigation": f"Create a navigation component that enables user navigation."
        }

        instruction = type_instructions.get(comp_type, "Create a React component.")

        if description:
            instruction += f"\n\nDescription: {description}"

        instruction += f"\n\nComponent name: {component_name}"

        return instruction

    def _generate_expected_outputs(
        self,
        component_name: str,
        component_info: Optional[Dict[str, Any]]
    ) -> List[str]:
        """Generate list of expected outputs."""
        outputs = []

        # Main component file
        framework = self.tech_stack.get("framework", "React")
        if framework == "React":
            outputs.append(f"{component_name}.tsx component file")
        elif framework == "Vue":
            outputs.append(f"{component_name}.vue component file")
        else:
            outputs.append(f"{component_name} component file")

        # Child components if any
        if component_info:
            for child in component_info.get("children", []):
                child_name = child.get("name", "")
                if child_name:
                    outputs.append(f"{child_name} (child component)")

        # Styling
        styling = self.tech_stack.get("styling", "")
        if "Tailwind" in styling:
            outputs.append("Tailwind CSS utility classes for styling")
        elif "CSS" in styling:
            outputs.append("Appropriate CSS styling")

        return outputs

    def _generate_design_notes(
        self,
        component_name: str,
        component_info: Optional[Dict[str, Any]]
    ) -> Dict[str, str]:
        """Generate design-specific notes."""
        notes = {}

        components_lib = self.tech_stack.get("components", "shadcn/ui")
        notes["Component Library"] = f"Use {components_lib} when possible"

        styling = self.tech_stack.get("styling", "Tailwind CSS")
        notes["Styling"] = styling

        # Responsive design
        notes["Responsive"] = "Ensure mobile-responsive with breakpoints at sm(640px), md(768px), lg(1024px)"

        # Accessibility
        notes["Accessibility"] = "Include ARIA labels, keyboard navigation, and proper semantic HTML"

        return notes

    def _generate_examples(
        self,
        component_name: str,
        component_info: Optional[Dict[str, Any]],
        patterns: List[Dict[str, Any]]
    ) -> List[str]:
        """Generate reference examples."""
        examples = []

        components_lib = self.tech_stack.get("components", "shadcn/ui")
        docs_url = self.DESIGN_SYSTEMS.get(components_lib, "https://ui.shadcn.com")

        # Check if component matches a pattern
        if component_info:
            comp_type = component_info.get("type", "")
            comp_name_lower = component_name.lower()

            if "card" in comp_name_lower:
                examples.append(f"{docs_url}/docs/components/card - Card component reference")

            if "button" in comp_name_lower:
                examples.append(f"{docs_url}/docs/components/button - Button component reference")

            if "input" in comp_name_lower or "form" in comp_name_lower:
                examples.append(f"{docs_url}/docs/components/input - Input component reference")

            if "table" in comp_name_lower:
                examples.append(f"{docs_url}/docs/components/table - Table component reference")

        # Check patterns
        for pattern in patterns:
            pattern_name = pattern.get("name", "")
            if component_name in pattern.get("components", []):
                examples.append(f"This component follows the '{pattern_name}' pattern")
                template_props = pattern.get("template_props", {})
                if template_props:
                    examples.append(f"Template props: {', '.join(template_props.keys())}")

        return examples

    def _generate_constraints(
        self,
        component_name: str,
        component_info: Optional[Dict[str, Any]]
    ) -> List[str]:
        """Generate technical constraints."""
        constraints = []

        # Tech stack constraints
        framework = self.tech_stack.get("framework", "React")
        if framework == "React":
            constraints.append("Use functional components with hooks")
            constraints.append("No class components")

        styling = self.tech_stack.get("styling", "")
        if "Tailwind" in styling:
            constraints.append("Use Tailwind utility classes, avoid custom CSS")
        elif "CSS Modules" in styling:
            constraints.append("Use CSS Modules for component-specific styles")

        # Performance constraints
        constraints.append("Optimize for performance (lazy loading, memoization where appropriate)")

        # Type safety
        constraints.append("Include proper TypeScript types")

        return constraints

    def _get_platform_notes(self, platform: str, component_info: Optional[Dict]) -> str:
        """Get platform-specific notes."""
        capabilities = self.PLATFORM_CAPABILITIES.get(platform, {})

        if not capabilities:
            return ""

        notes = f"**{platform}**: {capabilities.get('description', '')}\n\n"

        strengths = capabilities.get('strengths', [])
        if strengths:
            notes += f"Leverage: {', '.join(strengths)}\n"

        limits = capabilities.get('limits', [])
        if limits:
            notes += f"\nNote: {', '.join(limits)}"

        return notes.strip()

    def _serialize_prompt(self, prompt: PromptStep) -> Dict[str, Any]:
        """Serialize prompt step to dict."""
        return {
            "step": prompt.step,
            "name": prompt.name,
            "prompt": prompt.prompt,
            "depends_on": prompt.depends_on,
            "expected_output": prompt.expected_output,
            "design_notes": prompt.design_notes,
            "examples": prompt.examples,
            "constraints": prompt.constraints,
            "platform_notes": prompt.platform_notes
        }


def main():
    """CLI entry point for prompt generation."""
    import sys

    if len(sys.argv) < 3:
        print("Usage: python prompt_generator.py <architecture.json> <prd_analysis.json> [--platform <name>]")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        architecture = json.load(f)

    with open(sys.argv[2], 'r', encoding='utf-8') as f:
        prd_analysis = json.load(f)

    platform = "v0.dev"
    if "--platform" in sys.argv:
        idx = sys.argv.index("--platform")
        if idx + 1 < len(sys.argv):
            platform = sys.argv[idx + 1]

    tech_stack = {
        "framework": "React",
        "styling": "Tailwind CSS",
        "components": "shadcn/ui",
        "state": "Zustand",
        "icons": "Lucide React"
    }

    generator = PromptGenerator(architecture, prd_analysis, tech_stack)
    result = generator.generate_all(target_platform=platform)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
