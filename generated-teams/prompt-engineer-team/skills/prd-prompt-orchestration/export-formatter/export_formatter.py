#!/usr/bin/env python3
"""
Export Formatter - Multi-format export for prompt sequences.

Converts validated prompt sequences into multiple export formats
(JSON, Markdown, v0, Lovable, individual files) ready for any platform.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Optional
import json
import os
from datetime import datetime
from pathlib import Path


class ExportFormatter:
    """
    Formats and exports prompt sequences in multiple formats.

    Generates JSON, Markdown, platform-optimized formats, individual
    prompt files, architecture reference, and QA report.
    """

    def __init__(self, data: Dict[str, Any], config: Optional[Dict] = None):
        """
        Initialize the export formatter.

        Args:
            data: Complete processing data from all skills
            config: Optional configuration for export options
        """
        self.data = data
        self.config = config or {}
        self.output_files = []

    def generate_all(self, output_dir: str = "output/") -> Dict[str, Any]:
        """
        Generate all configured export formats.

        Args:
            output_dir: Directory to write output files

        Returns:
            Manifest with file inventory
        """
        # Ensure output directory exists
        Path(output_dir).mkdir(parents=True, exist_ok=True)

        # Determine which formats to generate
        formats = self.config.get("formats", ["json", "markdown", "v0", "lovable", "raw"])

        generated_files = []

        # Generate JSON format
        if "json" in formats:
            json_path = os.path.join(output_dir, "prompt-sequence.json")
            json_content = self._format_json()
            self._write_file(json_path, json_content)
            generated_files.append(self._file_entry("prompt-sequence.json", json_content))

        # Generate Markdown format
        if "markdown" in formats:
            md_path = os.path.join(output_dir, "prompt-sequence.md")
            md_content = self._format_markdown()
            self._write_file(md_path, md_content)
            generated_files.append(self._file_entry("prompt-sequence.md", md_content))

        # Generate v0 optimized format
        if "v0" in formats:
            v0_path = os.path.join(output_dir, "v0-optimized.json")
            v0_content = self._format_v0()
            self._write_file(v0_path, v0_content)
            generated_files.append(self._file_entry("v0-optimized.json", v0_content))

        # Generate Lovable format
        if "lovable" in formats:
            lovable_path = os.path.join(output_dir, "lovable-formatted.json")
            lovable_content = self._format_lovable()
            self._write_file(lovable_path, lovable_content)
            generated_files.append(self._file_entry("lovable-formatted.json", lovable_content))

        # Generate architecture reference
        if self.config.get("include_architecture", True):
            arch_path = os.path.join(output_dir, "component-architecture.json")
            arch_content = self._format_architecture()
            self._write_file(arch_path, arch_content)
            generated_files.append(self._file_entry("component-architecture.json", arch_content))

        # Generate QA report
        if self.config.get("include_qa_report", True):
            qa_path = os.path.join(output_dir, "qa-validation-report.md")
            qa_content = self._format_qa_report()
            self._write_file(qa_path, qa_content)
            generated_files.append(self._file_entry("qa-validation-report.md", qa_content))

        # Generate individual prompt files
        if "raw" in formats:
            raw_dir = os.path.join(output_dir, "raw-prompts")
            Path(raw_dir).mkdir(parents=True, exist_ok=True)
            raw_files = self._format_raw_prompts(raw_dir)
            generated_files.extend(raw_files)

        # Generate manifest
        manifest = self._generate_manifest(generated_files)
        manifest_path = os.path.join(output_dir, "output-manifest.json")
        self._write_file(manifest_path, json.dumps(manifest, indent=2))
        generated_files.append(self._file_entry("output-manifest.json", json.dumps(manifest, indent=2)))

        return manifest

    def _format_json(self) -> str:
        """Format complete prompt sequence as JSON."""
        return json.dumps({
            "metadata": self.data.get("metadata", {}),
            "prd_analysis": self.data.get("prd", {}),
            "architecture": self.data.get("architecture", {}),
            "prompt_sequence": self.data.get("prompts", {}),
            "validation": self.data.get("validation", {})
        }, indent=2)

    def _format_markdown(self) -> str:
        """Format prompt sequence as human-readable Markdown."""
        prompts = self.data.get("prompts", {}).get("prompts", [])
        system_prompt = self.data.get("prompts", {}).get("system_prompt", {})
        validation = self.data.get("validation", {})
        prd = self.data.get("prd", {})

        lines = []
        lines.append("# Prompt Sequence Export")
        lines.append("")
        lines.append("## Overview")
        lines.append("")
        prd_title = prd.get("metadata", {}).get("prd_title", "Project")
        lines.append(f"**Project**: {prd_title}")
        lines.append("")

        # Table of contents
        lines.append("## Table of Contents")
        lines.append("")
        lines.append("1. [Prerequisites](#prerequisites)")
        lines.append("2. [System Prompt](#system-prompt)")
        lines.append("3. [Prompt Sequence](#prompt-sequence)")
        lines.append("4. [QA Report](#qa-report)")
        lines.append("5. [Usage Instructions](#usage-instructions)")
        lines.append("")

        # Prerequisites
        lines.append("## Prerequisites")
        lines.append("")
        lines.append("**Tech Stack**:")
        lines.append("- Framework: React")
        lines.append("- Styling: Tailwind CSS")
        lines.append("- Components: shadcn/ui")
        lines.append("- State: Zustand")
        lines.append("")

        # System prompt
        lines.append("## System Prompt")
        lines.append("")
        lines.append("Run this first to establish project context:")
        lines.append("")
        lines.append("```")
        lines.append(system_prompt.get("prompt", "No system prompt available"))
        lines.append("```")
        lines.append("")

        # Prompt sequence
        lines.append("## Prompt Sequence")
        lines.append("")
        for prompt_data in prompts:
            step = prompt_data.get("step", 0)
            name = prompt_data.get("name", "Unnamed")
            prompt = prompt_data.get("prompt", "")
            expected = prompt_data.get("expected_output", [])

            lines.append(f"### Step {step}: {name}")
            lines.append("")
            lines.append("**Prompt**:")
            lines.append("")
            lines.append("```")
            lines.append(prompt)
            lines.append("```")
            lines.append("")

            if expected:
                lines.append("**Expected Output**:")
                lines.append("")
                for output in expected:
                    lines.append(f"- {output}")
                lines.append("")

        # QA Report
        lines.append("## QA Report")
        lines.append("")
        scores = validation.get("scores", {})
        overall = scores.get("overall", {})
        lines.append(f"**Overall Score**: {overall.get('score', 0)}/{overall.get('max', 100)}")
        lines.append(f"**Status**: {validation.get('approval_status', 'UNKNOWN')}")
        lines.append("")

        issues = validation.get("issues", [])
        if issues:
            lines.append("**Issues**:")
            lines.append("")
            for issue in issues[:5]:  # Limit to first 5
                lines.append(f"- [{issue.get('severity', 'unknown').upper()}] {issue.get('description', 'No description')}")
            lines.append("")

        # Usage instructions
        lines.append("## Usage Instructions")
        lines.append("")
        lines.append("### For v0.dev")
        lines.append("")
        lines.append("1. Start with the System Prompt above")
        lines.append("2. Run prompts in numerical order (Step 1, 2, 3...)")
        lines.append("3. Copy and paste each prompt into v0.dev")
        lines.append("4. Wait for code generation and preview")
        lines.append("5. Verify expected outputs before proceeding")
        lines.append("")

        lines.append("### For Lovable")
        lines.append("")
        lines.append("1. Use the v0-optimized.json format")
        lines.append("2. Import into Lovable for full-stack generation")
        lines.append("3. Review and adjust backend prompts as needed")
        lines.append("")

        return "\n".join(lines)

    def _format_v0(self) -> str:
        """Format prompts optimized for v0.dev."""
        prompts = self.data.get("prompts", {})
        system_prompt = prompts.get("system_prompt", {})

        # v0 optimization: emphasize UI components, visual feedback
        v0_prompts = []
        for prompt_data in prompts.get("prompts", []):
            optimized = dict(prompt_data)
            # Add v0-specific hints
            current_prompt = optimized.get("prompt", "")
            optimized["prompt"] = current_prompt + "\n\nFocus on visual output and real-time preview."
            v0_prompts.append(optimized)

        return json.dumps({
            "platform": "v0.dev",
            "system_prompt": system_prompt,
            "prompts": v0_prompts,
            "optimizations": [
                "Emphasize UI components",
                "Prioritize visual feedback",
                "Single-file friendly",
                "Browser-based development"
            ]
        }, indent=2)

    def _format_lovable(self) -> str:
        """Format prompts optimized for Lovable."""
        prompts = self.data.get("prompts", {})

        # Lovable optimization: include backend hints
        lovable_prompts = []
        for prompt_data in prompts.get("prompts", []):
            optimized = dict(prompt_data)
            current_prompt = optimized.get("prompt", "")
            # Add Lovable-specific hints for full-stack
            optimized["prompt"] = current_prompt + "\n\nInclude backend API routes and database schema if applicable."
            lovable_prompts.append(optimized)

        return json.dumps({
            "platform": "lovable",
            "system_prompt": prompts.get("system_prompt", {}),
            "prompts": lovable_prompts,
            "optimizations": [
                "Full-stack support",
                "Backend API generation",
                "Database schema included",
                "Deployment ready"
            ]
        }, indent=2)

    def _format_architecture(self) -> str:
        """Format component architecture as JSON."""
        return json.dumps(self.data.get("architecture", {}), indent=2)

    def _format_qa_report(self) -> str:
        """Format QA validation report as Markdown."""
        validation = self.data.get("validation", {})
        scores = validation.get("scores", {})
        issues = validation.get("issues", [])
        recommendations = validation.get("recommendations", [])

        lines = []
        lines.append("# QA Validation Report")
        lines.append("")
        lines.append(f"**Generated**: {validation.get('metadata', {}).get('validated_at', 'Unknown')}")
        lines.append("")

        # Overall score
        overall = scores.get("overall", {})
        lines.append("## Overall Score")
        lines.append("")
        score = overall.get("score", 0)
        max_score = overall.get("max", 100)
        percentage = overall.get("percentage", 0)
        lines.append(f"**Score**: {score}/{max_score} ({percentage}%)")
        status = validation.get("approval_status", "UNKNOWN")
        lines.append(f"**Status**: {status}")
        lines.append("")

        # Metric breakdown
        lines.append("## Metric Breakdown")
        lines.append("")
        for metric_name, metric_data in scores.items():
            if metric_name == "overall":
                continue
            lines.append(f"### {metric_name.capitalize()}")
            lines.append("")
            lines.append(f"**Score**: {metric_data.get('score', 0)}/{metric_data.get('max', 25)}")
            lines.append(f"**Details**: {metric_data.get('details', 'No details')}")
            lines.append("")

        # Issues
        if issues:
            lines.append("## Issues Found")
            lines.append("")
            for issue in issues:
                lines.append(f"### [{issue.get('severity', 'unknown').upper()}] {issue.get('category', 'Unknown')}")
                lines.append("")
                lines.append(f"**Description**: {issue.get('description', 'No description')}")
                lines.append(f"**Recommendation**: {issue.get('recommendation', 'No recommendation')}")
                if issue.get("prompt_step"):
                    lines.append(f"**Step**: {issue.get('prompt_step')}")
                lines.append("")

        # Recommendations
        if recommendations:
            lines.append("## Recommendations")
            lines.append("")
            for rec in recommendations:
                lines.append(f"- {rec}")
            lines.append("")

        return "\n".join(lines)

    def _format_raw_prompts(self, output_dir: str) -> List[Dict[str, Any]]:
        """Export individual prompt files."""
        prompts = self.data.get("prompts", {}).get("prompts", [])
        system_prompt = self.data.get("prompts", {}).get("system_prompt", {})

        files = []

        # System prompt
        system_path = os.path.join(output_dir, "00-system-prompt.md")
        system_content = f"# System Prompt\n\n{system_prompt.get('prompt', '')}"
        self._write_file(system_path, system_content)
        files.append(self._file_entry("raw-prompts/00-system-prompt.md", system_content))

        # Individual prompts
        for prompt_data in prompts:
            step = prompt_data.get("step", 0)
            name = prompt_data.get("name", "unnamed").replace(" ", "-").lower()
            prompt = prompt_data.get("prompt", "")

            filename = f"{step:02d}-{name}.md"
            file_path = os.path.join(output_dir, filename)

            content = f"# Step {step}: {prompt_data.get('name', 'Unnamed')}\n\n{prompt}"
            self._write_file(file_path, content)
            files.append(self._file_entry(f"raw-prompts/{filename}", content))

        return files

    def _generate_manifest(self, files: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate output manifest."""
        validation = self.data.get("validation", {})
        scores = validation.get("scores", {})

        return {
            "generated_at": datetime.now().isoformat(),
            "total_files": len(files),
            "formats": list(set(f.get("name", "").split(".")[-1] for f in files)),
            "files": [
                {
                    "name": f["name"],
                    "type": self._get_mime_type(f["name"]),
                    "description": self._get_file_description(f["name"]),
                    "size_bytes": len(f["content"].encode("utf-8"))
                }
                for f in files
            ],
            "validation_summary": {
                "overall_score": scores.get("overall", {}).get("score", 0),
                "status": validation.get("approval_status", "UNKNOWN"),
                "total_issues": len(validation.get("issues", []))
            }
        }

    def _file_entry(self, name: str, content: str) -> Dict[str, str]:
        """Create file entry for manifest."""
        return {"name": name, "content": content}

    def _get_mime_type(self, filename: str) -> str:
        """Get MIME type for filename."""
        if filename.endswith(".json"):
            return "application/json"
        elif filename.endswith(".md"):
            return "text/markdown"
        return "text/plain"

    def _get_file_description(self, filename: str) -> str:
        """Get description for file."""
        descriptions = {
            "prompt-sequence.json": "Complete prompt sequence specification (machine-readable)",
            "prompt-sequence.md": "Human-readable usage guide with inline instructions",
            "v0-optimized.json": "v0.dev browser-based AI coding platform format",
            "lovable-formatted.json": "Lovable full-stack application builder format",
            "component-architecture.json": "Component architecture reference documentation",
            "qa-validation-report.md": "QA validation findings and recommendations",
            "output-manifest.json": "Complete file inventory and metadata",
        }
        return descriptions.get(filename, "Exported file")

    def _write_file(self, path: str, content: str) -> bool:
        """Write content to file."""
        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except IOError as e:
            print(f"Error writing file {path}: {e}")
            return False


def main():
    """CLI entry point for export formatting."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python export_formatter.py <complete_data.json> [--output-dir <path>]")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        data = json.load(f)

    output_dir = "output/"
    if "--output-dir" in sys.argv:
        idx = sys.argv.index("--output-dir")
        if idx + 1 < len(sys.argv):
            output_dir = sys.argv[idx + 1]

    formatter = ExportFormatter(data)
    manifest = formatter.generate_all(output_dir)

    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
