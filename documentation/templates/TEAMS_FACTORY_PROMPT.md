# TEAMS_FACTORY_PROMPT

Complete template for generating multi-agent orchestration systems.

---

## 📖 OVERVIEW

The Teams Factory Prompt enables you to generate production-ready multi-agent orchestration systems. Instead of manually creating agents, skills, and hooks, provide your requirements and get a complete system with:

- **4+ Specialized Agents** with focused responsibilities
- **6+ Reusable Skills** composable across teams
- **7+ Automation Hooks** for workflow management
- **Quality Validation Gates** (≥90% approval required)
- **Complete Documentation** and deployment guides

### What Are Team Orchestrations?

Team orchestrations are multi-agent systems where:

1. **Agents collaborate** on complex workflows
2. **Shared context** (blackboard pattern) coordinates work
3. **Quality gates** validate output before progression
4. **Skills are reusable** across different teams
5. **Complete audit trail** tracks all decisions

### Key Concepts

**Agents**: Specialized AI assistants
- One clear responsibility
- Specific tool access
- Focused expertise domain
- Detailed system prompts

**Skills**: Reusable capabilities
- Multi-file when needed
- Type-safe operations
- Composable across teams
- Sample data included

**Hooks**: Automation triggers
- Workflow state transitions
- Error recovery
- Notification sending
- Telemetry collection

**Context**: Shared knowledge
- Single source of truth (context.md)
- All agents read/write access
- Timestamped updates
- Complete audit log

---

## 🏗️ ARCHITECTURE PATTERNS

### Orchestrator Pattern

```
        MASTER AGENT
      (Orchestrator)
         /  |  |  \
        /   |  |   \
    AGENT  AGENT  AGENT  AGENT
    (Analyzer) (Architect) (Validator) (etc.)
```

**Master Agent** orchestrates workflow:
- Receives input
- Delegates to specialists
- Validates intermediate outputs
- Generates final exports

### Blackboard Pattern

```
              CONTEXT.MD
            (Shared State)
             /  |  |  \
            /   |  |   \
        AGENT1 AGENT2 AGENT3 AGENT4
       (Read/Write access to shared context)
```

All agents can:
- Read shared context
- Perform specialized work
- Update context with results
- Log changes

### Quality Gate Pattern

```
WORK → VALIDATION → ✓ PASS (≥90%) → NEXT STAGE
                ↓
              ✗ FAIL
                ↓
          FIX ISSUES
                ↓
            RE-VALIDATE
```

No progression without meeting quality threshold.

### Error Recovery Pattern

```
ERROR DETECTED
      ↓
CATEGORIZE (Critical/High/Medium)
      ↓
ROUTE TO RESPONSIBLE AGENT
      ↓
ATTEMPT FIX
      ↓
RE-VALIDATE
      ↓
LOG & CONTINUE
```

Automatic recovery prevents workflow failure.

---

## 🎯 TEMPLATE VARIABLES

Fill in these variables before generating your team:

### Basic Information

```
TEAM_NAME: [Your team name]
Example: "Content Creation Team", "Code Review Team", "Sales Proposal Team"

TEAM_PURPOSE: [What this team does in 2-3 sentences]
Example: "Analyzes market trends, designs content strategy, generates 
optimized articles with quality validation"

BUSINESS_DOMAIN: [Your industry/business type]
Example: "SaaS", "E-commerce", "Financial Services", "Healthcare", etc.

DEPLOYMENT_TARGET: [Where team will be used]
Example: "Claude Code", "Claude Desktop", "Custom API", "v0/Lovable", etc.
```

### Agent Specifications

```
AGENT_ROLES: [List 3-4 specialist agents needed]

Format:
1. [Agent Name] - [Expertise Domain]
   Role: [Specific responsibility]
   Tools needed: [List of tools]
   Expertise level: [expert/intermediate/assistant]

Example:
1. Content Researcher - Market Intelligence
   Role: Analyze trends across platforms
   Tools: Web search, data analysis, trend detection
   Expertise: Expert

2. Content Strategist - Strategy Development
   Role: Design content pillars and messaging
   Tools: Strategy frameworks, data synthesis
   Expertise: Expert

3. Content Writer - Content Creation
   Role: Write SEO-optimized articles
   Tools: Writing assistance, formatting
   Expertise: Intermediate

4. Quality Editor - Quality Assurance
   Role: Validate content against standards
   Tools: Quality scoring, consistency checking
   Expertise: Expert
```

### Skills Definition

```
SKILLS_NEEDED: [List core reusable capabilities]

Format:
- [Skill Name]: [Purpose and inputs/outputs]

Example:
- Trend Analysis: Identify trending topics across platforms
  Input: Time period, platforms, keywords
  Output: Ranked trends with volume/interest metrics

- Intent Analysis: Understand user search intent
  Input: Keywords, search volume
  Output: Intent classification + content angles

- Outline Generation: Create SEO-optimized article outline
  Input: Topic, target keywords, content gaps
  Output: Hierarchical outline with word counts

- Quality Scoring: Validate content against criteria
  Input: Content, guidelines, standards
  Output: Score (0-100%) + improvement suggestions
```

### Quality & Validation

```
QUALITY_THRESHOLD: [Minimum approval percentage]
Example: "≥90%", "≥85%", etc.
Default: ≥90%

QUALITY_CRITERIA: [What gets validated]

Example:
- Coverage: All requirements addressed? (25%)
- Consistency: Everything aligned? (25%)
- Executability: Can users apply it? (25%)
- Clarity: Well-understood? (25%)
```

### Advanced Configuration

```
CONTEXT_TYPE: [Type of shared context needed]
Example: "markdown", "json", "structured", etc.
Default: markdown (context.md)

ERROR_HANDLING: [How to handle failures]
Example: "Auto-retry", "Manual review", "Route to specialist", etc.

LOGGING_LEVEL: [How much detail to log]
Example: "Verbose", "Standard", "Minimal"
Default: Standard

ASYNC_SUPPORT: [Enable async operations?]
Example: "Yes", "No"
Default: "Yes"
```

---

## 📋 HOW TO USE THIS TEMPLATE

### Step 1: Fill in Your Variables

Copy the template below and fill in all sections with your team details.

### Step 2: Paste Into Claude

Copy the entire completed template and paste into Claude (Claude.ai, Claude Code, or API).

### Step 3: Generate Your Team

Claude will create:
- Complete agent .md files with YAML frontmatter
- Reusable skill definitions
- Automation hook specifications
- Quality validation configuration
- Deployment documentation
- Sample data and examples

### Step 4: Deploy

```bash
# Install agents
cp generated-teams/[your-team]/agents/*.md ~/.claude/agents/

# Deploy skills
cp generated-teams/[your-team]/skills/*.md ~/.claude/skills/

# Configure hooks
cp generated-teams/[your-team]/hooks/*.md ~/.claude/hooks/
```

---

## ✅ GENERATION CHECKLIST

Your generated team will include:

- ✅ 4+ agents with complete YAML frontmatter
- ✅ 6+ reusable skills with Python when needed
- ✅ 7+ automation hooks for workflow management
- ✅ context.md template with schema
- ✅ HOW_TO_USE.md with examples
- ✅ Deployment guides for all platforms
- ✅ Quality validation specifications
- ✅ Sample workflows and test data
- ✅ Complete audit trail setup
- ✅ Error recovery procedures

---

## 🎓 BEST PRACTICES

### When Designing Agents

✅ **DO**:
- Give each agent ONE clear responsibility
- Specify exact tools they need
- Write detailed system prompts (1500+ words)
- Define success criteria

❌ **DON'T**:
- Mix multiple responsibilities
- Give all tools to all agents
- Use generic prompts
- Skip error handling

### When Creating Skills

✅ **DO**:
- Make skills reusable across teams
- Include type annotations
- Handle edge cases
- Provide examples

❌ **DON'T**:
- Tightly couple to specific agent
- Skip error handling
- Assume perfect input
- Forget documentation

### When Setting Up Hooks

✅ **DO**:
- Automate repetitive tasks
- Handle errors gracefully
- Log all state changes
- Enable manual override

❌ **DON'T**:
- Automate everything
- Swallow errors silently
- Lose decision history
- Remove human control

### When Validating Quality

✅ **DO**:
- Set clear thresholds (≥90%)
- Validate before progression
- Categorize issues (Critical/High/Medium)
- Show improvement path

❌ **DON'T**:
- Accept low quality
- Skip validation
- Use vague criteria
- Provide no remediation

---

## 🚀 EXAMPLE TEAMS

### Example 1: Content Creation Team

```
TEAM_NAME: Content Creation Team
TEAM_PURPOSE: Analyzes trends, designs strategy, generates articles
BUSINESS_DOMAIN: SaaS/Marketing
DEPLOYMENT_TARGET: Claude Code

AGENT_ROLES:
1. Trend Researcher - Market Intelligence
   Role: Analyze trends across 10+ platforms
   Tools: Web search, data analysis
   
2. Content Strategist - Strategy Design
   Role: Design content pillars and angles
   Tools: Strategy frameworks, synthesis
   
3. Article Writer - Content Creation
   Role: Write SEO-optimized articles
   Tools: Writing, formatting, research
   
4. Quality Editor - QA/Validation
   Role: Validate against brand standards
   Tools: Quality scoring, consistency check

SKILLS_NEEDED:
- Trend Analysis: Identify trending topics
- Intent Analysis: Understand search intent
- Outline Generation: Create article outlines
- Quality Scoring: Validate content
```

### Example 2: Code Review Team

```
TEAM_NAME: Code Review Team
TEAM_PURPOSE: Reviews PRs, suggests improvements, validates quality
BUSINESS_DOMAIN: Software Engineering
DEPLOYMENT_TARGET: GitHub integration

AGENT_ROLES:
1. Code Analyzer - Code Quality
   Role: Analyze code patterns and issues
   Tools: Code parsing, linting
   
2. Architecture Reviewer - Design Review
   Role: Review architectural decisions
   Tools: Design patterns, architecture analysis
   
3. Security Expert - Security Review
   Role: Identify security concerns
   Tools: Security scanning, threat analysis
   
4. Product Manager - Feature Review
   Role: Validate feature completeness
   Tools: Requirements tracking, scope analysis
```

### Example 3: Sales Proposal Team

```
TEAM_NAME: Sales Proposal Team
TEAM_PURPOSE: Creates tailored proposals from RFPs
BUSINESS_DOMAIN: B2B Sales
DEPLOYMENT_TARGET: Claude Desktop

AGENT_ROLES:
1. RFP Analyzer - Requirements Analysis
   Role: Extract requirements from RFP
   Tools: Document parsing, extraction
   
2. Solution Architect - Solution Design
   Role: Design solution to meet requirements
   Tools: Architecture templates, technical specs
   
3. Proposal Writer - Content Creation
   Role: Write compelling proposal
   Tools: Writing, formatting, templates
   
4. Pricing Specialist - Commercial Terms
   Role: Calculate pricing and terms
   Tools: Pricing templates, margin calculation
```

---

## 🔧 ADVANCED FEATURES

### Custom Context Schema

Define what shared context tracks:

```
CONTEXT_SCHEMA:
  stage: [current workflow stage]
  agents_completed: [list of completed agents]
  quality_scores: [validation results]
  errors_encountered: [any issues]
  decisions_made: [key decisions]
  audit_trail: [timestamped log]
```

### Error Routing

Define how errors get resolved:

```
ERROR_ROUTING:
  CRITICAL:
    - Route to: Senior agent
    - Retry: 1 time
    - Escalate: After 1 retry
    
  HIGH:
    - Route to: Specialist
    - Retry: 2 times
    - Escalate: After 2 retries
    
  MEDIUM:
    - Route to: Any agent
    - Retry: 3 times
    - Continue: After final retry
```

### Webhook Integration

Send notifications and updates:

```
WEBHOOKS:
  - ON_START: Send start notification
  - ON_AGENT_COMPLETE: Log completion
  - ON_VALIDATION_PASS: Notify stakeholders
  - ON_VALIDATION_FAIL: Alert team
  - ON_COMPLETE: Send final report
```

---

## 📚 ADDITIONAL RESOURCES

- **TEAMS_ARCHITECTURE.md** - Design patterns and topology
- **TEAMS_BEST_PRACTICES.md** - Implementation guidelines
- **TEAMS_EXAMPLES.md** - 5+ complete team examples
- **Reference Implementation** - DONNA PAULSEN team (production-ready)

---

## ✨ READY TO GENERATE YOUR TEAM?

Scroll down to **TEMPLATE START** and fill in your details, then paste the entire prompt into Claude.

---

# ⬇️ TEMPLATE START

Copy everything from here ↓ and fill in your details:

---

## === FILL IN YOUR DETAILS BELOW ===

### TEAM INFORMATION

```
TEAM_NAME: [YOUR TEAM NAME HERE]

TEAM_PURPOSE: [What this team does - 2-3 sentences]

BUSINESS_DOMAIN: [Your industry/business type]

DEPLOYMENT_TARGET: [Claude Code, Claude Desktop, Custom API, v0/Lovable, etc.]
```

### AGENT SPECIFICATIONS

```
AGENT_ROLES: [Define 3-4 specialist agents]

1. [Agent Name] - [Domain]
   Role: [Specific responsibility]
   Tools needed: [List tools]
   Expertise: [expert/intermediate/assistant]

2. [Agent Name] - [Domain]
   Role: [Specific responsibility]
   Tools needed: [List tools]
   Expertise: [expert/intermediate/assistant]

3. [Agent Name] - [Domain]
   Role: [Specific responsibility]
   Tools needed: [List tools]
   Expertise: [expert/intermediate/assistant]

4. [Agent Name] - [Domain]
   Role: [Specific responsibility]
   Tools needed: [List tools]
   Expertise: [expert/intermediate/assistant]
```

### SKILLS REQUIRED

```
SKILLS_NEEDED:

- [Skill Name]: [Purpose and I/O]
  Input: [What goes in]
  Output: [What comes out]

- [Skill Name]: [Purpose and I/O]
  Input: [What goes in]
  Output: [What comes out]

- [Skill Name]: [Purpose and I/O]
  Input: [What goes in]
  Output: [What comes out]

- [Skill Name]: [Purpose and I/O]
  Input: [What goes in]
  Output: [What comes out]
```

### QUALITY & VALIDATION

```
QUALITY_THRESHOLD: [≥90%, ≥85%, etc.]

QUALITY_CRITERIA:
- [Criterion]: [Weight %]
- [Criterion]: [Weight %]
- [Criterion]: [Weight %]
- [Criterion]: [Weight %]
```

### ADVANCED CONFIGURATION

```
CONTEXT_TYPE: markdown

ERROR_HANDLING: Auto-retry with escalation

LOGGING_LEVEL: Standard

ASYNC_SUPPORT: Yes
```

---

## === END OF TEMPLATE ===

**After filling in above:**
1. Copy the entire prompt (from "TEMPLATE START" to "END OF TEMPLATE")
2. Paste into Claude
3. Get your complete team system!

---

**Version**: 1.0.0  
**Created**: December 24, 2025  
**Status**: Production-Ready ✅
