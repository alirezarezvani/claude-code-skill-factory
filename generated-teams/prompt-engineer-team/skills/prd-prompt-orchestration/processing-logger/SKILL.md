---
name: processing-logger
description: Strategic logger that maintains shared context.md blackboard for inter-agent communication, state tracking, and audit trail in multi-agent orchestration workflows
---

# Processing Logger

This skill serves as the shared state management system, maintaining a context.md "blackboard" that enables inter-agent communication and provides a complete audit trail of the PRD → Prompt Sequence orchestration workflow.

## Purpose

Processing Logger enables multi-agent orchestration by:
- **Shared Context**: context.md blackboard that all agents can read/write
- **Agent Communication**: SARA → THOMAS → DONNA → RACHEL handoffs
- **State Tracking**: Current processing stage, status markers, timestamps
- **Iteration History**: Which agent fixed what, when, and why
- **Audit Trail**: Complete record of all processing decisions

## Capabilities

### Context Management
- **Initialize Context**: Create context.md with template structure
- **Append Sections**: Each agent writes its output to context.md
- **Update Status**: Track current stage (analyzing/architecting/generating/validating)
- **Timestamps**: Record when each agent completed its work

### Agent Outputs

**SARA (prd-parser)** writes:
- PRD analysis (business intent, personas, features)
- Feature prioritization (MoSCoW classification)
- Constraints and risks identified
- Ambiguities requiring clarification

**THOMAS (component-analyzer)** writes:
- Component tree hierarchy
- Dependency mappings
- Data model definitions
- Build sequence for prompts

**DONNA (prompt-generator)** writes:
- System prompt (project context)
- Prompt sequence (step-by-step)
- Design system references
- Platform optimization notes

**RACHEL (validation-qa)** writes:
- Quality scores (completeness, clarity, consistency, executability)
- Issues identified with severity
- Approval status (APPROVED/CONDITIONAL/BLOCKED)
- Recommendations for improvement

### State Tracking

**Status Markers**:
- `[PENDING]` - Agent hasn't started yet
- `[IN_PROGRESS]` - Agent is currently working
- `[COMPLETE]` - Agent finished successfully
- `[ISSUES]` - Agent finished with issues to address

**Iteration Logging**:
- Fix attempts (which agent, what was fixed, result)
- Re-validation scores
- Approval status changes
- Human override decisions

### Audit Trail

**Captured Information**:
- Agent name and role
- Input sources (file paths, previous agent outputs)
- Output generated (key metrics, counts)
- Timestamps (start, complete, duration)
- Issues encountered and resolved

## Input Requirements

### Agent Output Data

Each agent provides its output for logging:

```json
{
  "agent": "prd-parser",
  "agent_role": "SARA",
  "status": "COMPLETE",
  "output": {
    "features": { ... },
    "personas": [ ... ]
  },
  "metrics": {
    "features_extracted": 12,
    "confidence_score": 0.85
  },
  "issues": [],
  "timestamp": "ISO 8601"
}
```

### Context Update Types

- **initialize**: Create new context.md
- **append**: Add agent output section
- **update_status**: Change status marker
- **log_iteration**: Record fix/iteration
- **complete_mark**: Mark processing complete

## Output Format

### context.md Structure

```markdown
# PRD Processing Context

**Project**: [Product Name]
**Started**: [ISO Timestamp]
**Status**: [CURRENT_STAGE]

---

## Agent Status

| Agent | Role | Status | Last Updated |
|-------|------|--------|--------------|
| prd-parser | SARA | [COMPLETE] | 2024-12-24T10:00:00Z |
| component-analyzer | THOMAS | [COMPLETE] | 2024-12-24T10:05:00Z |
| prompt-generator | DONNA | [IN_PROGRESS] | 2024-12-24T10:10:00Z |
| validation-qa | RACHEL | [PENDING] | - |

---

## SARA Output (prd-parser)

### Business Intent
- **Problem**: [problem statement]
- **Solution**: [value proposition]

### Features (MoSCoW)
- **MUST** (4): [list]
- **SHOULD** (3): [list]
- **COULD** (2): [list]

### Issues Found
- [Risk/ambiguity list]

---

## THOMAS Output (component-analyzer)

### Component Tree
- Total Components: 12
- Max Depth: 4

### Build Sequence
1. LayoutShell → ...
2. ImpressionsCard → ...

---

## DONNA Output (prompt-generator)

### Prompt Sequence
- Total Prompts: 7
- Platform: v0.dev

### System Prompt
[project context and tech stack]

---

## RACHEL Output (validation-qa)

### Quality Scores
- Completeness: 22/25
- Clarity: 24/25
- Consistency: 25/25
- Executability: 23/25
- **Overall: 94/100 (APPROVED)**

---

## Iteration History

[Records of fixes and re-validations]

---

## Final Status

**Approval**: APPROVED
**Export Location**: output/
**Completed At**: [ISO Timestamp]
```

## How to Use

### Initialize Context
```
Hey Claude—I just added the "processing-logger" skill. Can you initialize a new processing context for "My Product"?

```

### Log Agent Output
```
Hey Claude—I just added the "processing-logger" skill. Can you append SARA's PRD analysis to the context?

[Paste prd-parser output]
```

### Update Status
```
Hey Claude—I just added the "processing-logger" skill. Can you update the status to show DONNA is in progress?
```

### Log Iteration
```
Hey Claude—I just added the "processing-logger" skill. Can you log that RACHEL found issues and DONNA fixed them?

[Paste iteration details]
```

## Scripts

### processing_logger.py

Main logger for context.md management.

**Key Functions**:
- `initialize_context(project_name: str, prd_path: str) -> str`: Create new context.md
- `append_agent_output(agent_name: str, output: Dict) -> None`: Add agent section
- `update_status(agent: str, status: str) -> None`: Update status marker
- `log_iteration(agent: str, action: str, result: str) -> None`: Log fix attempt
- `read_context() -> str`: Read current context.md
- `complete_processing(final_status: str) -> None`: Mark processing complete

**Classes**:
```python
class ProcessingLogger:
    def __init__(self, context_path: str = "context.md"):
        self.context_path = context_path
        self.current_status = {}

    def initialize(self, project_name: str) -> None:
        """Initialize new context file"""
        pass

    def log_agent(self, agent: str, role: str, output: Dict) -> None:
        """Log agent output to context"""
        pass

    def update_agent_status(self, agent: str, status: str) -> None:
        """Update agent status marker"""
        pass
```

### section_builder.py

Builds formatted sections for each agent.

**Key Functions**:
- `build_prd_section(output: Dict) -> str`: Format SARA's output
- `build_architecture_section(output: Dict) -> str`: Format THOMAS's output
- `build_prompts_section(output: Dict) -> str`: Format DONNA's output
- `build_validation_section(output: Dict) -> str`: Format RACHEL's output
- `build_status_table(status: Dict) -> str`: Format agent status table

### status_tracker.py

Tracks agent statuses and timestamps.

**Key Functions**:
- `update_status(agent: str, status: str) -> None`: Update single agent
- `get_current_stage() -> str`: Determine overall processing stage
- `is_complete() -> bool`: Check if all agents finished
- `get_blocking_agents() -> List[str]`: Find agents blocking progress

### iteration_logger.py

Logs fixes and iteration attempts.

**Key Functions**:
- `log_fix(agent: str, issue: str, fix: str, result: str) -> None`: Log fix attempt
- `log_revalidation(old_score: int, new_score: int) -> None`: Log re-validation
- `get_iteration_count() -> int`: Count total iterations
- `format_iteration_history() -> str`: Format for context.md

## Best Practices

### Context Updates
1. **Initialize First**: Always create context.md before any agent processing
2. **Sequential Updates**: Update in order (SARA → THOMAS → DONNA → RACHEL)
3. **Complete Each Section**: Ensure all fields populated before moving on
4. **Status Consistency**: Update status markers as agents progress

### Iteration Logging
1. **Log All Fixes**: Even failed attempts should be logged
2. **Include Timestamps**: Track when each fix was attempted
3. **Note Agent Actions**: Which agent made what fix
4. **Record Results**: Success/failure and new scores

### Reading Context
1. **Read Before Write**: Always check current state before appending
2. **Parse Status Table**: Extract current agent statuses
3. **Check Dependencies**: Verify previous agents complete
4. **Validate Structure**: Ensure context.md is well-formed

## Limitations

### File System Dependencies
- Requires write access to context.md location
- Concurrent writes may cause conflicts (use locking or sequential access)
- File size grows with iterations (may need cleanup for very long runs)

### Scope Boundaries
- Does NOT execute agents (only logs their output)
- Does NOT make decisions (tracks decisions made by agents/humans)
- Does NOT validate agent output (validation-qa does that)
- Does NOT export files (export-formatter does that)

### When NOT to Use This Skill
- To execute agent processing (use agents directly)
- To validate output quality (use validation-qa)
- To export final artifacts (use export-formatter)
- For distributed systems (single-node only)

### Known Constraints
- Assumes sequential agent execution
- No built-in conflict resolution for concurrent writes
- No automatic cleanup of old iterations
- Markdown formatting is manual (no validation)

## Integration

**Used By All Agents**:
- `prd-parser` (SARA) → Writes PRD analysis section
- `component-analyzer` (THOMAS) → Writes architecture section
- `prompt-generator` (DONNA) → Writes prompts section
- `validation-qa` (RACHEL) → Writes validation section

**Orchestration Flow**:
```
Initialize Context
    ↓
SARA completes → Log output → Update status
    ↓
THOMAS completes → Log output → Update status
    ↓
DONNA completes → Log output → Update status
    ↓
RACHEL completes → Log output → Update status
    ↓
If issues → Iterate → Log fixes → Re-validate
    ↓
Complete → Finalize → Export
```

## Context.md Template

```markdown
# PRD Processing Context

**Project**: {{PROJECT_NAME}}
**Started**: {{START_TIME}}
**Status**: {{CURRENT_STAGE}}

---

## Agent Status

{{AGENT_STATUS_TABLE}}

---

## SARA Output (prd-parser)

{{SARA_SECTION}}

---

## THOMAS Output (component-analyzer)

{{THOMAS_SECTION}}

---

## DONNA Output (prompt-generator)

{{DONNA_SECTION}}

---

## RACHEL Output (validation-qa)

{{RACHEL_SECTION}}

---

## Iteration History

{{ITERATION_HISTORY}}

---

## Final Status

{{FINAL_STATUS}}
```

## Error Handling

### Common Errors and Solutions

**Error**: "Context file not found"
- **Cause**: Trying to read context.md before initialization
- **Solution**: Call `initialize_context()` first

**Error**: "Agent section already exists"
- **Cause**: Attempting to append duplicate agent output
- **Solution**: Check if section exists before appending, or use update instead

**Error**: "Status table format invalid"
- **Cause**: Corrupted context.md structure
- **Solution**: Re-initialize context or manually fix table

**Error**: "Cannot write to context file"
- **Cause**: Permission issues or file locked
- **Solution**: Check file permissions, ensure no other process is writing

## Performance Considerations

- **File Size**: ~5-50KB depending on output size and iterations
- **Write Time**: <100ms per update (local filesystem)
- **Read Time**: <50ms for typical context.md
- **Memory Usage**: ~1-5MB for full context in memory

## Version

**Current Version**: 1.0.0
**Last Updated**: December 2024
**Compatibility**: Claude Code, Claude Apps (with Code Execution), API
