# TEAMS_EXAMPLES

Complete examples of multi-agent teams across different domains and use cases.

---

## 📚 EXAMPLE LIBRARY

This guide provides 5+ complete team examples that you can use as templates for your own teams.

---

# EXAMPLE 1: CONTENT CREATION TEAM

**Purpose**: Analyze trends → Design content strategy → Generate articles  
**Use Case**: Marketing teams, content creators, publishers  
**Output**: SEO-optimized articles with quality validation  

## Team Overview

```
Input: Topic + Keywords + Target Audience
    ↓
[Trend Researcher] → Analyze 10+ platforms for trends
    ↓ (Context update)
[Content Strategist] → Design content pillars & angles
    ↓ (Context update)
[Article Writer] → Write SEO-optimized article
    ↓ (Context update)
[Quality Editor] → Validate against brand standards
    ↓
Output: Complete article ready for publishing
```

## TEAMS_FACTORY_PROMPT Configuration

```
=== CONTENT CREATION TEAM ===

TEAM_NAME: Content Creation Team
TEAM_PURPOSE: Analyzes market trends, designs content strategy, 
and generates SEO-optimized articles with quality validation

BUSINESS_DOMAIN: SaaS / Content Marketing
DEPLOYMENT_TARGET: Claude Code + v0/Lovable

AGENT_ROLES:

1. Trend Researcher - Market Intelligence
   Role: Analyze trends across platforms (Google, Reddit, YouTube, Medium, X, LinkedIn)
   Tools: Read, Analyze, Synthesize, Web Search
   Expertise: Expert
   
2. Content Strategist - Strategy Development
   Role: Design content pillars, messaging angles, keyword targeting
   Tools: Analyze, Synthesize, Create, Framework Design
   Expertise: Expert
   
3. Article Writer - Content Creation
   Role: Write SEO-optimized articles with proper structure
   Tools: Create, Write, Synthesize, Format
   Expertise: Intermediate
   
4. Quality Editor - Quality Assurance
   Role: Validate content against brand standards, tone, SEO
   Tools: Analyze, Evaluate, Validate, Synthesize
   Expertise: Expert

SKILLS_NEEDED:

- Trend Analysis: Identify trending topics with volume/momentum
  Input: Keywords, platforms, time period
  Output: Top 10 trends ranked, competition analysis
  
- Intent Analysis: Classify search intent and content gaps
  Input: Keywords, search volume, existing content
  Output: Intent type + content gap opportunities
  
- Outline Generation: Create SEO article structure
  Input: Topic, target keywords, word count
  Output: H1-H3 hierarchy with estimated word counts
  
- Article Generation: Write full article with SEO
  Input: Outline, keywords, brand guidelines
  Output: Complete article with internal links
  
- Quality Scoring: Validate article quality
  Input: Article, guidelines, SEO checklist
  Output: Quality score (0-100%) + suggestions

QUALITY_THRESHOLD: ≥90%

QUALITY_CRITERIA:
- Coverage: All outline points addressed (25%)
- SEO Optimization: Keywords placed naturally (25%)
- Readability: Clear structure, good flow (25%)
- Brand Alignment: Matches tone and guidelines (25%)
```

## Sample Workflow

### Input
```
Topic: "How to Build AI Agents"
Keywords: ["AI agents", "Claude", "multi-agent systems", "agent orchestration"]
Target Audience: Technical founders and CTOs
Word Count: 2500 words
```

### Stage 1: Trend Research
```
RESEARCHER OUTPUT:
Trends Identified:
1. Multi-agent systems (Search volume: 8.5K/month, Growth: +45%)
2. Agent orchestration patterns (Volume: 3.2K/month, Growth: +120%)
3. Custom AI assistants (Volume: 12K/month, Growth: +30%)
4. Prompt engineering (Volume: 45K/month, Mature)
5. RAG systems (Volume: 6.5K/month, Growth: +85%)

Competition Analysis:
- 127 articles ranking for "AI agents"
- Most focus on theoretical aspects
- Gap: Practical implementation guides
- Opportunity: Step-by-step builder approach

Quality Score: 92%
```

### Stage 2: Content Strategy
```
STRATEGIST OUTPUT:
Content Pillars:
1. What Are AI Agents? (SEO: High, Difficulty: Easy)
2. Types of Agent Architectures (SEO: Medium, Difficulty: Medium)
3. Building Your First Agent (SEO: High, Difficulty: Medium)
4. Real-World Examples (SEO: Low, Difficulty: Hard)
5. Best Practices & Tips (SEO: Medium, Difficulty: Easy)

Target Keywords:
- Primary: "How to build AI agents" (8.5K monthly, CPC: $2.15)
- Secondary: "Multi-agent systems" (3.2K monthly, CPC: $1.80)
- Long-tail: "AI agent orchestration tutorial" (200 monthly, CPC: $3.50)

Content Angle: Practical, beginner-friendly, step-by-step guide
Tone: Informative, encouraging, technical but accessible
CTA: Download template + join webinar

Quality Score: 89%
→ Needs: Better keyword integration strategy
→ Fix: Add 3 more secondary keywords
```

### Stage 3: Article Writing
```
WRITER OUTPUT:
Article Structure:
- Intro: 150 words (problem + solution)
- Section 1: What Are AI Agents? (350 words)
- Section 2: How They Work (400 words)
- Section 3: Building Your First Agent (800 words)
- Section 4: Advanced Patterns (600 words)
- Section 5: Best Practices (300 words)
- Conclusion: 100 words (summary + CTA)
Total: 2700 words

SEO Elements:
✓ H1: "How to Build AI Agents: Complete Guide"
✓ Keywords in intro (within first 100 words)
✓ Natural keyword distribution (3-4% density)
✓ Internal links to 5 related articles
✓ Meta description: 155 characters, CTR-optimized

Quality Score: 91%
```

### Stage 4: Quality Validation
```
EDITOR OUTPUT:
Quality Validation:
✓ Coverage (25%): All outline points covered = 25/25
✓ SEO Optimization (25%): Keywords well-placed = 24/25
✓ Readability (25%): Clear structure, good flow = 23/25
✓ Brand Alignment (25%): Matches guidelines = 25/25

OVERALL QUALITY: 97% ✅ PASS

Final Checks:
✓ Spell check: No errors
✓ Grammar: Professional
✓ Formatting: Proper headings
✓ Links: All working
✓ Images: Properly sized

Status: APPROVED FOR PUBLISHING
```

### Output
```
Final Deliverables:
1. Article (Markdown + HTML)
2. SEO metadata (title, description, keywords)
3. Internal link suggestions (5 related articles)
4. Social media snippets (Twitter, LinkedIn, etc.)
5. Publishing checklist (images, formatting, etc.)
```

---

# EXAMPLE 2: CODE REVIEW TEAM

**Purpose**: Review PRs → Identify improvements → Generate feedback  
**Use Case**: Engineering teams, code quality  
**Output**: Comprehensive code review with suggestions  

## Team Overview

```
Input: Pull Request (code changes)
    ↓
[Code Analyzer] → Analyze code patterns, complexity, bugs
    ↓ (Context update)
[Architecture Reviewer] → Review design decisions
    ↓ (Context update)
[Security Expert] → Scan for vulnerabilities
    ↓ (Context update)
[Product Manager] → Validate feature completeness
    ↓
Output: Complete code review with all feedback
```

## TEAMS_FACTORY_PROMPT Configuration

```
TEAM_NAME: Code Review Team
TEAM_PURPOSE: Analyzes pull requests, identifies improvements,
and generates comprehensive code reviews with security validation

BUSINESS_DOMAIN: Software Engineering
DEPLOYMENT_TARGET: GitHub integration / Claude Code

AGENT_ROLES:

1. Code Analyzer - Code Quality Expert
   Role: Review code patterns, complexity, potential bugs
   Tools: Read, Analyze, Evaluate, Pattern Detection
   Expertise: Expert
   
2. Architecture Reviewer - Design Expert
   Role: Review architectural decisions and patterns
   Tools: Analyze, Design, Evaluate, Framework Analysis
   Expertise: Expert
   
3. Security Expert - Security Analyst
   Role: Identify security vulnerabilities and risks
   Tools: Read, Analyze, Evaluate, Security Scanning
   Expertise: Expert
   
4. Product Manager - Requirements Validator
   Role: Validate feature meets requirements
   Tools: Analyze, Evaluate, Synthesize
   Expertise: Intermediate

SKILLS_NEEDED:

- Pattern Detection: Identify code patterns and anti-patterns
  Input: Source code, language
  Output: Patterns found, violations, suggestions
  
- Complexity Analysis: Calculate code metrics
  Input: Source code
  Output: Cyclomatic complexity, LOC, maintainability index
  
- Security Scanning: Identify vulnerabilities
  Input: Source code, dependencies
  Output: Vulnerabilities found, severity, fixes
  
- Test Coverage Analysis: Check test coverage
  Input: Code, test files
  Output: Coverage %, gap analysis
  
- Feature Validation: Check against requirements
  Input: Code, feature spec, requirements
  Output: Complete/incomplete, gaps identified
```

## Sample Review

```
PULL REQUEST: Add user authentication system

=== CODE QUALITY ANALYSIS ===
Complexity:
- Cyclomatic complexity: 12 (High - should be <10)
- Functions too large (1 function: 150 lines)
- Need to break into smaller functions

Issues Found:
CRITICAL:
- SQL injection vulnerability in login query
- Missing input validation on password field
- No rate limiting on auth attempts

HIGH:
- Test coverage only 65% (should be >80%)
- Missing error handling in 3 functions
- No logging for security events

MEDIUM:
- Inconsistent variable naming
- Magic numbers hardcoded
- Missing docstrings

=== ARCHITECTURE REVIEW ===
Design Assessment:
✓ Good: Uses dependency injection
✓ Good: Separation of concerns
❌ Issue: Missing interface abstraction
❌ Issue: Tight coupling to database

Suggestions:
1. Create IAuthProvider interface
2. Extract auth logic to service class
3. Implement strategy pattern for different auth methods

=== SECURITY ANALYSIS ===
Vulnerabilities Found:
CRITICAL (Must fix):
1. SQL Injection: Line 145
   Fix: Use parameterized queries
   
2. Weak password validation: Line 89
   Fix: Enforce min 12 chars, special chars, etc.
   
3. No CSRF protection: Missing token in forms
   Fix: Implement CSRF token validation

HIGH (Should fix):
1. Secrets in code: API key hardcoded (Line 23)
   Fix: Use environment variables
   
2. Missing HTTPS enforcement: Line 156
   Fix: Add SSL redirect middleware

=== FEATURE VALIDATION ===
Requirements Met:
✓ User login with email/password
✓ Session management
✓ Password reset flow
❌ Multi-factor authentication (Not implemented)
❌ Social auth (Not implemented)
⚠️ Admin dashboard (Partially done)

Completeness: 60% → Needs more work

=== FINAL RECOMMENDATION ===
Status: REQUEST CHANGES

Critical Issues Must Be Fixed:
1. SQL injection vulnerability (Security risk!)
2. Missing input validation
3. Test coverage below threshold

Nice to Have Improvements:
1. Reduce function complexity
2. Add logging
3. Improve documentation

Estimate to Fix: 2-3 hours
Next Review: After fixes applied
```

---

# EXAMPLE 3: SALES PROPOSAL TEAM

**Purpose**: Analyze RFP → Design solution → Generate proposal  
**Use Case**: B2B sales, proposal generation  
**Output**: Tailored proposal ready for submission  

## Team Overview

```
Input: Request for Proposal (RFP)
    ↓
[RFP Analyzer] → Extract requirements from RFP
    ↓ (Context update)
[Solution Architect] → Design solution to meet RFP
    ↓ (Context update)
[Proposal Writer] → Write compelling proposal
    ↓ (Context update)
[Pricing Specialist] → Calculate pricing and terms
    ↓
Output: Complete proposal with pricing
```

## Sample Workflow

```
INPUT RFP SUMMARY:
Client: Fortune 500 retail company
Problem: Need enterprise data analytics platform
Budget: $500K-$1M annually
Timeline: Implementation in 6 months
Requirements: 15 functional, 8 non-functional

=== RFP ANALYSIS ===
Requirements Extraction:
FUNCTIONAL:
1. Real-time data ingestion (10+ sources)
2. Advanced analytics and reporting
3. ML-based forecasting
4. Custom dashboard creation
5. API for third-party integration
... (15 total)

NON-FUNCTIONAL:
1. 99.99% uptime SLA
2. <100ms query response
3. Support 1B+ records
4. Multi-region deployment
5. Enterprise security
... (8 total)

Client Profile:
- Size: 50K+ employees
- Industry: Retail
- Tech maturity: High
- Decision makers: 5 people
- Evaluation criteria: 40% tech, 35% cost, 25% support

Key Risks:
- Long evaluation process (3+ months)
- Multiple competing vendors
- Difficult integration with legacy systems

=== SOLUTION DESIGN ===
Proposed Architecture:
├── Data Ingestion Layer
│   └── Support 10+ data sources, real-time CDC
├── Processing Layer
│   └── Apache Spark, distributed computing
├── Storage Layer
│   └── Multi-region, petabyte scale
├── Analytics Layer
│   └── SQL + Python + ML models
├── Visualization Layer
│   └── Custom dashboards, real-time updates
└── API Layer
    └── REST + GraphQL, enterprise security

Implementation Timeline:
Month 1-2: Infrastructure setup, data ingestion
Month 3-4: Analytics development, dashboards
Month 5-6: ML features, optimization, training
Month 7: Ongoing support

Team Requirements:
- 2 architects
- 4 engineers
- 1 data scientist
- 1 customer success manager

ROI for Client:
- 40% faster insights (6 months)
- 30% cost reduction vs current
- 2x more data sources accessible
- Competitive advantage

=== PROPOSAL WRITING ===
Proposal Structure:
1. Executive Summary (1 page)
   - Problem statement
   - Proposed solution
   - Key benefits
   - Investment & ROI

2. About Us (1 page)
   - Company background
   - Relevant experience
   - Industry expertise
   - Client testimonials

3. Proposed Solution (8 pages)
   - Architecture diagram
   - Technical approach
   - Implementation plan
   - Timelines
   - Team structure

4. Pricing & Terms (2 pages)
   - License costs
   - Implementation fees
   - Support & maintenance
   - Total cost of ownership

5. Support & Success (1 page)
   - Support model (24/7/365)
   - Training program
   - Ongoing optimization
   - Success metrics

6. Q&A (1 page)
   - Answers to RFP questions
   - Clarifications
   - Additional info

=== PRICING CALCULATION ===
License Costs:
- Platform license: $600K/year
- Per-user: $2K/user (100 users = $200K)
- Data volume: +$50K for 1B records
Subtotal: $850K

Implementation:
- Professional services: $150K
- Infrastructure setup: $50K
- Data migration: $25K
Subtotal: $225K

Support & Maintenance:
- Year 1: 25% of licenses ($212.5K)
- Included in ongoing
Subtotal: $212.5K

Total Year 1 Investment: $1,287.5K
(Within budget range + premium positioning)

Competitive Advantage:
- 15% less expensive than Competitor A
- 20% more features than Competitor B
- 3x faster implementation than industry average
- Best-in-class support model

=== FINAL PROPOSAL ===
✓ Tailored to specific RFP requirements
✓ Shows deep understanding of client needs
✓ Compelling narrative and ROI
✓ Competitive pricing
✓ Strong team and support model
✓ Ready for presentation

Quality Score: 94% ✅ APPROVED
```

---

# EXAMPLE 4: PRODUCT LAUNCH TEAM

**Purpose**: Analyze market → Design GTM → Generate materials  
**Use Case**: Product launches, marketing  
**Output**: Complete launch playbook  

```
Input: New product + target market + launch date
    ↓
[Market Analyst] → Analyze market size, competitors, positioning
    ↓ (Context update)
[Product Strategist] → Design go-to-market strategy
    ↓ (Context update)
[Content Creator] → Generate marketing materials
    ↓ (Context update)
[Executive Sponsor] → Validate strategy and messaging
    ↓
Output: Launch playbook with all materials
```

---

# EXAMPLE 5: RESEARCH PAPER TEAM

**Purpose**: Analyze topic → Design structure → Generate paper  
**Use Case**: Academic research, technical papers  
**Output**: Complete research paper  

```
Input: Research topic + objectives + target audience
    ↓
[Literature Reviewer] → Analyze existing research
    ↓ (Context update)
[Researcher] → Conduct analysis and research
    ↓ (Context update)
[Writer] → Write research paper
    ↓ (Context update)
[Academic Validator] → Ensure rigor and academic standards
    ↓
Output: Publication-ready research paper
```

---

# EXAMPLE 6: CUSTOMER SUCCESS TEAM

**Purpose**: Onboard customer → Design success plan → Generate materials  
**Use Case**: Customer success, implementation  
**Output**: Personalized success playbook  

```
Input: New customer + use case + team size
    ↓
[Discovery Agent] → Understand customer goals and challenges
    ↓ (Context update)
[Success Strategist] → Design implementation and success plan
    ↓ (Context update)
[Trainer] → Create training materials and guides
    ↓ (Context update)
[Success Manager] → Define success metrics and checkpoints
    ↓
Output: Custom success playbook for customer
```

---

## 🎯 HOW TO USE THESE EXAMPLES

### Option 1: Adapt an Existing Example
1. Find example closest to your use case
2. Copy the TEAMS_FACTORY_PROMPT configuration
3. Modify agent names/roles for your domain
4. Adjust skills for your specific needs
5. Customize quality criteria
6. Generate your team

### Option 2: Mix and Match
1. Take agents from one example
2. Take skills from another
3. Combine hooks from multiple examples
4. Create your custom team
5. Generate with customized configuration

### Option 3: Start from Scratch
Use these as inspiration but create fully custom:
1. Define your agents
2. Define your skills
3. Define your hooks
4. Fill TEAMS_FACTORY_PROMPT completely
5. Generate your unique team

---

## ✨ CUSTOMIZATION GUIDE

### Adapting Agents
```
Original: Trend Researcher (for content)
Adapt to: Market Researcher (for products)

Changes:
- Same basic role but different domain
- Adjust tools as needed
- Customize system prompt for new domain
- Update skills for new context
```

### Adapting Skills
```
Original: Outline Generation (for articles)
Adapt to: Plan Generation (for projects)

Changes:
- Input/output structure similar
- Same Python patterns
- Domain-specific examples
- Customize validation rules
```

### Adapting Hooks
```
Original: Notification hook (for publishing)
Adapt to: Notification hook (for shipping)

Changes:
- Same trigger structure
- Different message content
- Different recipients
- Same error handling
```

---

## 📋 COMPLETE EXAMPLE CHECKLIST

✅ Clear input/output definition  
✅ Agent roles and responsibilities defined  
✅ Skills specified with examples  
✅ Quality criteria clear  
✅ Sample workflow documented  
✅ Real-world example included  
✅ Configuration ready to use  
✅ Customization guidance provided  

---

**Version**: 1.0.0  
**Status**: Production-Ready ✅  
**Last Updated**: December 24, 2025
