# hook__telemetry-metrics

Tracks quality metrics on workflow completion for continuous improvement and trend analysis.

## Purpose

This hook runs when the workflow status changes to COMPLETED, collecting and logging comprehensive quality metrics. These metrics enable continuous improvement by identifying trends, bottlenecks, and areas for optimization.

## Metrics Collected

| Metric | Description |
|--------|-------------|
| **Processing Duration** | Time from START to COMPLETED |
| **Iteration Count** | Total QA iterations performed |
| **Final QA Score** | Quality score (0-100) |
| **Coverage Percentage** | Requirement coverage achieved |
| **Issue Count** | Total issues found during QA |
| **Issue Type Distribution** | Breakdown by severity/category |
| **First-Pass Approval Rate** | % of workflows approved on first QA |
| **Avg Iterations per PRD** | Rolling average of iterations |
| **Quality Trend** | 7-day moving average of scores |

## Installation

### Project-level

```bash
mkdir -p .claude/hooks
cp generated-hooks/hook__telemetry-metrics/telemetry-metrics.py .claude/hooks/
```

Add to `.claude/settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/telemetry-metrics.py\"",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

### User-level

```bash
cp generated-hooks/hook__telemetry-metrics/telemetry-metrics.py ~/.claude/hooks/
```

## Example Output

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 WORKFLOW TELEMETRY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Workflow Status: COMPLETED

⏱️  Processing Metrics:
  Duration: 2h 34m 12s
  Start: 2025-01-15 09:23:00
  End:   2025-01-15 11:57:12

🔄 Iteration Metrics:
  Total QA Iterations: 2
  First-Pass Approval: No (42% rolling average)

📈 Quality Metrics:
  Final QA Score: 92/100
  Coverage: 100%
  Issues Found: 3 (minor: 3, major: 0, critical: 0)

📋 Issue Breakdown:
  - SARA: 1 issue (persona alignment)
  - THOMAS: 0 issues
  - DONNA: 2 issues (examples, formatting)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 7-DAY QUALITY TREND
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Date        Score   Issues   Duration
─────────────────────────────────────
Jan 15      92      3        2h 34m  ✓
Jan 14      88      5        3h 12m  ⚠
Jan 13      95      1        1h 45m  ✓
Jan 12      90      4        2h 20m  ✓
Jan 11      87      6        3h 30m  ⚠
Jan 10      93      2        2h 10m  ✓
Jan 09      91      3        2h 25m  ✓

─────────────────────────────────────
Average:    90.9    3.4      2h 32m
Trend:      ↗ +0.5  ↘ -0.3   → 0m

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔔 Alerts
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  Duration trend: Increasing (avg +15m vs last week)
   Consider: Reviewing agent handoff efficiency

✓ Quality trend: Stable (above 90 threshold)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💾 Metrics saved to: .claude/telemetry-metrics.jsonl
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Configuration

Environment variables:

- `TELEMETRY_FILE`: Path to metrics storage (default: `.claude/telemetry-metrics.jsonl`)
- `TREND_DAYS`: Days for trend analysis (default: `7`)
- `QUALITY_THRESHOLD`: Alert threshold for quality score (default: `90`)
- `ENABLE_ALERTS`: Enable degradation alerts (default: `true`)
- `ALERT_THRESHOLDS`: Comma-separated thresholds for alerts (default: `quality<90,duration>3h,issues>5`)

## Alert Thresholds

| Condition | Alert Message |
|-----------|---------------|
| `quality < 90` | Quality score below threshold |
| `duration > 3h` | Processing time excessive |
| `issues > 5` | Too many issues found |
| `trend ↘ > 5` | Quality degrading |
| `first_pass < 50%` | Low first-pass approval rate |

## Related Hooks

- `hook__workflow-state-transition` - Validates state transitions
- `hook__error-router` - Routes QA issues to agents
- `hook__context-integrity-check` - Validates structure
