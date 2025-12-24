#!/usr/bin/env python3
"""
Export Notification Hook

Notifies user when export generation completes with file listing,
usage instructions, and quality metrics.

Exit codes:
- 0: Success or not applicable
- 1: Error (non-blocking, logs to stderr)
"""

import json
import os
import re
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any, List


FILE_DESCRIPTIONS: Dict[str, str] = {
    "context.md": "Complete workflow context with all sections",
    "prompt-sequence.json": "Machine-readable prompt sequence for scripting",
    "prompt-sequence.md": "Human-readable prompt documentation",
    "v0-optimized.json": "Prompts formatted for v0.dev import",
    "lovable-formatted.json": "Prompts formatted for Lovable platform",
    "qa-report.md": "Quality assurance report with findings",
    "architecture.json": "Architecture documentation and dependencies",
    "manifest.json": "Export manifest with checksums",
}


def parse_status_from_markdown(content: str) -> Optional[str]:
    """Extract Status value from markdown content."""
    patterns = [
        r'(?:^|\n)Status:\s*([^\n]+)',
        r'(?:^|\n)\*\*Status\*\*:\s*([^\n]+)',
    ]

    for pattern in patterns:
        match = re.search(pattern, content, re.MULTILINE | re.IGNORECASE)
        if match:
            status = match.group(1).strip()
            status = re.sub(r'\*\*', '', status)
            return status.strip('`\'"').upper()

    return None


def find_manifest_file(output_dir: str) -> Optional[str]:
    """Find the manifest.json file in output directory."""
    manifest_path = Path(output_dir) / "manifest.json"
    if manifest_path.exists():
        return str(manifest_path)
    return None


def load_manifest(manifest_path: str) -> Optional[Dict[str, Any]]:
    """Load and parse manifest.json."""
    try:
        with open(manifest_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


def get_quality_metrics(manifest: Dict[str, Any]) -> Dict[str, Any]:
    """Extract quality metrics from manifest or generate defaults."""
    # Try to read from qa-report.md if available
    metrics = {
        "overall_score": None,
        "issues": None,
        "coverage": None,
    }

    output_dir = Path(manifest.get("context_file", "")).parent.parent
    qa_report = output_dir / "qa-report.md"

    if qa_report.exists():
        try:
            with open(qa_report, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract score
            score_match = re.search(r'(?:Score|Overall)[^\d]*(\d+)', content, re.IGNORECASE)
            if score_match:
                metrics["overall_score"] = int(score_match.group(1))

            # Extract issues
            issues_match = re.search(r'(?:Issues|Problems)[^\d]*(\d+)', content, re.IGNORECASE)
            if issues_match:
                metrics["issues"] = int(issues_match.group(1))

            # Extract coverage
            coverage_match = re.search(r'(?:Coverage)[^\d]*(\d+)', content, re.IGNORECASE)
            if coverage_match:
                metrics["coverage"] = int(coverage_match.group(1))
        except Exception:
            pass

    return metrics


def list_generated_files(manifest: Dict[str, Any], output_dir: str, cwd: str) -> List[Dict[str, str]]:
    """Generate list of generated files with descriptions."""
    files = []

    artifacts = manifest.get("artifacts", {})

    # Sort files for consistent output
    for name in sorted(artifacts.keys()):
        path = artifacts[name]
        rel_path = os.path.relpath(path, cwd)

        description = FILE_DESCRIPTIONS.get(name, "Generated artifact")

        if name == "raw-prompts/" and os.path.isdir(path):
            # Count prompt files
            try:
                prompt_count = len([f for f in os.listdir(path) if f.endswith('.md')])
                description = f"Individual prompt files ({prompt_count} files)"
            except Exception:
                description = "Individual prompt files directory"

        files.append({
            "name": name,
            "path": rel_path,
            "description": description
        })

    return files


def generate_notification(manifest: Dict[str, Any], cwd: str) -> str:
    """Generate the full notification message."""
    output_dir = os.path.dirname(manifest.get("context_file", ""))
    output_rel = os.path.relpath(os.path.dirname(os.path.dirname(output_dir)), cwd)

    lines = [
        "",
        "━" * 60,
        "📦 EXPORT GENERATION COMPLETE",
        "━" * 60,
        "",
        f"📁 Location: {output_rel}/",
        "",
        "📄 Generated Files:",
        "",
    ]

    files = list_generated_files(manifest, output_dir, cwd)

    for i, file_info in enumerate(files, 1):
        lines.append(f"  {i}. {file_info['name']}")
        lines.append(f"     {file_info['description']}")

    # Usage instructions
    lines.extend([
        "",
        "━" * 60,
        "📋 USAGE INSTRUCTIONS",
        "━" * 60,
        "",
        "  For v0.dev:",
        "    → Import: output/v0-optimized.json",
        "",
        "  For Lovable:",
        "    → Import: output/lovable-formatted.json",
        "",
        "  For manual use:",
        "    → Review: output/raw-prompts/",
        "",
        "  For scripting:",
        "    → Parse: output/prompt-sequence.json",
    ])

    # Quality metrics
    if os.getenv("SHOW_QUALITY_METRICS", "true").lower() == "true":
        metrics = get_quality_metrics(manifest)

        if any(v is not None for v in metrics.values()):
            lines.extend([
                "",
                "━" * 60,
                "📊 QUALITY METRICS",
                "━" * 60,
                "",
            ])

            if metrics["overall_score"] is not None:
                lines.append(f"  Overall Score: {metrics['overall_score']}/100")

            if metrics["issues"] is not None:
                severity = "minor" if metrics["issues"] < 5 else "major" if metrics["issues"] < 10 else "critical"
                lines.append(f"  Issues Found: {metrics['issues']} ({severity})")

            if metrics["coverage"] is not None:
                lines.append(f"  Coverage: {metrics['coverage']}%")

    # Next steps
    if os.getenv("SHOW_NEXT_STEPS", "true").lower() == "true":
        lines.extend([
            "",
            "━" * 60,
            "💡 NEXT STEPS",
            "━" * 60,
            "",
            "  1. Review the generated files in output/",
            "  2. Import to v0.dev or Lovable as needed",
            "  3. Deploy prompts to your target platform",
            "  4. For issues, refer to qa-report.md for details",
        ])

    lines.extend(["", "━" * 60, ""])

    return "\n".join(lines)


def generate_compact_notification(manifest: Dict[str, Any], cwd: str) -> str:
    """Generate a compact notification message."""
    output_rel = "output/"
    artifacts = manifest.get("artifacts", {})
    file_count = len(artifacts)

    lines = [
        "",
        "📦 Export Complete",
        f"📁 {output_rel}/ ({file_count} files)",
        "",
        "Usage:",
        "  v0.dev → v0-optimized.json",
        "  Lovable → lovable-formatted.json",
        "  Manual  → raw-prompts/",
        "",
    ]

    return "\n".join(lines)


def main():
    """Main hook entry point."""
    try:
        input_data = json.load(sys.stdin)

        tool_name = input_data.get("tool_name", "")
        tool_input = input_data.get("tool_input", {})
        cwd = input_data.get("cwd", "")

        # Only process Write and Edit tools
        if tool_name not in ("Write", "Edit"):
            sys.exit(0)

        file_path = tool_input.get("file_path", "")

        # Only process manifest.json files (created by export-generation)
        if not file_path.endswith("manifest.json"):
            sys.exit(0)

        # Load manifest
        manifest_path = os.path.join(cwd, file_path) if not os.path.isabs(file_path) else file_path

        if not os.path.exists(manifest_path):
            sys.exit(0)

        manifest = load_manifest(manifest_path)
        if not manifest:
            sys.exit(0)

        # Generate notification based on style
        style = os.getenv("NOTIFICATION_STYLE", "full").lower()

        if style == "compact":
            notification = generate_compact_notification(manifest, cwd)
        elif style == "minimal":
            notification = "\n📦 Export complete: output/\n"
        else:
            notification = generate_notification(manifest, cwd)

        # Output to user (stdout for PostToolUse is shown in transcript)
        print(notification)

        sys.exit(0)

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
