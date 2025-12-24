#!/usr/bin/env python3
"""
Workflow State Transition Validator Hook

Validates state transitions in context.md Status field to prevent invalid workflows.
Valid transitions follow: START -> WAITING_FOR_SARA -> SARA_COMPLETED -> THOMAS_COMPLETED
-> PROMPTS_GENERATED -> QA_* -> FINALIZING -> COMPLETED

Exit codes:
- 0: Valid transition (allow)
- 1: Error/exception (non-blocking, logs to stderr)
- 2: Invalid transition (blocking, shows message to Claude)
"""

import json
import re
import sys
import os
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple, Set


# Valid state machine definition
VALID_TRANSITIONS: dict[str, Set[str]] = {
    "START": {"WAITING_FOR_SARA", "SARA_COMPLETED"},
    "WAITING_FOR_SARA": {"SARA_COMPLETED"},
    "SARA_COMPLETED": {"THOMAS_COMPLETED"},
    "THOMAS_COMPLETED": {"PROMPTS_GENERATED"},
    "PROMPTS_GENERATED": {"QA_APPROVED", "QA_CONDITIONAL", "QA_BLOCKED"},
    "QA_CONDITIONAL": {"QA_APPROVED", "QA_BLOCKED", "FINALIZING"},
    "QA_BLOCKED": {"QA_APPROVED", "QA_CONDITIONAL"},
    "QA_APPROVED": {"FINALIZING"},
    "FINALIZING": {"COMPLETED"},
    "COMPLETED": set(),  # Terminal state
}

# All valid states (for validation)
ALL_STATES: Set[str] = set(VALID_TRANSITIONS.keys()) | {
    "QA_APPROVED", "QA_CONDITIONAL", "QA_BLOCKED"
}


def parse_status_from_markdown(content: str) -> Optional[str]:
    """
    Extract Status value from markdown content.

    Looks for patterns like:
    - Status: VALUE
    - **Status:** VALUE
    - | Status | VALUE |
    """
    patterns = [
        r'(?:^|\n)Status:\s*([^\n]+)',
        r'(?:^|\n)\*\*Status\*\*:\s*([^\n]+)',
        r'\|\s*Status\s*\|\s*([^\||]+)\s*\|',
    ]

    for pattern in patterns:
        match = re.search(pattern, content, re.MULTILINE | re.IGNORECASE)
        if match:
            status = match.group(1).strip()
            # Clean up common formatting
            status = re.sub(r'\*\*', '', status)
            status = status.strip('`\'"')
            return status

    return None


def get_current_status(file_path: str) -> Optional[str]:
    """Read current Status from existing file."""
    try:
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return parse_status_from_markdown(content)
    except Exception:
        pass
    return None


def get_new_status(tool_input: dict) -> Optional[str]:
    """Extract new Status from tool input."""
    content = ""

    # For Write tool, check new content
    if tool_input.get("tool_name") == "Write":
        content = tool_input.get("content", "")
    # For Edit tool, check the replacement text
    elif tool_input.get("tool_name") == "Edit":
        new_string = tool_input.get("new_string", "")
        # Only if the edit contains "Status:"
        if "Status" in new_string or "status" in new_string:
            content = new_string

    return parse_status_from_markdown(content) if content else None


def validate_transition(from_state: str, to_state: str) -> Tuple[bool, Optional[str]]:
    """
    Validate a state transition.

    Returns:
        (is_valid, error_message)
    """
    # Normalize states
    from_state = from_state.strip().upper()
    to_state = to_state.strip().upper()

    # Check if states are recognized
    if from_state not in ALL_STATES:
        return False, f"Unknown current state: {from_state}"

    if to_state not in ALL_STATES:
        return False, f"Unknown target state: {to_state}"

    # Same state is always valid (no-op)
    if from_state == to_state:
        return True, None

    # Check transition validity
    allowed_next = VALID_TRANSITIONS.get(from_state, set())

    if to_state not in allowed_next:
        # Find what's missing
        required_states = find_required_states(from_state, to_state)
        if required_states:
            return False, (
                f"Invalid state transition: {from_state} -> {to_state}\n"
                f"Missing required steps: {', '.join(required_states)}"
            )
        return False, f"Invalid state transition: {from_state} -> {to_state}"

    return True, None


def find_required_states(from_state: str, to_state: str) -> list[str]:
    """Find intermediate states required for a valid transition."""
    # BFS to find path
    from collections import deque

    queue = deque([(from_state, [])])
    visited = {from_state}

    while queue:
        current, path = queue.popleft()

        if current == to_state:
            return []

        for next_state in VALID_TRANSITIONS.get(current, set()):
            if next_state not in visited:
                visited.add(next_state)
                new_path = path + [next_state]
                if next_state == to_state:
                    return []
                if to_state in VALID_TRANSITIONS.get(next_state, set()):
                    return new_path[:1]  # Return first missing step
                queue.append((next_state, new_path))

    return []


def log_transition(from_state: str, to_state: str, log_file: str = ".claude/workflow-transitions.log"):
    """Log a valid transition with timestamp."""
    try:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().isoformat()
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(f"{timestamp} | {from_state} -> {to_state}\n")
    except Exception:
        pass  # Don't fail on logging errors


def main():
    """Main hook entry point."""
    try:
        # Read hook input from stdin
        input_data = json.load(sys.stdin)

        tool_name = input_data.get("tool_name", "")
        tool_input = input_data.get("tool_input", {})

        # Only process Write and Edit tools
        if tool_name not in ("Write", "Edit"):
            sys.exit(0)

        file_path = tool_input.get("file_path", "")

        # Only process context.md files
        if not file_path.endswith("context.md"):
            sys.exit(0)

        # Get current and new status
        current_status = get_current_status(file_path)
        new_status = get_new_status({"tool_name": tool_name, **tool_input})

        # If no status change detected, allow
        if not new_status:
            sys.exit(0)

        # If no current status (new file), allow any valid state
        if not current_status:
            if new_status in ALL_STATES:
                sys.exit(0)
            else:
                print(f"Invalid initial state: {new_status}", file=sys.stderr)
                sys.exit(2)

        # Validate transition
        is_valid, error_msg = validate_transition(current_status, new_status)

        if not is_valid:
            # Block the tool use with exit code 2
            print(f"Workflow State Transition Blocked: {error_msg}", file=sys.stderr)
            print("\nValid workflow states:", file=sys.stderr)
            print("START -> WAITING_FOR_SARA -> SARA_COMPLETED -> THOMAS_COMPLETED", file=sys.stderr)
            print("-> PROMPTS_GENERATED -> QA_APPROVED/CONDITIONAL/BLOCKED -> FINALIZING -> COMPLETED", file=sys.stderr)
            sys.exit(2)

        # Log valid transition
        if os.getenv("ENABLE_LOGGING", "true").lower() == "true":
            log_file = os.getenv("LOG_FILE", ".claude/workflow-transitions.log")
            log_transition(current_status, new_status, log_file)

        # Allow the operation
        sys.exit(0)

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
