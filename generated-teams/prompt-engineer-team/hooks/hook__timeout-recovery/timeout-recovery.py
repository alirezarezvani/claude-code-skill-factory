#!/usr/bin/env python3
"""
Timeout Recovery Hook

Detects stuck agents by monitoring context.md modification time.
Provides recovery options when timeout is exceeded.

Exit codes:
- 0: No timeout or recovery successful
- 1: Error (non-blocking, logs to stderr)
"""

import json
import os
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, Any


# Agent status mapping
STATUS_TO_AGENT: Dict[str, str] = {
    "WAITING_FOR_SARA": "SARA",
    "SARA_COMPLETED": "THOMAS",
    "THOMAS_COMPLETED": "DONNA",
    "PROMPTS_GENERATED": "RACHEL",
    "QA_CONDITIONAL": "SARA/THOMAS/DONNA",
    "QA_BLOCKED": "SARA/THOMAS/DONNA",
    "FINALIZING": "Export System",
}

AGENT_DESCRIPTIONS: Dict[str, str] = {
    "SARA": "Strategy and Requirements Analysis",
    "THOMAS": "Architecture and System Design",
    "DONNA": "Prompt Generation",
    "RACHEL": "Quality Assurance",
    "SARA/THOMAS/DONNA": "Issue Resolution",
    "Export System": "Artifact Generation",
}


def find_context_file(cwd: str) -> Optional[str]:
    """Find the context.md file in the project."""
    for root, dirs, files in os.walk(cwd):
        # Skip hidden directories and common exclusions
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ('node_modules', '__pycache__', 'venv', '.venv')]

        if 'context.md' in files:
            return os.path.join(root, 'context.md')

    return None


def parse_status_from_file(file_path: str) -> Optional[str]:
    """Extract Status value from context.md file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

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

    except Exception:
        pass

    return None


def get_file_modification_time(file_path: str) -> Optional[float]:
    """Get the last modification time of a file."""
    try:
        return os.path.getmtime(file_path)
    except Exception:
        return None


def get_expected_agent(status: str) -> Optional[str]:
    """Determine which agent should be working based on status."""
    return STATUS_TO_AGENT.get(status)


def format_duration(seconds: float) -> str:
    """Format duration in human-readable format."""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)

    if minutes > 0:
        return f"{minutes} minute{'s' if minutes != 1 else ''}"
    else:
        return f"{secs} second{'s' if secs != 1 else ''}"


def generate_timeout_notification(
    context_file: str,
    last_update: float,
    timeout: int,
    status: str,
    expected_agent: str,
) -> str:
    """Generate timeout notification with recovery options."""

    time_since_update = time.time() - last_update
    overdue = time_since_update - timeout

    lines = [
        "",
        "━" * 60,
        "⏰ AGENT TIMEOUT DETECTED",
        "━" * 60,
        "",
        f"Context File: {os.path.relpath(context_file)}",
        f"Last Updated: {format_duration(time_since_update)} ago",
        f"Timeout Threshold: {format_duration(timeout)}",
        "",
        f"Current Status: {status}",
        f"Expected Agent: {expected_agent} ({AGENT_DESCRIPTIONS.get(expected_agent, 'Unknown')})",
        "",
        f"🚨 Issue: {expected_agent} appears to be stuck or unresponsive",
        "",
        "━" * 60,
        "💡 RECOVERY OPTIONS",
        "━" * 60,
        "",
    ]

    # Generate recovery options based on agent
    if expected_agent == "SARA":
        options = [
            ("1. Retry SARA", "Re-invoke SARA to continue analysis.",
             '/agent sara "Continue from where you left off. Complete the requirements analysis."'),
            ("2. Skip to THOMAS", "Proceed with available requirements.",
             "Update Status to SARA_COMPLETED in context.md"),
            ("3. Restart SARA", "Clear work and restart from beginning.",
             '/agent sara "Restart requirements analysis from the beginning."'),
        ]
    elif expected_agent == "THOMAS":
        options = [
            ("1. Retry THOMAS", "Re-invoke THOMAS to continue architecture design.",
             '/agent thomas "Continue from where you left off. Complete the system architecture."'),
            ("2. Skip to DONNA", "Proceed with available architecture.",
             "Update Status to THOMAS_COMPLETED in context.md"),
            ("3. Restart THOMAS", "Clear work and restart architecture design.",
             '/agent thomas "Restart architecture design. Use SARA\'s latest requirements."'),
        ]
    elif expected_agent == "DONNA":
        options = [
            ("1. Retry DONNA", "Re-invoke DONNA to continue prompt generation.",
             '/agent donna "Continue generating prompts. Pick up from where you stopped."'),
            ("2. Skip to QA", "Proceed with available prompts.",
             "Update Status to PROMPTS_GENERATED in context.md"),
            ("3. Restart DONNA", "Clear work and restart prompt generation.",
             '/agent donna "Restart prompt generation from scratch. Use THOMAS\'s latest architecture."'),
        ]
    else:
        options = [
            ("1. Retry Current Step", "Re-invoke the current agent.",
             "/agent <name> \"Continue from where you left off.\""),
            ("2. Skip to Next", "Proceed to the next workflow step.",
             "Update Status manually in context.md"),
            ("3. Restart Step", "Clear and restart the current step.",
             "/agent <name> \"Restart this task from the beginning.\""),
        ]

    for i, (title, desc, command) in enumerate(options, 1):
        lines.extend([
            title,
            desc,
            "",
            f"   Command: {command}",
            "",
        ])

    # Manual intervention
    lines.extend([
        "4. Manual Intervention",
        "   Take manual control to diagnose and fix the issue.",
        "",
        "   Actions:",
        "   - Review conversation transcript for errors",
        "   - Check context.md for corruption",
        "   - Verify agent instructions are clear",
        "",
    ])

    # Log location
    log_file = os.getenv("TIMEOUT_LOG", ".claude/timeout-log.jsonl")

    lines.extend([
        "━" * 60,
        "📋 TIMEOUT LOG",
        "━" * 60,
        "",
        f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Status: {status} | Agent: {expected_agent} | Timeout: {timeout}s",
        "",
        f"💾 Timeout log: {log_file}",
        "",
        "━" * 60,
        "",
    ])

    return "\n".join(lines)


def log_timeout(context_file: str, status: str, agent: str, timeout: int, log_file: str) -> None:
    """Append timeout event to log file."""
    try:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        entry = {
            "timestamp": datetime.now().isoformat(),
            "context_file": context_file,
            "status": status,
            "expected_agent": agent,
            "timeout_seconds": timeout,
        }

        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry) + '\n')
    except Exception:
        pass


def main():
    """Main hook entry point."""
    try:
        input_data = json.load(sys.stdin)

        cwd = input_data.get("cwd", "")
        hook_event = input_data.get("hook_event_name", "")

        # Only process Notification events
        if hook_event != "Notification":
            sys.exit(0)

        # Get configuration
        timeout = int(os.getenv("TIMEOUT_SECONDS", "300"))  # 5 minutes default
        context_file_override = os.getenv("CONTEXT_FILE", "")

        # Find context.md
        if context_file_override and os.path.isabs(context_file_override):
            context_file = context_file_override
        else:
            context_file = find_context_file(cwd)

        if not context_file:
            sys.exit(0)

        # Get file modification time
        mod_time = get_file_modification_time(context_file)
        if mod_time is None:
            sys.exit(0)

        # Check if timeout exceeded
        time_since_update = time.time() - mod_time

        if time_since_update < timeout:
            sys.exit(0)

        # Get current status
        status = parse_status_from_file(context_file)
        if not status:
            sys.exit(0)

        # Check if workflow is already complete
        if status == "COMPLETED":
            sys.exit(0)

        # Determine expected agent
        expected_agent = get_expected_agent(status)
        if not expected_agent:
            sys.exit(0)

        # Generate and display notification
        notification = generate_timeout_notification(
            context_file,
            mod_time,
            timeout,
            status,
            expected_agent,
        )

        # Output to user
        print(notification)

        # Log timeout
        log_file = os.getenv("TIMEOUT_LOG", ".claude/timeout-log.jsonl")
        if not os.path.isabs(log_file):
            log_file = os.path.join(cwd, log_file)

        log_timeout(context_file, status, expected_agent, timeout, log_file)

        sys.exit(0)

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
