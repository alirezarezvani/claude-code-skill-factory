#!/usr/bin/env python3
"""
Error Router Hook

Routes QA issues (QA_CONDITIONAL or QA_BLOCKED) back to responsible agents.
Categorizes issues by agent (SARA, THOMAS, DONNA) and generates fix requests.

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


# Agent responsibility patterns
AGENT_PATTERNS: Dict[str, List[str]] = {
    "SARA": [
        r"(?i)(persona|user|stakeholder|intent|goal|priority)",
        r"(?i)(requirement.*missing|misalign|wrong.*target)",
        r"(?i)(user.*story|acceptance.*criteria)",
    ],
    "THOMAS": [
        r"(?i)(architecture|component|depend|integrat|stack)",
        r"(?i)(missing.*component|wrong.*depend|incomplete.*arch)",
        r"(?i)(tech.*stack|system.*design)",
    ],
    "DONNA": [
        r"(?i)(prompt|example|format|clarif|unclear)",
        r"(?i)(missing.*example|poor.*format|unclear.*instruction)",
        r"(?i)(output.*navigat|document)",
    ],
}

AGENT_DESCRIPTIONS: Dict[str, str] = {
    "SARA": "Strategy & Requirements Analysis",
    "THOMAS": "Technical Architecture & Design",
    "DONNA": "Documentation & Output Navigation",
}

AGENT_EMOJIS: Dict[str, str] = {
    "SARA": "👤",
    "THOMAS": "🏗️",
    "DONNA": "✍️",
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


def get_iteration_number(content: str) -> int:
    """Extract iteration number from context."""
    match = re.search(r'iteration[_\s]*number[:\s]+(\d+)', content, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return 1


def extract_qa_issues(content: str) -> List[Dict[str, Any]]:
    """Extract QA issues from context.md content."""
    issues = []

    # Look for QA report section
    qa_section = re.search(
        r'##+\s*QA\s*Report.*?(?=##+\s|\Z)',
        content,
        re.DOTALL | re.IGNORECASE
    )

    if not qa_section:
        return issues

    qa_text = qa_section.group(0)

    # Extract individual issues
    issue_pattern = r'(?:^|\n)[-*]\s*\*\*([^*]+)\*\*:?\s*([^\n]+)(?:\n(?![-*]|\Z).+)*'

    for match in re.finditer(issue_pattern, qa_text, re.MULTILINE):
        severity = match.group(1).strip()
        description = match.group(2).strip()

        # Get full description (may span multiple lines)
        full_match = match.group(0)
        issues.append({
            "severity": severity,
            "description": description,
            "full_text": full_match.strip()
        })

    return issues


def categorize_issue(issue: Dict[str, Any]) -> Optional[str]:
    """Categorize an issue by responsible agent."""
    text = issue.get("full_text", issue.get("description", ""))

    for agent, patterns in AGENT_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text):
                return agent

    # Default to DONNA for unclear issues
    return "DONNA"


def generate_fix_requests(context_path: str) -> List[Dict[str, Any]]:
    """Generate fix requests categorized by agent."""
    with open(context_path, 'r', encoding='utf-8') as f:
        content = f.read()

    issues = extract_qa_issues(content)
    requests: Dict[str, List[Dict[str, Any]]] = {
        "SARA": [],
        "THOMAS": [],
        "DONNA": [],
    }

    for issue in issues:
        agent = categorize_issue(issue)
        requests[agent].append(issue)

    return [
        {
            "agent": agent,
            "issues": issues_list,
            "description": AGENT_DESCRIPTIONS[agent],
            "emoji": AGENT_EMOJIS[agent],
        }
        for agent, issues_list in requests.items()
        if issues_list
    ]


def generate_routing_notification(
    fix_requests: List[Dict[str, Any]],
    status: str,
    iteration: int
) -> str:
    """Generate the routing notification message."""

    total_issues = sum(len(req["issues"]) for req in fix_requests)

    lines = [
        "",
        "━" * 60,
        "🔄 QA ISSUE ROUTING",
        "━" * 60,
        "",
        f"Status: {status}",
        f"Iteration: {iteration}",
        "",
        f"📋 Issues Detected: {total_issues}",
        "",
    ]

    for request in fix_requests:
        agent = request["agent"]
        lines.extend([
            "━" * 60,
            f"{request['emoji']} {agent} ({request['description']})",
            "━" * 60,
            "",
        ])

        for i, issue in enumerate(request["issues"], 1):
            lines.extend([
                f"  Issue {i}: {issue['description'][:60]}{'...' if len(issue['description']) > 60 else ''}",
                "",
                "  Feedback from RACHEL:",
                f"    \"{issue['full_text'][:200]}{'...' if len(issue['full_text']) > 200 else ''}\"",
                "",
                "  Action Required:",
                "    → Update affected sections in context.md",
                "    → Address the specific feedback above",
                "",
            ])

        if not request["issues"]:
            lines.extend(["  No issues assigned to " + agent, ""])

    # Next steps
    lines.extend([
        "━" * 60,
        "📋 NEXT STEPS",
        "━" * 60,
        "",
    ])

    for request in fix_requests:
        if request["issues"]:
            agent = request["agent"]
            count = len(request["issues"])
            lines.append(f"  1. {agent}: Fix {count} issue(s)")

    lines.extend([
        "  2. Re-submit to RACHEL for validation",
        f"  3. Status: {status} → QA_APPROVED",
        "",
        "━" * 60,
        "",
    ])

    return "\n".join(lines)


def update_iteration_number(context_path: str, current_iteration: int) -> None:
    """Update the iteration number in context.md."""
    with open(context_path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_iteration = current_iteration + 1

    # Update or add iteration number
    if re.search(r'iteration[_\s]*number', content, re.IGNORECASE):
        content = re.sub(
            r'(iteration[_\s]*number[:\s]+)\d+',
            rf'\g<1>{new_iteration}',
            content,
            flags=re.IGNORECASE
        )
    else:
        # Add near Status field
        content = re.sub(
            r'(Status:\s*[^\n]+)',
            rf'\1\nIteration_Number: {new_iteration}',
            content,
            flags=re.IGNORECASE
        )

    with open(context_path, 'w', encoding='utf-8') as f:
        f.write(content)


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

        # Get new status
        new_status = None
        if tool_name == "Write":
            content = tool_input.get("content", "")
            new_status = parse_status_from_markdown(content)
        elif tool_name == "Edit":
            new_string = tool_input.get("new_string", "")
            if "Status" in new_string or "status" in new_string:
                new_status = parse_status_from_markdown(new_string)

        # Only trigger on QA_CONDITIONAL or QA_BLOCKED
        if new_status not in ("QA_CONDITIONAL", "QA_BLOCKED"):
            sys.exit(0)

        # Full context path
        full_context_path = os.path.join(cwd, file_path) if not os.path.isabs(file_path) else file_path

        # Get current iteration
        with open(full_context_path, 'r', encoding='utf-8') as f:
            context_content = f.read()
        iteration = get_iteration_number(context_content)

        # Generate fix requests
        fix_requests = generate_fix_requests(full_context_path)

        if not fix_requests:
            print("⚠️  QA status detected but no issues found in context.md", file=sys.stderr)
            sys.exit(0)

        # Check max iterations
        max_iterations = int(os.getenv("MAX_ITERATIONS", "5"))
        if iteration >= max_iterations:
            print(f"\n⚠️  Maximum iterations ({max_iterations}) reached.", file=sys.stderr)
            print("Manual review required before proceeding.\n", file=sys.stderr)
            sys.exit(0)

        # Update iteration number
        if os.getenv("ENABLE_ITERATION_TRACKING", "true").lower() == "true":
            update_iteration_number(full_context_path, iteration)
            iteration += 1

        # Generate and output notification
        notification = generate_routing_notification(fix_requests, new_status, iteration)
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
