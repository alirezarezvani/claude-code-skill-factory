# TEAMS_ARCHITECTURE

Complete architecture guide for multi-agent orchestration systems.

---

## 📐 SYSTEM ARCHITECTURE OVERVIEW

### High-Level Topology

```
┌─────────────────────────────────────────────────────────┐
│                    INPUT LAYER                          │
│             (PRD, RFQ, Brief, Requirements)             │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│              ORCHESTRATION LAYER                        │
│           (Master Agent Orchestrator)                   │
│  - Routes work to agents                                │
│  - Manages workflow state                               │
│  - Coordinates quality gates                            │
└──────────────────┬──────────────────────────────────────┘
                   │
      ┌────────────┼────────────┐
      │            │            │
┌─────▼────┐ ┌────▼────┐ ┌────▼────┐
│  AGENT 1  │ │ AGENT 2 │ │ AGENT 3 │
│(Analyzer) │ │(Architect)│(Validator)
└─────┬────┘ └────┬────┘ └────┬────┘
      │            │            │
      └────────────┼────────────┘
                   │
      ┌────────────▼────────────┐
      │   SHARED CONTEXT        │
      │    (context.md)         │
      │                         │
      │ - Workflow state        │
      │ - Agent outputs        │
      │ - Quality scores       │
      │ - Audit trail          │
      └────────────┬────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│              SKILLS LAYER                               │
│     (Reusable, Composable Capabilities)                 │
│                                                          │
│  - Analysis Skills    - Generation Skills               │
│  - Design Skills      - Validation Skills               │
│  - Formatting Skills  - Automation Skills               │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│              HOOKS LAYER                                │
│     (Event Handlers, Automation, Recovery)              │
│                                                          │
│  - State transitions    - Error routing                 │
│  - Notifications        - Telemetry                     │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│               OUTPUT LAYER                              │
│  (Exports: Prompts, Specs, Guides, Code, Formats)      │
└─────────────────────────────────────────────────────────┘
```

---

## 🔄 WORKFLOW STATE MACHINE

```
    ┌─────────────┐
    │   INIT      │◄────┐
    └──────┬──────┘     │
           │            │
    ┌──────▼──────┐     │
    │ ANALYSIS    │     │
    │(SARA agent) │     │
    └──────┬──────┘     │
           │            │
    ┌──────▼──────┐     │
    │ DESIGN      │     │
    │(THOMAS)     │     │
    └──────┬──────┘     │
           │            │
    ┌──────▼──────┐     │
    │ GENERATION  │     │
    │(DONNA)      │     │
    └──────┬──────┘     │
           │            │
    ┌──────▼──────────────┐
    │ VALIDATION          │
    │ (RACHEL)            │
    │ ≥90% quality?       │
    └──────┬──────┬───────┘
           │      │
        YES│      │NO
           │      │
    ┌──────▼──┐   │
    │ EXPORT  │   │
    └──────┬──┘   │
           │      │
    ┌──────▼──┐   │
    │COMPLETE │   │
    └─────────┘   │
                  │
         ┌────────▼────────────┐
         │ ISSUE FLAGGING      │
         │ Category issues     │
         │ Route to agent      │
         │ Attempt fix         │
         └────────┬────────────┘
                  │
                  └──────────►(back to INIT)
```

---

## 🎯 AGENT RESPONSIBILITY MAP

### Core Agent Roles

```
┌──────────────────────────────────────────────────────────┐
│                  ORCHESTRATOR AGENT                       │
│              (Master coordination)                        │
│                                                           │
│ RESPONSIBILITIES:                                        │
│ • Receive input (PRD, RFQ, brief)                       │
│ • Delegate to specialized agents                         │
│ • Manage workflow progression                            │
│ • Quality gate validation                                │
│ • Export generation                                      │
│ • Error routing                                          │
│                                                           │
│ TOOLS: All (coordination role)                           │
│ MODEL: Opus (most capable)                               │
└──────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────┐
│              ANALYZER AGENT                               │
│        (Deep requirements extraction)                     │
│                                                           │
│ RESPONSIBILITIES:                                        │
│ • Parse requirements document                            │
│ • Extract key objectives                                 │
│ • Identify stakeholders/personas                         │
│ • Find constraints & risks                               │
│ • Analyze priorities                                     │
│                                                           │
│ TOOLS: Read, Analyze, Synthesize                         │
│ MODEL: Sonnet (specialized)                              │
└──────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────┐
│             ARCHITECT AGENT                               │
│        (Component & workflow design)                      │
│                                                           │
│ RESPONSIBILITIES:                                        │
│ • Design component architecture                          │
│ • Map dependencies                                       │
│ • Plan implementation sequence                           │
│ • Define data models                                     │
│ • Create system design                                   │
│                                                           │
│ TOOLS: Design, Synthesize, Create                        │
│ MODEL: Sonnet (specialized)                              │
└──────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────┐
│            VALIDATOR AGENT                                │
│           (Quality & consistency)                         │
│                                                           │
│ RESPONSIBILITIES:                                        │
│ • Verify requirement coverage                            │
│ • Check consistency                                      │
│ • Assess executability                                   │
│ • Score quality (0-100%)                                 │
│ • Identify issues                                        │
│ • Approve/reject work                                    │
│                                                           │
│ TOOLS: Analyze, Evaluate, Validate                       │
│ MODEL: Sonnet (specialized)                              │
└──────────────────────────────────────────────────────────┘
```

---

## 📊 DATA FLOW ARCHITECTURE

### Context Flow

```
INPUT
  ├─ PRD/RFQ/Brief
  └─ Requirements

    ↓

ANALYSIS STAGE
  ├─ Extract requirements
  ├─ Identify constraints
  ├─ Find priorities
  └─ Write to context.md

    ↓

CONTEXT.MD
  ├─ Requirements summary
  ├─ Personas identified
  ├─ Key constraints
  └─ Priority ranking

    ↓

DESIGN STAGE
  ├─ Read requirements
  ├─ Design architecture
  ├─ Plan dependencies
  └─ Update context.md

    ↓

CONTEXT.MD
  ├─ Component map
  ├─ Data models
  ├─ Workflow sequence
  └─ Integration points

    ↓

GENERATION STAGE
  ├─ Read full context
  ├─ Generate deliverables
  ├─ Create prompts/specs
  └─ Update context.md

    ↓

VALIDATION STAGE
  ├─ Read all outputs
  ├─ Score quality
  ├─ Flag issues
  └─ Approve/reject

    ↓

EXPORT STAGE
  ├─ Generate outputs
  ├─ Format for platforms
  ├─ Create deployment guide
  └─ Package deliverables
```

---

## 🎁 COMPONENT ARCHITECTURE

### Team System Structure

```
Team System
│
├── Agents/
│   ├── orchestrator-agent.md
│   ├── analyzer-agent.md
│   ├── architect-agent.md
│   ├── validator-agent.md
│   └── [custom agents...]
│
├── Skills/
│   ├── analysis-skill.md
│   ├── design-skill.md
│   ├── generation-skill.md
│   ├── validation-skill.md
│   ├── export-skill.md
│   └── [custom skills...]
│
├── Hooks/
│   ├── workflow-state-hook.md
│   ├── error-routing-hook.md
│   ├── notification-hook.md
│   ├── telemetry-hook.md
│   └── [custom hooks...]
│
├── Prompts/
│   ├── context-schema.md
│   ├── system-prompt-orchestrator.md
│   ├── system-prompt-analyzer.md
│   ├── system-prompt-architect.md
│   └── system-prompt-validator.md
│
├── Metadata/
│   ├── team-manifest.json
│   ├── component-map.json
│   └── deployment-config.json
│
└── Documentation/
    ├── HOW_TO_USE.md
    ├── WORKFLOW_GUIDE.md
    └── DEPLOYMENT_GUIDE.md
```

---

## 🔀 INTERACTION PATTERNS

### Agent-to-Agent Communication

```
ORCHESTRATOR
    │ (Delegate analysis)
    └─► ANALYZER
        │ (Update context)
        └─► CONTEXT.MD
            │
            ├─► ARCHITECT (read context)
            │       │ (Design system)
            │       └─► CONTEXT.MD
            │           │
            │           └─► ORCHESTRATOR (read updates)
            │
            └─► ORCHESTRATOR (read analysis)
                    │ (Generate exports)
                    └─► CONTEXT.MD
                        │
                        └─► VALIDATOR (read all outputs)
                                │
                                ├─ Quality ≥90%?
                                │   └─► EXPORT
                                │
                                └─ Quality <90%?
                                    └─► Route to fix
```

### Skill Integration

```
Agent performs work
    │
    ├─ Call Analysis Skill
    │   └─ Extract requirements
    │
    ├─ Call Design Skill
    │   └─ Create architecture
    │
    ├─ Call Generation Skill
    │   └─ Generate prompts/specs
    │
    ├─ Call Validation Skill
    │   └─ Score quality
    │
    └─ Call Export Skill
        └─ Format for deployment
```

---

## 🔔 HOOK SYSTEM ARCHITECTURE

### Hook Types & Triggers

```
STATE TRANSITION HOOKS
├─ ON_ANALYSIS_START
├─ ON_ANALYSIS_COMPLETE
├─ ON_DESIGN_START
├─ ON_DESIGN_COMPLETE
├─ ON_GENERATION_START
├─ ON_GENERATION_COMPLETE
├─ ON_VALIDATION_START
└─ ON_VALIDATION_COMPLETE

ERROR HANDLING HOOKS
├─ ON_ERROR_DETECTED
├─ ON_CRITICAL_ERROR
├─ ON_RECOVERABLE_ERROR
└─ ON_AGENT_FAILURE

NOTIFICATION HOOKS
├─ ON_WORKFLOW_START
├─ ON_STAGE_COMPLETE
├─ ON_VALIDATION_PASS
├─ ON_VALIDATION_FAIL
└─ ON_WORKFLOW_COMPLETE

TELEMETRY HOOKS
├─ ON_METRIC_COLLECTED
├─ ON_PERFORMANCE_ALERT
├─ ON_QUALITY_SCORE_UPDATE
└─ ON_AUDIT_LOG_ENTRY
```

---

## 📈 QUALITY VALIDATION ARCHITECTURE

### 4-Layer Validation

```
LAYER 1: COVERAGE (25%)
├─ All requirements addressed?
├─ No gaps in specification?
└─ Complete scope coverage?

    ↓

LAYER 2: CONSISTENCY (25%)
├─ Everything aligned?
├─ No contradictions?
└─ Terminology consistent?

    ↓

LAYER 3: EXECUTABILITY (25%)
├─ Can developers use it?
├─ Clear enough to implement?
└─ All details present?

    ↓

LAYER 4: CLARITY (25%)
├─ Easy to understand?
├─ Well-documented?
└─ Examples provided?

    ↓

FINAL SCORE = (L1 + L2 + L3 + L4) / 4

THRESHOLD: ≥90% to PASS
           <90% to FLAG ISSUES
```

---

## 🚀 DEPLOYMENT ARCHITECTURE

### Platform-Specific Deployment

```
AGENTS
├─ Claude Desktop
│  └─ Copy to ~/.claude/agents/
│
├─ Claude Code
│  └─ Already available
│
├─ Claude API
│  └─ Use /v1/agents endpoint
│
└─ v0/Lovable
   └─ Import via skill interface

SKILLS
├─ Claude Desktop
│  └─ Copy to ~/.claude/skills/
│
├─ Claude Code
│  └─ Already available
│
├─ Claude API
│  └─ Use /v1/skills endpoint
│
└─ Custom
   └─ API integration

CONTEXT
├─ Local file system
│  └─ context.md in project
│
├─ Cloud storage
│  └─ S3/GCS/Azure Blob
│
└─ Database
   └─ PostgreSQL/MongoDB
```

---

## 🔐 SECURITY & AUDIT

### Audit Trail Architecture

```
Every action logged to context.md:

TIMESTAMP: 2025-12-24 10:30:00
AGENT: SARA_CHEN
ACTION: Updated requirements analysis
CHANGES:
  - Added 5 new requirements
  - Identified 3 constraints
  - Prioritized objectives
QUALITY_BEFORE: N/A
QUALITY_AFTER: In progress
STATUS: Complete
NEXT_STAGE: Architecture design
```

### Access Control

```
Agent Permissions
├─ Orchestrator: All tools
├─ Analyzer: Read, Analyze, Synthesize
├─ Architect: Design, Synthesize, Create
└─ Validator: Analyze, Evaluate, Validate

Context Access
├─ All agents: Read
├─ All agents: Write (own sections)
└─ All agents: Cannot delete
```

---

## 🎨 EXTENSION POINTS

### Adding Custom Agents

```
1. Define in AGENT_ROLES
2. Create agent .md file
3. Add system prompt
4. Define tool access
5. Add to orchestrator delegation
6. Create related skills
7. Define hooks for new agent
```

### Adding Custom Skills

```
1. Define in SKILLS_NEEDED
2. Create skill .md file
3. Create Python implementation if needed
4. Add type annotations
5. Include error handling
6. Provide sample data
7. Document invocation
```

### Adding Custom Hooks

```
1. Define trigger event
2. Create hook .md file
3. Define handler logic
4. Add error recovery
5. Log all actions
6. Test integration
7. Document behavior
```

---

## 📋 ARCHITECTURE CHECKLIST

✅ Orchestrator coordinates workflow  
✅ Each agent has focused responsibility  
✅ Shared context enables coordination  
✅ Skills are reusable  
✅ Hooks automate workflow  
✅ Quality gates validate output  
✅ Error recovery handles failures  
✅ Audit trail logs all decisions  
✅ Platform-agnostic design  
✅ Extensible architecture  

---

**Version**: 1.0.0  
**Status**: Production-Ready ✅  
**Last Updated**: December 24, 2025
