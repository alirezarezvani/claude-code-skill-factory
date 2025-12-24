#!/usr/bin/env python3
"""
Processing Logger - Shared context management for multi-agent orchestration.

Maintains context.md blackboard for inter-agent communication,
state tracking, and audit trail in PRD → Prompt Sequence workflow.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Optional
import os
from datetime import datetime
from dataclasses import dataclass, field


@dataclass
class AgentStatus:
    """Represents an agent's processing status."""
    name: str
    role: str
    status: str  # PENDING, IN_PROGRESS, COMPLETE, ISSUES
    last_updated: str
    output_summary: str = ""


class ProcessingLogger:
    """
    Maintains shared context.md for multi-agent orchestration.

    Provides append-only logging, status tracking, and iteration
    history for the PRD processing workflow.
    """

    # Agent role mappings
    AGENT_ROLES = {
        "prd-parser": "SARA",
        "component-analyzer": "THOMAS",
        "prompt-generator": "DONNA",
        "validation-qa": "RACHEL"
    }

    # Status levels
    STATUS_PENDING = "PENDING"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_COMPLETE = "COMPLETE"
    STATUS_ISSUES = "ISSUES"

    def __init__(self, context_path: str = "context.md"):
        """
        Initialize the processing logger.

        Args:
            context_path: Path to context.md file
        """
        self.context_path = context_path
        self.agent_statuses: Dict[str, AgentStatus] = {}
        self.project_name: str = ""
        self.started_at: Optional[str] = None
        self.iterations: List[Dict[str, str]] = []

        # Initialize agent statuses
        for agent_name, role in self.AGENT_ROLES.items():
            self.agent_statuses[agent_name] = AgentStatus(
                name=agent_name,
                role=role,
                status=self.STATUS_PENDING,
                last_updated="-"
            )

    def initialize_context(self, project_name: str, prd_path: str = "") -> str:
        """
        Initialize a new context.md file.

        Args:
            project_name: Name of the project being processed
            prd_path: Optional path to source PRD file

        Returns:
            Initial context.md content
        """
        self.project_name = project_name
        self.started_at = datetime.now().isoformat()

        context = self._build_initial_context(prd_path)
        self._write_context(context)

        return context

    def log_agent_output(
        self,
        agent_name: str,
        output: Dict[str, Any],
        status: str = STATUS_COMPLETE
    ) -> None:
        """
        Append agent output to context.md.

        Args:
            agent_name: Name of the agent (prd-parser, component-analyzer, etc.)
            output: Agent's output data
            status: Processing status (default: COMPLETE)
        """
        # Update agent status
        self.update_agent_status(agent_name, status, output)

        # Read current context
        current_context = self._read_context()

        # Build agent section
        agent_role = self.AGENT_ROLES.get(agent_name, "UNKNOWN")
        agent_section = self._build_agent_section(agent_name, agent_role, output)

        # Append to context
        if current_context:
            updated_context = current_context + "\n\n" + agent_section
        else:
            updated_context = agent_section

        self._write_context(updated_context)

    def update_agent_status(
        self,
        agent_name: str,
        status: str,
        output: Optional[Dict[str, Any]] = None
    ) -> None:
        """Update status for a specific agent."""
        if agent_name not in self.agent_statuses:
            return

        agent = self.agent_statuses[agent_name]
        agent.status = status
        agent.last_updated = datetime.now().isoformat()

        if output:
            agent.output_summary = self._generate_summary(agent_name, output)

        # Update status table in context
        self._update_status_table()

    def log_iteration(
        self,
        agent: str,
        action: str,
        result: str,
        notes: str = ""
    ) -> None:
        """
        Log an iteration/fix attempt.

        Args:
            agent: Agent that performed the action
            action: What was done
            result: Outcome of the action
            notes: Additional notes
        """
        iteration = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent,
            "action": action,
            "result": result,
            "notes": notes
        }

        self.iterations.append(iteration)

        # Append to context
        self._append_iteration_section(iteration)

    def finalize(self, final_status: str, export_location: str = "") -> None:
        """
        Finalize processing context.

        Args:
            final_status: Final approval status (APPROVED, CONDITIONAL, BLOCKED)
            export_location: Where outputs were exported
        """
        # Update all remaining agents to COMPLETE
        for agent_name, agent in self.agent_statuses.items():
            if agent.status == self.STATUS_IN_PROGRESS:
                self.update_agent_status(agent_name, self.STATUS_COMPLETE)

        # Add final status section
        final_section = self._build_final_section(final_status, export_location)

        # Append to context
        current_context = self._read_context()
        updated_context = current_context + "\n\n" + final_section
        self._write_context(updated_context)

    def get_context(self) -> str:
        """Read and return current context.md."""
        return self._read_context()

    def get_agent_status(self, agent_name: str) -> Optional[AgentStatus]:
        """Get status for a specific agent."""
        return self.agent_statuses.get(agent_name)

    def get_current_stage(self) -> str:
        """Determine current processing stage."""
        stages = {
            self.STATUS_PENDING: "Waiting to start",
            self.STATUS_IN_PROGRESS: "Processing",
            self.STATUS_COMPLETE: "Complete",
            self.STATUS_ISSUES: "Needs attention"
        }

        # Find the first agent that's not COMPLETE
        for agent_name, agent in self.agent_statuses.items():
            if agent.status != self.STATUS_COMPLETE:
                return f"{agent.role} - {stages.get(agent.status, agent.status)}"

        return "All agents complete"

    def _build_initial_context(self, prd_path: str) -> str:
        """Build initial context.md template."""
        lines = []
        lines.append(f"# PRD Processing Context")
        lines.append("")
        lines.append(f"**Project**: {self.project_name}")
        if prd_path:
            lines.append(f"**Source PRD**: {prd_path}")
        lines.append(f"**Started**: {self.started_at}")
        lines.append(f"**Status**: {self.get_current_stage()}")
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## Agent Status")
        lines.append("")
        lines.append(self._build_status_table())
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("*Agent outputs will be appended below as processing progresses...*")

        return "\n".join(lines)

    def _build_status_table(self) -> str:
        """Build agent status table."""
        lines = []
        lines.append("| Agent | Role | Status | Last Updated |")
        lines.append("|-------|------|--------|--------------|")

        for agent_name, agent in self.agent_statuses.items():
            status_display = f"[{agent.status}]"
            lines.append(f"| {agent_name} | {agent.role} | {status_display} | {agent.last_updated} |")

        return "\n".join(lines)

    def _update_status_table(self) -> None:
        """Update status table in context.md."""
        current_context = self._read_context()
        if not current_context:
            return

        # Find and replace status table
        new_table = self._build_status_table()

        # Simple replacement (find table start/end)
        table_start = "## Agent Status\n\n"
        table_end = "\n\n---"

        start_idx = current_context.find(table_start)
        if start_idx == -1:
            return

        end_idx = current_context.find(table_end, start_idx)
        if end_idx == -1:
            return

        # Rebuild context with new table
        before = current_context[:start_idx + len(table_start)]
        after = current_context[end_idx:]

        updated_context = before + new_table + after
        self._write_context(updated_context)

    def _build_agent_section(
        self,
        agent_name: str,
        agent_role: str,
        output: Dict[str, Any]
    ) -> str:
        """Build markdown section for agent output."""
        lines = []
        lines.append(f"## {agent_role} Output ({agent_name})")
        lines.append("")

        # Add timestamp
        lines.append(f"**Completed At**: {datetime.now().isoformat()}")
        lines.append("")

        # Agent-specific formatting
        if agent_name == "prd-parser":
            lines.extend(self._format_prd_output(output))
        elif agent_name == "component-analyzer":
            lines.extend(self._format_architecture_output(output))
        elif agent_name == "prompt-generator":
            lines.extend(self._format_prompts_output(output))
        elif agent_name == "validation-qa":
            lines.extend(self._format_validation_output(output))
        else:
            lines.append("```json")
            lines.append(str(output)[:500])  # Truncate if too long
            lines.append("```")

        return "\n".join(lines)

    def _format_prd_output(self, output: Dict) -> List[str]:
        """Format prd-parser output."""
        lines = []

        business_intent = output.get("business_intent", {})
        features = output.get("features", {})
        risks = output.get("risks", [])

        # Business Intent
        lines.append("### Business Intent")
        lines.append("")
        lines.append(f"- **Problem**: {business_intent.get('problem_statement', 'N/A')}")
        lines.append(f"- **Solution**: {business_intent.get('value_proposition', 'N/A')}")
        lines.append("")

        # Features
        lines.append("### Features (MoSCoW)")
        lines.append("")
        for priority in ["must_have", "should_have", "could_have"]:
            feature_list = features.get(priority, [])
            if feature_list:
                lines.append(f"- **{priority.replace('_', ' ').upper()}** ({len(feature_list)}): {', '.join([f.get('description', '')[:30] + '...' for f in feature_list[:3]])}")
        lines.append("")

        # Risks
        if risks:
            lines.append("### Risks Identified")
            lines.append("")
            for risk in risks[:5]:
                severity = risk.get("severity", "unknown")
                desc = risk.get("description", "No description")
                lines.append(f"- [{severity.upper()}] {desc[:80]}...")
            lines.append("")

        return lines

    def _format_architecture_output(self, output: Dict) -> List[str]:
        """Format component-analyzer output."""
        lines = []

        metadata = output.get("metadata", {})
        build_sequence = output.get("build_sequence", [])

        # Metadata
        lines.append("### Component Tree")
        lines.append("")
        lines.append(f"- **Total Components**: {metadata.get('total_components', 0)}")
        lines.append(f"- **Max Depth**: {metadata.get('max_depth', 0)}")
        lines.append("")

        # Build Sequence
        if build_sequence:
            lines.append("### Build Sequence")
            lines.append("")
            for step in build_sequence[:5]:
                step_num = step.get("step", 0)
                component = step.get("component", "Unknown")
                depends = step.get("depends_on", [])
                lines.append(f"{step_num}. {component}" + (f" (depends on: {', '.join(depends)})" if depends else ""))
            lines.append("")

        return lines

    def _format_prompts_output(self, output: Dict) -> List[str]:
        """Format prompt-generator output."""
        lines = []

        metadata = output.get("metadata", {})
        prompts = output.get("prompts", [])

        # Metadata
        lines.append("### Prompt Sequence")
        lines.append("")
        lines.append(f"- **Total Prompts**: {metadata.get('total_prompts', 0)}")
        lines.append(f"- **Platform**: {metadata.get('target_platform', 'unknown')}")
        lines.append("")

        # Prompt list
        if prompts:
            lines.append("### Prompts Generated")
            lines.append("")
            for prompt in prompts:
                step = prompt.get("step", 0)
                name = prompt.get("name", "Unnamed")
                lines.append(f"- Step {step}: {name}")
            lines.append("")

        return lines

    def _format_validation_output(self, output: Dict) -> List[str]:
        """Format validation-qa output."""
        lines = []

        scores = output.get("scores", {})
        overall = scores.get("overall", {})
        issues = output.get("issues", [])

        # Overall Score
        lines.append("### Quality Scores")
        lines.append("")
        lines.append(f"- **Overall**: {overall.get('score', 0)}/{overall.get('max', 100)} ({overall.get('percentage', 0)}%)")
        lines.append(f"- **Status**: {output.get('approval_status', 'UNKNOWN')}")
        lines.append("")

        # Issues
        if issues:
            lines.append("### Issues Found")
            lines.append("")
            for issue in issues[:5]:
                severity = issue.get("severity", "unknown")
                category = issue.get("category", "unknown")
                desc = issue.get("description", "No description")
                lines.append(f"- [{severity.upper()}] {category}: {desc[:80]}...")
            lines.append("")

        return lines

    def _append_iteration_section(self, iteration: Dict[str, str]) -> None:
        """Append iteration to history section in context."""
        current_context = self._read_context()
        if not current_context:
            return

        # Check if iteration history section exists
        if "## Iteration History" not in current_context:
            # Create the section
            section = "\n\n---\n\n## Iteration History\n\n" + self._format_iteration(iteration)
            updated_context = current_context + section
        else:
            # Append to existing section
            formatted = self._format_iteration(iteration)
            updated_context = current_context + "\n\n" + formatted

        self._write_context(updated_context)

    def _format_iteration(self, iteration: Dict[str, str]) -> str:
        """Format a single iteration entry."""
        return f"**{iteration['timestamp']}** - [{iteration['agent']}] {iteration['action']}: {iteration['result']} {iteration['notes']}".strip()

    def _build_final_section(self, final_status: str, export_location: str) -> str:
        """Build final status section."""
        lines = []
        lines.append("---")
        lines.append("")
        lines.append("## Final Status")
        lines.append("")
        lines.append(f"**Approval**: {final_status}")
        if export_location:
            lines.append(f"**Export Location**: {export_location}")
        lines.append(f"**Completed At**: {datetime.now().isoformat()}")
        lines.append("")

        # Iteration summary
        if self.iterations:
            lines.append(f"**Total Iterations**: {len(self.iterations)}")
            lines.append("")

        return "\n".join(lines)

    def _generate_summary(self, agent_name: str, output: Dict) -> str:
        """Generate summary for agent output."""
        if agent_name == "prd-parser":
            features = output.get("features", {})
            must_count = len(features.get("must_have", []))
            return f"Extracted {must_count} MUST features"
        elif agent_name == "component-analyzer":
            metadata = output.get("metadata", {})
            return f"{metadata.get('total_components', 0)} components"
        elif agent_name == "prompt-generator":
            metadata = output.get("metadata", {})
            return f"{metadata.get('total_prompts', 0)} prompts"
        elif agent_name == "validation-qa":
            scores = output.get("scores", {})
            overall = scores.get("overall", {})
            return f"Score: {overall.get('score', 0)}/{overall.get('max', 100)}"
        return "Output generated"

    def _read_context(self) -> str:
        """Read current context.md."""
        if not os.path.exists(self.context_path):
            return ""
        try:
            with open(self.context_path, 'r', encoding='utf-8') as f:
                return f.read()
        except IOError:
            return ""

    def _write_context(self, content: str) -> bool:
        """Write content to context.md."""
        try:
            with open(self.context_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except IOError as e:
            print(f"Error writing context: {e}")
            return False


def main():
    """CLI entry point for processing logger."""
    import sys
    import json

    if len(sys.argv) < 2:
        print("Usage: python processing_logger.py <command> [args]")
        print("Commands:")
        print("  init <project_name> [prd_path]")
        print("  log <agent_name> <output.json>")
        print("  status <agent_name> <status>")
        print("  finalize <status> [export_location]")
        sys.exit(1)

    command = sys.argv[1]
    logger = ProcessingLogger()

    if command == "init":
        project_name = sys.argv[2] if len(sys.argv) > 2 else "Untitled Project"
        prd_path = sys.argv[3] if len(sys.argv) > 3 else ""
        result = logger.initialize_context(project_name, prd_path)
        print("Context initialized.")

    elif command == "log":
        agent_name = sys.argv[2]
        with open(sys.argv[3], 'r') as f:
            output = json.load(f)
        logger.log_agent_output(agent_name, output)
        print(f"Logged output for {agent_name}")

    elif command == "status":
        agent_name = sys.argv[2]
        status = sys.argv[3].upper()
        logger.update_agent_status(agent_name, status)
        print(f"Updated {agent_name} status to {status}")

    elif command == "finalize":
        final_status = sys.argv[2].upper()
        export_location = sys.argv[3] if len(sys.argv) > 3 else ""
        logger.finalize(final_status, export_location)
        print("Processing context finalized.")


if __name__ == "__main__":
    main()
