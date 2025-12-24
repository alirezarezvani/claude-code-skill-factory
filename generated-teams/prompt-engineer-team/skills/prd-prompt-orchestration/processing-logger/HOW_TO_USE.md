# How to Use Processing Logger

Hey Claude—I just added the "processing-logger" skill. Can you initialize a new processing context?

## What This Skill Does

Processing Logger maintains a shared `context.md` file that tracks the entire PRD → Prompt Sequence workflow across all agents (SARA, THOMAS, DONNA, RACHEL).

## Example Invocations

### Initialize Context
```
Hey Claude—I just added the "processing-logger" skill. Can you initialize a new context for "My Analytics Dashboard"?

```

### Log Agent Output
```
Hey Claude—I just added the "processing-logger" skill. Can you log SARA's PRD analysis to the context?

[Paste prd-parser output]
```

### Update Status
```
Hey Claude—I just added the "processing-logger" skill. Can you mark DONNA as complete?
```

### Log Iteration/Fix
```
Hey Claude—I just added the "processing-logger" skill. Can you log that DONNA fixed the prompts after RACHEL's feedback?
```

## Context.md Structure

The context.md file contains:
1. **Agent Status Table** - Shows which agents are complete/pending
2. **Agent Output Sections** - Each agent's output formatted as markdown
3. **Iteration History** - Records of fixes and re-validations
4. **Final Status** - Approval status and export location

## Agent Roles

| Agent Name | Role | Responsibility |
|------------|------|----------------|
| prd-parser | SARA | Extract requirements and priorities |
| component-analyzer | THOMAS | Design component architecture |
| prompt-generator | DONNA | Generate implementation prompts |
| validation-qa | RACHEL | Validate prompt quality |

## Status Markers

- **[PENDING]** - Agent hasn't started yet
- **[IN_PROGRESS]** - Agent is currently working
- **[COMPLETE]** - Agent finished successfully
- **[ISSUES]** - Agent finished with issues to address

## Usage Workflow

1. **Initialize**: `context.md init "Project Name"`
2. **Run SARA**: `context.md log prd-parser <output>`
3. **Run THOMAS**: `context.md log component-analyzer <output>`
4. **Run DONNA**: `context.md log prompt-generator <output>`
5. **Run RACHEL**: `context.md log validation-qa <output>`
6. **Handle Issues**: Log iterations as needed
7. **Finalize**: `context.md finalize APPROVED output/`

## Common Use Cases

**Starting a new project**: Initialize context with project name

**After each agent completes**: Log their output to track progress

**When validation fails**: Log iteration with fix details

**When processing is done**: Finalize with approval status

## Integration

This skill is used by all agents in the orchestration:
- Each agent writes to context.md when complete
- Status table shows current processing stage
- Iteration history tracks all fixes
- Final section records approval and export location

The context.md serves as the single source of truth for the entire workflow.
