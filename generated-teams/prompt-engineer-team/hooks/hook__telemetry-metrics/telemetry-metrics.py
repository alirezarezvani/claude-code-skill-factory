#!/usr/bin/env python3
"""
Telemetry Metrics Hook

Tracks quality metrics on workflow completion for continuous improvement.
Collects duration, iterations, QA scores, issues, and calculates trends.

Exit codes:
- 0: Success or not applicable
- 1: Error (non-blocking, logs to stderr)
"""

import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, Any, List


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


def extract_timestamps(content: str) -> Dict[str, Optional[datetime]]:
    """Extract start and end timestamps from context."""
    timestamps = {
        "start": None,
        "end": None,
    }

    # Look for timestamp patterns in common locations
    for line in content.split('\n'):
        # ISO 8601 timestamps
        matches = re.finditer(r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}', line)

        for match in matches:
            try:
                ts_str = match.group(0).replace('T', ' ')
                ts = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S")

                # Classify as start or end based on context
                line_lower = line.lower()
                if any(kw in line_lower for kw in ['start', 'begin', 'created', 'initiated']):
                    if timestamps["start"] is None or ts < timestamps["start"]:
                        timestamps["start"] = ts
                elif any(kw in line_lower for kw in ['end', 'complete', 'finish', 'done']):
                    if timestamps["end"] is None or ts > timestamps["end"]:
                        timestamps["end"] = ts

            except ValueError:
                continue

    return timestamps


def extract_qa_metrics(content: str) -> Dict[str, Any]:
    """Extract QA metrics from context."""
    metrics = {
        "score": None,
        "coverage": None,
        "issues": [],
        "iteration": 1,
    }

    # Extract QA score
    score_match = re.search(r'(?:Score|Overall)[^\d]*(\d+)', content, re.IGNORECASE)
    if score_match:
        metrics["score"] = int(score_match.group(1))

    # Extract coverage
    coverage_match = re.search(r'(?:Coverage)[^\d]*(\d+)', content, re.IGNORECASE)
    if coverage_match:
        metrics["coverage"] = int(coverage_match.group(1))

    # Extract iteration number
    iter_match = re.search(r'iteration[_\s]*number[:\s]+(\d+)', content, re.IGNORECASE)
    if iter_match:
        metrics["iteration"] = int(iter_match.group(1))

    # Extract issues by severity
    severity_pattern = r'(?:^|\n)[-*]\s*\*\*([^*]+)\*\*:?\s*([^\n]+)'

    for match in re.finditer(severity_pattern, content, re.MULTILINE):
        severity = match.group(1).strip().lower()
        description = match.group(2).strip()

        # Map to categories
        if 'minor' in severity:
            category = 'minor'
        elif 'major' in severity:
            category = 'major'
        elif 'critical' in severity:
            category = 'critical'
        else:
            category = 'unknown'

        metrics["issues"].append({
            "severity": category,
            "description": description[:100],
        })

    # Categorize issues by agent
    agent_issues = {"SARA": 0, "THOMAS": 0, "DONNA": 0}

    for issue in metrics["issues"]:
        desc = issue["description"].lower()
        if any(kw in desc for kw in ['persona', 'intent', 'priority', 'requirement']):
            agent_issues["SARA"] += 1
        elif any(kw in desc for kw in ['architecture', 'component', 'depend']):
            agent_issues["THOMAS"] += 1
        else:
            agent_issues["DONNA"] += 1

    metrics["agent_breakdown"] = agent_issues

    return metrics


def load_historical_metrics(telemetry_file: str, days: int = 7) -> List[Dict[str, Any]]:
    """Load recent metrics for trend analysis."""
    history = []

    try:
        if os.path.exists(telemetry_file):
            with open(telemetry_file, 'r', encoding='utf-8') as f:
                cutoff = datetime.now() - timedelta(days=days)

                for line in f:
                    try:
                        entry = json.loads(line)
                        ts = datetime.fromisoformat(entry.get('timestamp', ''))
                        if ts > cutoff:
                            history.append(entry)
                    except (json.JSONDecodeError, ValueError):
                        continue
    except Exception:
        pass

    return history


def calculate_trends(history: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calculate trend metrics from historical data."""
    if len(history) < 2:
        return {
            "avg_score": None,
            "avg_issues": None,
            "avg_duration": None,
            "trend_score": None,
            "trend_issues": None,
            "trend_duration": None,
            "first_pass_rate": None,
        }

    scores = [e.get('qa_score') for e in history if e.get('qa_score') is not None]
    issues = [e.get('issue_count', 0) for e in history]
    durations = [e.get('duration_seconds', 0) for e in history if e.get('duration_seconds')]
    first_passes = [e for e in history if e.get('iterations', 1) == 1]

    return {
        "avg_score": sum(scores) / len(scores) if scores else None,
        "avg_issues": sum(issues) / len(issues) if issues else None,
        "avg_duration": sum(durations) / len(durations) if durations else None,
        "trend_score": (scores[-1] - scores[0]) if len(scores) >= 2 else None,
        "trend_issues": (issues[-1] - issues[0]) if len(issues) >= 2 else None,
        "trend_duration": (durations[-1] - durations[0]) if len(durations) >= 2 else None,
        "first_pass_rate": len(first_passes) / len(history) if history else None,
    }


def format_duration(seconds: int) -> str:
    """Format duration in human-readable format."""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    if hours > 0:
        return f"{hours}h {minutes}m {secs}s"
    elif minutes > 0:
        return f"{minutes}m {secs}s"
    else:
        return f"{secs}s"


def generate_telemetry_report(
    qa_metrics: Dict[str, Any],
    timestamps: Dict[str, Optional[datetime]],
    history: List[Dict[str, Any]],
    trends: Dict[str, Any],
) -> str:
    """Generate the telemetry report."""
    lines = [
        "",
        "━" * 60,
        "📊 WORKFLOW TELEMETRY",
        "━" * 60,
        "",
        "Workflow Status: COMPLETED",
        "",
    ]

    # Processing metrics
    if timestamps["start"] and timestamps["end"]:
        duration = int((timestamps["end"] - timestamps["start"]).total_seconds())

        lines.extend([
            "⏱️  Processing Metrics:",
            f"  Duration: {format_duration(duration)}",
            f"  Start: {timestamps['start'].strftime('%Y-%m-%d %H:%M:%S')}",
            f"  End:   {timestamps['end'].strftime('%Y-%m-%d %H:%M:%S')}",
            "",
        ])
    else:
        duration = 0

    # Iteration metrics
    first_pass = qa_metrics["iteration"] == 1
    first_pass_rate = trends.get("first_pass_rate", 0)

    lines.extend([
        "🔄 Iteration Metrics:",
        f"  Total QA Iterations: {qa_metrics['iteration']}",
        f"  First-Pass Approval: {'Yes' if first_pass else 'No'} ({first_pass_rate*100:.0f}% rolling average)",
        "",
    ])

    # Quality metrics
    lines.extend([
        "📈 Quality Metrics:",
    ])

    if qa_metrics["score"] is not None:
        lines.append(f"  Final QA Score: {qa_metrics['score']}/100")

    if qa_metrics["coverage"] is not None:
        lines.append(f"  Coverage: {qa_metrics['coverage']}%")

    issues_by_severity = {}
    for issue in qa_metrics["issues"]:
        severity = issue["severity"]
        issues_by_severity[severity] = issues_by_severity.get(severity, 0) + 1

    if issues_by_severity:
        issue_summary = ", ".join([f"{v} {k}" for k, v in sorted(issues_by_severity.items())])
        lines.append(f"  Issues Found: {len(qa_metrics['issues'])} ({issue_summary})")

    lines.append("")

    # Issue breakdown by agent
    if qa_metrics["agent_breakdown"]:
        lines.extend([
            "📋 Issue Breakdown:",
        ])

        for agent, count in qa_metrics["agent_breakdown"].items():
            if count > 0:
                lines.append(f"  - {agent}: {count} issue(s)")

        lines.append("")

    # Trend table
    if history:
        trend_days = int(os.getenv("TREND_DAYS", "7"))

        lines.extend([
            "━" * 60,
            f"📊 {trend_days}-DAY QUALITY TREND",
            "━" * 60,
            "",
            "Date        Score   Issues   Duration",
            "─" * 45,
        ])

        for entry in history:
            date = datetime.fromisoformat(entry.get('timestamp', '')).strftime('%b %d')
            score = entry.get('qa_score', 'N/A')
            issues = entry.get('issue_count', 0)
            dur = format_duration(entry.get('duration_seconds', 0))

            score_str = f"{score:3}" if isinstance(score, int) else "  N"
            status = "✓" if isinstance(score, int) and score >= 90 else "⚠"

            lines.append(f"{date}      {score_str}      {issues:^3}     {dur:^6}  {status}")

        # Averages
        if trends["avg_score"]:
            avg_dur = format_duration(int(trends["avg_duration"] or 0))
            lines.extend([
                "─" * 45,
                f"Average:    {trends['avg_score']:.1f}    {trends['avg_issues']:.1f}     {avg_dur:^6}",
            ])

            # Trends
            trend_symbols = []
            if trends["trend_score"]:
                sym = "↗" if trends["trend_score"] > 0 else "↘" if trends["trend_score"] < 0 else "→"
                trend_symbols.append(f"{sym} {trends['trend_score']:+.1f}")
            if trends["trend_issues"]:
                sym = "↗" if trends["trend_issues"] > 0 else "↘" if trends["trend_issues"] < 0 else "→"
                trend_symbols.append(f"{sym} {trends['trend_issues']:+.1f}")
            if trends["trend_duration"]:
                sym = "↗" if trends["trend_duration"] > 0 else "↘" if trends["trend_duration"] < 0 else "→"
                trend_symbols.append(f"{sym} {format_duration(int(trends['trend_duration']))}")

            lines.append(f"Trend:      {'  '.join(trend_symbols) if trend_symbols else 'No trend'}")

        lines.append("")

    # Alerts
    if os.getenv("ENABLE_ALERTS", "true").lower() == "true":
        alerts = []

        quality_threshold = int(os.getenv("QUALITY_THRESHOLD", "90"))
        if qa_metrics["score"] and qa_metrics["score"] < quality_threshold:
            alerts.append(f"⚠️  Quality score below threshold: {qa_metrics['score']} < {quality_threshold}")

        if duration > 10800:  # 3 hours
            alerts.append("⚠️  Duration excessive: Consider reviewing agent efficiency")

        if len(qa_metrics["issues"]) > 5:
            alerts.append(f"⚠️  High issue count: {len(qa_metrics['issues'])} issues found")

        if trends["trend_score"] and trends["trend_score"] < -5:
            alerts.append("⚠️  Quality trend: Degrading over recent workflows")

        if first_pass_rate and first_pass_rate < 0.5 and not first_pass:
            alerts.append(f"⚠️  Low first-pass approval: {first_pass_rate*100:.0f}% below target")

        if alerts:
            lines.extend([
                "━" * 60,
                "🔔 Alerts",
                "━" * 60,
                "",
            ])
            for alert in alerts:
                lines.append(alert)
            lines.append("")

    lines.extend([
        "━" * 60,
        f"💾 Metrics saved to: {os.getenv('TELEMETRY_FILE', '.claude/telemetry-metrics.jsonl')}",
        "━" * 60,
        "",
    ])

    return "\n".join(lines)


def save_metrics(telemetry_file: str, metrics: Dict[str, Any]) -> None:
    """Append metrics to telemetry log file."""
    try:
        log_path = Path(telemetry_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(metrics) + '\n')
    except Exception:
        pass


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
            full_path = os.path.join(cwd, file_path) if not os.path.isabs(file_path) else file_path

            if os.path.exists(full_path):
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            else:
                sys.exit(0)

        # Check for COMPLETED status
        status = parse_status_from_markdown(content)
        if status != "COMPLETED":
            sys.exit(0)

        # Extract metrics
        timestamps = extract_timestamps(content)
        qa_metrics = extract_qa_metrics(content)

        # Load historical data
        telemetry_file = os.getenv("TELEMETRY_FILE", ".claude/telemetry-metrics.jsonl")
        if not os.path.isabs(telemetry_file):
            telemetry_file = os.path.join(cwd, telemetry_file)

        trend_days = int(os.getenv("TREND_DAYS", "7"))
        history = load_historical_metrics(telemetry_file, trend_days)
        trends = calculate_trends(history)

        # Generate report
        report = generate_telemetry_report(qa_metrics, timestamps, history, trends)
        print(report)

        # Save current metrics
        duration = 0
        if timestamps["start"] and timestamps["end"]:
            duration = int((timestamps["end"] - timestamps["start"]).total_seconds())

        metrics_entry = {
            "timestamp": datetime.now().isoformat(),
            "qa_score": qa_metrics.get("score"),
            "coverage": qa_metrics.get("coverage"),
            "issue_count": len(qa_metrics.get("issues", [])),
            "iterations": qa_metrics.get("iteration", 1),
            "duration_seconds": duration,
            "agent_breakdown": qa_metrics.get("agent_breakdown", {}),
        }

        save_metrics(telemetry_file, metrics_entry)

        sys.exit(0)

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
