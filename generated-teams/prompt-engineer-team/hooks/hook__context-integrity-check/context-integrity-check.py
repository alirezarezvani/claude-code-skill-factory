#!/usr/bin/env python3
"""
Context Integrity Check Hook

Validates context.md structure after each agent completion.
Checks required sections, status markers, conflicts, timestamps, and orphaned data.

Exit codes:
- 0: Integrity check passed
- 1: Non-critical warnings (allows continuation)
- 2: Critical issues (blocking, shows to Claude)
"""

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple


# Valid status values
VALID_STATUSES = {
    "START",
    "WAITING_FOR_SARA",
    "SARA_COMPLETED",
    "THOMAS_COMPLETED",
    "PROMPTS_GENERATED",
    "QA_APPROVED",
    "QA_CONDITIONAL",
    "QA_BLOCKED",
    "FINALIZING",
    "COMPLETED",
}

# Default required sections
DEFAULT_REQUIRED_SECTIONS = [
    "Status",
]


class IntegrityIssue:
    """Represents an integrity issue found during validation."""

    def __init__(self, level: str, message: str, suggestion: Optional[str] = None):
        self.level = level  # "critical" or "warning"
        self.message = message
        self.suggestion = suggestion

    def __str__(self) -> str:
        if self.suggestion:
            return f"{self.message}: {self.suggestion}"
        return self.message


class IntegrityReport:
    """Result of context integrity validation."""

    def __init__(self):
        self.issues: List[IntegrityIssue] = []
        self.stats: Dict[str, Any] = {
            "sections_found": 0,
            "sections_required": 0,
            "status_markers": 0,
            "status_valid": 0,
            "timestamps_checked": 0,
            "timestamps_valid": 0,
            "conflicts_detected": 0,
            "orphans_found": 0,
        }

    def add_issue(self, level: str, message: str, suggestion: Optional[str] = None):
        self.issues.append(IntegrityIssue(level, message, suggestion))

    @property
    def is_valid(self) -> bool:
        """Check if context passes integrity validation."""
        return not any(issue.level == "critical" for issue in self.issues)

    @property
    def has_warnings(self) -> bool:
        """Check if context has non-critical warnings."""
        return any(issue.level == "warning" for issue in self.issues)

    def format_report(self) -> str:
        """Format the integrity report as a string."""
        lines = []

        if self.is_valid:
            lines.extend([
                "",
                "✓ Context integrity check passed",
                f"  - Required sections: {self.stats['sections_found']}/{self.stats['sections_required']} present",
                f"  - Status markers: {self.stats['status_valid']}/{self.stats['status_markers']} valid",
            ])

            if self.stats['timestamps_checked'] > 0:
                lines.append(f"  - Timestamps: {self.stats['timestamps_valid']} validated")

            lines.append(f"  - Conflicts: {self.stats['conflicts_detected']} detected")
            lines.append(f"  - Orphaned data: {self.stats['orphans_found']} found")

            if self.has_warnings:
                lines.extend(["", "⚠️  Non-critical warnings:"])
                for issue in self.issues:
                    if issue.level == "warning":
                        lines.append(f"    - {issue.message}")
                        if issue.suggestion:
                            lines.append(f"      Fix: {issue.suggestion}")

            return "\n".join(lines)

        # Failed validation
        critical = [i for i in self.issues if i.level == "critical"]
        warnings = [i for i in self.issues if i.level == "warning"]

        lines.extend([
            "",
            "━" * 60,
            "❌ CONTEXT INTEGRITY CHECK FAILED",
            "━" * 60,
            "",
        ])

        if critical:
            lines.extend([
                "🚨 Critical Issues:",
            ])
            for i, issue in enumerate(critical, 1):
                lines.append(f"  {i}. {issue.message}")
                if issue.suggestion:
                    lines.append(f"     Fix: {issue.suggestion}")

        if warnings:
            lines.extend([
                "",
                "⚠️  Warnings:",
            ])
            for i, issue in enumerate(warnings, 1):
                lines.append(f"  {i}. {issue.message}")
                if issue.suggestion:
                    lines.append(f"     Fix: {issue.suggestion}")

        # Resolution suggestions
        lines.extend([
            "",
            "💡 Suggested Resolution:",
        ])

        for i, issue in enumerate(critical[:3], 1):
            action = re.sub(r'^\w+:\s*', '', issue.message)
            lines.append(f"  {i}. {action[:60]}{'...' if len(action) > 60 else ''}")

        lines.extend(["", "━" * 60, ""])

        return "\n".join(lines)


def extract_sections(content: str) -> Dict[str, Tuple[int, str]]:
    """Extract all sections from markdown content.

    Returns:
        Dict mapping section name to (line_number, content)
    """
    sections = {}

    # Match markdown headers (## or ###)
    pattern = r'^(#{2,3})\s+(.+)$'

    lines = content.split('\n')
    current_section = None
    current_content = []
    section_start = 0

    for i, line in enumerate(lines, 1):
        match = re.match(pattern, line)

        if match:
            # Save previous section
            if current_section:
                sections[current_section] = (section_start, '\n'.join(current_content))

            # Start new section
            current_section = match.group(2).strip()
            section_start = i
            current_content = []
        else:
            if current_section:
                current_content.append(line)

    # Save last section
    if current_section:
        sections[current_section] = (section_start, '\n'.join(current_content))

    return sections


def check_required_sections(sections: Dict[str, Tuple[int, str]],
                            required: List[str], report: IntegrityReport) -> None:
    """Check that all required sections are present."""
    report.stats['sections_required'] = len(required)
    report.stats['sections_found'] = sum(1 for r in required if any(r.lower() in s.lower() for s in sections.keys()))

    for req in required:
        if not any(req.lower() in s.lower() for s in sections.keys()):
            report.add_issue("critical", f"Missing required section: {req}",
                           f"Add a '## {req}' section to context.md")


def check_status_markers(sections: Dict[str, Tuple[int, str]],
                         report: IntegrityReport) -> None:
    """Check that sections have valid status markers."""
    content = '\n'.join(content for _, content in sections.values())

    # Find all Status fields
    status_matches = list(re.finditer(r'Status:\s*([^\n]+)', content, re.IGNORECASE))

    report.stats['status_markers'] = len(status_matches)

    for match in status_matches:
        status_value = match.group(1).strip().strip('*').strip().upper()
        report.stats['status_markers'] += 1

        if status_value in VALID_STATUSES:
            report.stats['status_valid'] += 1
        else:
            report.add_issue("critical",
                           f"Invalid Status value: \"{status_value}\"",
                           f"Use valid Status: {', '.join(sorted(VALID_STATUSES))}")


def check_timestamps(sections: Dict[str, Tuple[int, str]],
                     report: IntegrityReport) -> None:
    """Check that timestamps are in chronological order."""
    timestamps = []

    for section_name, (line_num, content) in sections.items():
        # Look for ISO 8601 timestamps
        ts_matches = re.finditer(r'\d{4}-\d{2}-\d{2}T?\d{2}:\d{2}:\d{2}', content)

        for match in ts_matches:
            try:
                ts_str = match.group(0)
                ts = datetime.fromisoformat(ts_str.replace('T', ' '))

                # Check for future timestamps
                if ts > datetime.now():
                    report.add_issue("warning",
                                   f"Future timestamp in {section_name}: {ts_str}",
                                   "Verify system clock is correct")

                timestamps.append((section_name, line_num, ts))
                report.stats['timestamps_checked'] += 1

                if ts <= datetime.now():
                    report.stats['timestamps_valid'] += 1

            except ValueError:
                pass

    # Check ordering
    if os.getenv("ENFORCE_STRICT_ORDER", "true").lower() == "true":
        for i in range(1, len(timestamps)):
            prev_section, prev_line, prev_ts = timestamps[i - 1]
            curr_section, curr_line, curr_ts = timestamps[i]

            if curr_ts < prev_ts:
                report.add_issue("warning",
                               f"Timestamp out of order: {curr_section} ({curr_ts}) before {prev_section} ({prev_ts})",
                               "Verify agent execution order")


def check_conflicts(sections: Dict[str, Tuple[int, str]],
                    report: IntegrityReport) -> None:
    """Check for conflicting information."""
    content_lower = '\n'.join(content.lower() for _, content in sections.values())

    # Simple conflict patterns
    conflict_patterns = [
        (r'(architecture is|design is)\s+(monolithic|micro)', "architecture"),
        (r'(database|db)\s+(is\s+)?(sql|nosql)', "database choice"),
        (r'(language|lang)\s+(is\s+)?(python|javascript|typescript|java|go)', "language"),
    ]

    for pattern, label in conflict_patterns:
        matches = re.findall(pattern, content_lower)
        if len(matches) > 1:
            # Check for conflicting values
            values = [m[0] if isinstance(m, tuple) else m for m in matches]
            if len(set(values)) > 1:
                report.add_issue("warning",
                               f"Potential conflict in {label}: {', '.join(set(values))}",
                               "Review for consistent terminology")


def check_orphans(sections: Dict[str, Tuple[int, str]],
                  report: IntegrityReport) -> None:
    """Check for orphaned (unreferenced) sections."""
    if os.getenv("ALLOW_ORPHANS", "false").lower() == "true":
        return

    # Get all section names
    section_names = set(sections.keys())

    # Get all references (links, mentions)
    all_content = '\n'.join(content for _, content in sections.values())

    referenced = set()
    for section in section_names:
        # Look for links to this section
        pattern = rf'\[{re.escape(section)}\]|\[{re.escape(section.lower())}\]'
        if re.search(pattern, all_content, re.IGNORECASE):
            referenced.add(section)

    orphans = section_names - referenced - {"Status", "Overview", "Introduction"}

    if orphans:
        report.stats['orphans_found'] = len(orphans)
        report.add_issue("warning",
                       f"Unreferenced sections: {', '.join(list(orphans)[:3])}",
                       "Consider adding cross-references or table of contents")


def validate_context_integrity(content: str) -> IntegrityReport:
    """Perform full context integrity validation."""
    report = IntegrityReport()

    # Extract sections
    sections = extract_sections(content)

    # Get required sections
    required = DEFAULT_REQUIRED_SECTIONS.copy()
    if os.getenv("REQUIRED_SECTIONS"):
        required.extend([s.strip() for s in os.getenv("REQUIRED_SECTIONS").split(',')])

    # Run checks
    check_required_sections(sections, required, report)
    check_status_markers(sections, report)
    check_timestamps(sections, report)
    check_conflicts(sections, report)
    check_orphans(sections, report)

    return report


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

        # Only process context.md files
        if not file_path.endswith("context.md"):
            sys.exit(0)

        # Get content
        if tool_name == "Write":
            content = tool_input.get("content", "")
        else:  # Edit
            # For edits, read the full file to validate
            full_path = os.path.join(cwd, file_path) if not os.path.isabs(file_path) else file_path

            if os.path.exists(full_path):
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            else:
                sys.exit(0)

        # Validate integrity
        report = validate_context_integrity(content)

        # Output report
        print(report.format_report())

        # Set exit code
        if report.is_valid:
            sys.exit(0 if not report.has_warnings else 1)
        else:
            sys.exit(2)

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
