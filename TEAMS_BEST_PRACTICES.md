# TEAMS_BEST_PRACTICES

Implementation guidelines and best practices for multi-agent orchestration systems.

---

## 🎯 CORE PRINCIPLES

### 1. Single Responsibility Principle (SRP)

**Goal**: Each agent has ONE clear purpose

✅ **DO**:
```
ANALYZER AGENT: Extract requirements only
- Parse documents
- Identify objectives
- Find constraints
- NOT: Design or validate
```

❌ **DON'T**:
```
UNIVERSAL AGENT: Does everything
- Analyze, design, generate, validate
- Overloaded with responsibilities
- Hard to test and maintain
```

**Why**: 
- Agents stay focused
- Easier to improve specific agents
- Better error isolation
- Simpler prompts

---

### 2. Clear Tool Access

**Goal**: Agents only get tools they need

✅ **DO**:
```yaml
---
name: analyzer-agent
tools:
  - Read       # Read documents
  - Analyze    # Extract info
  - Synthesize # Combine findings
# NO: Design, Execute, Delete
---
```

❌ **DON'T**:
```yaml
---
name: analyzer-agent
tools:
  - Read, Write, Edit, Delete
  - Execute, Create, Design, Analyze
  - Everything!
---
```

**Why**:
- Prevents unintended changes
- Increases security
- Clearer agent boundaries
- Reduces mistakes

---

### 3. Shared Context Pattern

**Goal**: All agents use ONE source of truth

✅ **DO**:
```markdown
# context.md (Shared by all agents)

## Analysis Results
- Requirements: [from SARA]
- Constraints: [from SARA]
- Priorities: [from SARA]

## Design Results
- Components: [from THOMAS]
- Dependencies: [from THOMAS]
- Models: [from THOMAS]

## Generation Results
- Prompts: [from DONNA]
- Specs: [from DONNA]
```

❌ **DON'T**:
```markdown
# agent1_context.md (SARA's data)
# agent2_context.md (THOMAS's data)
# agent3_context.md (DONNA's data)
# Multiple scattered files → inconsistent data
```

**Why**:
- Single source of truth
- No conflicting versions
- Easy audit trail
- Agents see each other's work

---

## 📋 AGENT DESIGN BEST PRACTICES

### System Prompt Quality

**DO**: Comprehensive, detailed system prompts (1500+ words)

```markdown
# ANALYZER AGENT System Prompt

## Role Definition
You are a requirements analysis expert specializing in...

## Core Responsibilities
1. Extract explicit requirements
2. Identify implicit needs
3. Analyze personas and use cases
4. Find constraints and risks
5. Prioritize based on business value

## Process (step-by-step)
1. Parse the input document
2. Extract each requirement as:
   - ID: REQ-XXX
   - Title: Clear name
   - Description: Full details
   - Priority: Critical/High/Medium
   - Constraint: Any limitations
3. Analyze relationships between requirements
4. Identify conflicts or overlaps

## Success Criteria
- All requirements extracted with context
- Relationships clearly documented
- Risks identified with mitigation
- Quality score ≥90%

## Output Format
Structured JSON with requirements,
analysis results, and confidence scores

## Edge Cases
- Handle incomplete documents
- Flag ambiguous requirements
- Identify missing information
- Suggest clarifications
```

**DON'T**: Generic one-liner prompts

```markdown
Analyze the requirements.
```

---

### Tool Specification

**DO**: List exact tools with clear justification

```yaml
---
name: architect-agent
tools:
  - Read        # Read requirements from context
  - Analyze     # Analyze complexity and relationships
  - Synthesize  # Combine insights into design
  - Create      # Generate architectural documents
---
```

**DON'T**: Ambiguous or incomplete tool lists

```yaml
---
name: architect-agent
tools:
  - Everything
  - All the tools
---
```

---

### Model Selection

**DO**: Match model to task complexity

```
ORCHESTRATOR (Coordinates complex workflow)
└─ Use: Opus (most capable)

SPECIALIST AGENTS (Focused tasks)
└─ Use: Sonnet (capable & efficient)

SIMPLE AGENTS (Straightforward work)
└─ Use: Haiku (efficient)
```

**DON'T**: Use Opus for everything

```
Wastes tokens and costs money
```

---

## 🛠️ SKILL DESIGN BEST PRACTICES

### Reusability First

**DO**: Design skills to work across teams

```markdown
# trend-analysis-skill.md

INPUTS:
- keywords: List[str]
- platforms: List[str]
- time_period: str

OUTPUTS:
- trends: List[Trend]
- volume_data: Dict[str, int]
- momentum: List[float]

This skill works for:
✓ Content creation teams
✓ Marketing teams
✓ Product teams
✓ Research teams
```

**DON'T**: Hardcode to specific team

```markdown
# content-team-trends.md

This is just for content teams.
Cannot be reused anywhere else.
```

---

### Type Safety

**DO**: Use type hints and validation

```python
def analyze_requirements(
    document: str,
    depth: int = 3,
    validate_schema: bool = True
) -> Dict[str, Any]:
    """
    Analyze requirements document.
    
    Args:
        document: Raw document text
        depth: Analysis depth (1-5)
        validate_schema: Validate output schema
        
    Returns:
        {
            "requirements": List[Requirement],
            "analysis": AnalysisResult,
            "confidence": float  # 0.0-1.0
        }
    
    Raises:
        ValueError: If document invalid
        SchemaError: If output schema violated
    """
    # Implementation
    pass
```

**DON'T**: Loose typing

```python
def analyze_requirements(doc):
    # No type hints
    # No documentation
    # Unclear inputs/outputs
    pass
```

---

### Error Handling

**DO**: Handle edge cases gracefully

```python
def extract_metrics(data: Dict) -> float:
    """Extract key metric from data."""
    try:
        if not data:
            raise ValueError("Empty data provided")
        
        if "metric" not in data:
            raise KeyError("Missing 'metric' field")
        
        value = float(data["metric"])
        
        if value < 0:
            raise ValueError("Metric cannot be negative")
        
        return value
        
    except ValueError as e:
        logger.error(f"Value error: {e}")
        raise
    except KeyError as e:
        logger.error(f"Missing field: {e}")
        raise
```

**DON'T**: Ignore edge cases

```python
def extract_metrics(data):
    value = float(data["metric"])  # Will crash
    return value
```

---

## 🔄 CONTEXT MANAGEMENT BEST PRACTICES

### Update Format

**DO**: Structured updates with timestamps

```markdown
# context.md

## Analysis Stage
**Status**: Complete  
**Timestamp**: 2025-12-24 10:30:00  
**Agent**: SARA_CHEN  

### Requirements Extracted
- REQ-001: [Details]
- REQ-002: [Details]

### Analysis Summary
- Total requirements: 15
- Critical: 3
- High: 7
- Medium: 5

### Quality Score
- Coverage: 100%
- Completeness: 95%
- Clarity: 90%
- Overall: 95%

### Next Stage
→ Architecture Design (THOMAS)

---

## Design Stage
**Status**: In Progress
**Timestamp**: [Current time]
**Agent**: THOMAS_JUNG

### Architecture
[Design details]
```

**DON'T**: Unstructured text dumps

```markdown
# context.md
The requirements are good. Now we need to design.
Maybe add some components. Will update later.
```

---

### Audit Trail

**DO**: Log all decisions and changes

```markdown
# Audit Trail

## Change Log

2025-12-24 10:30:00 | SARA | Added 3 requirements
  - REQ-012: User authentication
  - REQ-013: Data persistence
  - REQ-014: Error handling

2025-12-24 10:35:00 | SARA | Prioritized requirements
  - Moved REQ-001 to Critical
  - Grouped related requirements

2025-12-24 10:40:00 | THOMAS | Started architecture
  - Reading requirements
  - Designing component structure

## Decision Log

DECISION: Use microservices architecture
REASONING: Scalability requirements, team size, deployment targets
APPROVED_BY: DONNA (orchestrator)
DATE: 2025-12-24 10:45:00
```

**DON'T**: No audit trail

```markdown
# context.md
[Everything keeps changing with no history]
```

---

## ✅ QUALITY VALIDATION BEST PRACTICES

### Clear Criteria

**DO**: Specific, measurable validation criteria

```markdown
# Quality Validation Criteria

## Coverage (25%)
✓ All explicit requirements addressed
✓ All implicit needs identified
✓ All constraints documented
✓ All edge cases considered

SCORING:
- 100%: All criteria met
- 75%: Most criteria met, minor gaps
- 50%: Half criteria met
- 0%: Not evaluated

## Consistency (25%)
✓ No contradictions in requirements
✓ Unified terminology throughout
✓ Aligned with previous decisions
✓ Consistent detail level

## Executability (25%)
✓ Clear enough for developers
✓ All required details present
✓ No ambiguous descriptions
✓ Implementation path clear

## Clarity (25%)
✓ Easy to understand
✓ Good documentation
✓ Examples provided
✓ Well-structured
```

**DON'T**: Vague criteria

```markdown
# Quality Check
Is it good? Yes/No
```

---

### Threshold Setting

**DO**: Clear pass/fail thresholds

```markdown
QUALITY THRESHOLD: ≥90%

SCORE INTERPRETATION:
- 100%: Perfect, ready for export
- 90-99%: Ready with minor notes
- 80-89%: Needs improvements
- <80%: Reject, needs major work

ACTION BY SCORE:
≥90% → PASS → Export
<90% → FAIL → Flag issues → Improve → Retry
```

**DON'T**: Ambiguous thresholds

```markdown
QUALITY THRESHOLD: "Pretty good"
```

---

### Issue Categorization

**DO**: Clear severity levels with actions

```markdown
## Issues Found

### CRITICAL (Must fix)
- Missing core requirement
- Contradicting specifications
- Broken architecture

ACTION: Cannot proceed until fixed

### HIGH (Should fix)
- Incomplete requirement detail
- Minor contradictions
- Design gaps

ACTION: Fix before export

### MEDIUM (Nice to fix)
- Missing examples
- Clarity improvements
- Documentation enhancements

ACTION: Consider for next iteration

### LOW (For reference)
- Formatting suggestions
- Styling improvements
- Comment suggestions

ACTION: Optional improvements
```

**DON'T**: No categorization

```markdown
Issues:
- Issue 1
- Issue 2
- Issue 3
[No way to prioritize]
```

---

## 🔌 HOOK INTEGRATION BEST PRACTICES

### Hook Design

**DO**: Simple, focused hooks

```markdown
# workflow-state-hook.md

## Purpose
Track workflow stage transitions

## Trigger
When: Agent completes work
Event: stage_complete

## Handler
1. Log transition timestamp
2. Update context.md stage
3. Notify next agent
4. Record in audit trail

## Error Handling
If notification fails: Retry 3 times
If all retries fail: Escalate to orchestrator
```

**DON'T**: Complex, tangled hooks

```markdown
# mega-hook.md

Does everything for everyone.
So complex nobody understands it.
```

---

### Recovery Mechanisms

**DO**: Automatic recovery with manual override

```markdown
# error-recovery-hook.md

## Error Detected
Severity: HIGH
Agent: THOMAS_JUNG
Error: "Memory limit exceeded"

## Recovery Steps
1. Log error with context
2. Notify agent
3. Wait 30 seconds
4. Attempt recovery
5. If fails: Route to next agent
6. If persistent: Manual review needed

## Manual Override
Can orchestrator manually:
- Retry current agent
- Skip to next stage
- Escalate to senior agent
- Terminate workflow
```

---

## 🚀 DEPLOYMENT BEST PRACTICES

### Pre-Deployment Checklist

- [ ] All agents have valid YAML frontmatter
- [ ] All system prompts (1500+ words each)
- [ ] All skills have type hints
- [ ] All error cases handled
- [ ] Quality validation ≥90%
- [ ] Audit trail complete
- [ ] Documentation up to date
- [ ] Hooks tested
- [ ] Context schema validated
- [ ] Permission model set

---

### Platform-Specific

**Claude Desktop**:
- Copy agents/skills to ~/.claude/
- Restart Claude
- Test invocation

**Claude Code**:
- Place in .claude/ directory
- Auto-loads on startup
- Immediate availability

**Claude API**:
- Use /v1/agents endpoint
- Upload agent definitions
- Configure via API parameters

**v0/Lovable**:
- Import via skill interface
- Test in preview mode
- Deploy to production

---

## 📊 MONITORING BEST PRACTICES

### Key Metrics

```
WORKFLOW METRICS:
- Completion time (minutes)
- Agent success rate (%)
- Quality score (0-100%)
- Error frequency
- Retry attempts

QUALITY METRICS:
- Coverage score
- Consistency score
- Executability score
- Clarity score

PERFORMANCE METRICS:
- Tokens used
- Cost per workflow
- Agent runtime (each)
- Total runtime
```

### Alerting

```
ALERT THRESHOLDS:
- Quality < 90% → Escalate to QA
- Error rate > 5% → Investigate agent
- Workflow time > 2x average → Check performance
- Cost > budget → Review efficiency
```

---

## 🎓 TRAINING & HANDOFF

### Documentation for Teams

✅ **Include**:
- HOW_TO_USE.md with examples
- WORKFLOW_GUIDE with screenshots
- Architecture diagrams
- FAQ section
- Troubleshooting guide
- Contact for support

❌ **Don't Include**:
- Vague instructions
- Missing examples
- Outdated information
- No troubleshooting help

---

## ✨ EXCELLENCE CHECKLIST

- ✅ Every agent has focused responsibility
- ✅ Tool access restricted appropriately
- ✅ System prompts comprehensive (1500+ words)
- ✅ Skills reusable and type-safe
- ✅ Error handling complete
- ✅ Context management structured
- ✅ Audit trail complete
- ✅ Quality validation clear
- ✅ Hooks well-integrated
- ✅ Documentation excellent
- ✅ Deployment tested
- ✅ Monitoring in place
- ✅ Team trained
- ✅ Handoff documented

---

**Version**: 1.0.0  
**Status**: Production-Ready ✅  
**Last Updated**: December 24, 2025
