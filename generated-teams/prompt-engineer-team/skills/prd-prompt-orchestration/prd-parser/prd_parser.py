#!/usr/bin/env python3
"""
PRD Parser - Strategic parser for extracting structured requirements from PRD documents.

This module provides the core parsing functionality for analyzing Product Requirements
Documents and extracting structured JSON with business intent, personas, features,
constraints, risks, and ambiguities.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Optional
import re
import json
from datetime import datetime
from dataclasses import dataclass, asdict


@dataclass
class Persona:
    """Represents a user persona extracted from the PRD."""
    name: str
    role: str
    goals: List[str]
    pain_points: List[str]
    key_behaviors: List[str]


@dataclass
class Feature:
    """Represents a feature extracted from the PRD."""
    id: str
    description: str
    rationale: str
    priority: str = "COULD"  # MUST, SHOULD, COULD, WON'T


@dataclass
class Risk:
    """Represents a risk identified in the PRD."""
    category: str
    description: str
    severity: str
    mitigation: str


@dataclass
class Ambiguity:
    """Represents an ambiguity found in the PRD."""
    location: str
    issue: str
    suggested_clarification: str


class PRDParser:
    """
    Main parser class for analyzing Product Requirements Documents.

    Extracts structured information including business intent, user personas,
    feature prioritization (MoSCoW), constraints, risks, and ambiguities.
    """

    # Language patterns for MoSCoW classification
    MUST_PATTERNS = r'\b(must|must have|critical|essential|required|core|primary|fundamental|necessary)\b'
    SHOULD_PATTERNS = r'\b(should|should have|important|valuable|expected|needed|high priority)\b'
    COULD_PATTERNS = r'\b(could|could have|nice.to.have|enhancement|future|option|would be good)\b'
    WON'T_PATTERNS = r'\b(won\'t|will not|wont|out of scope|not in this release|later|exclude|deferred)\b'

    # Ambiguity patterns
    AMBIGUITY_PATTERNS = [
        (r'\b(fast|responsive|quick|speedy)\b', 'Define performance metric (e.g., load time < 2s)'),
        (r'\b(scalable|scales well|handles growth)\b', 'Define scale requirements (e.g., 10k concurrent users)'),
        (r'\b(user.friendly|intuitive|easy to use)\b', 'Define usability criteria (e.g., < 3 clicks to complete)'),
        (r'\b(secure|security)\b', 'Specify security requirements (e.g., encryption, authentication)'),
        (r'\b(reliable|robust)\b', 'Define reliability metrics (e.g., 99.9% uptime)'),
        (r'\b(modern|clean|professional)\b', 'Provide design reference or specification'),
    ]

    def __init__(self, prd_content: str):
        """
        Initialize the PRD parser.

        Args:
            prd_content: Raw PRD text content
        """
        self.content = prd_content
        self.analysis: Dict[str, Any] = {}
        self.confidence_score = 0.0

    def parse(self) -> Dict[str, Any]:
        """
        Execute the complete parsing pipeline.

        Returns:
            Structured JSON with all extracted information
        """
        self.analysis = {
            "metadata": {
                "prd_title": self._extract_title(),
                "extracted_at": datetime.now().isoformat(),
                "confidence_score": 0.0  # Calculated at end
            },
            "business_intent": self._extract_intent(),
            "personas": self._extract_personas(),
            "features": self._classify_features(),
            "constraints": self._identify_constraints(),
            "risks": self._detect_risks(),
            "assumptions": self._extract_assumptions(),
            "ambiguities": self._detect_ambiguities()
        }

        # Calculate confidence score
        self.analysis["metadata"]["confidence_score"] = self._calculate_confidence()

        return self.analysis

    def _extract_title(self) -> str:
        """Extract PRD title from headings."""
        # Look for first # heading
        match = re.search(r'^#\s+(.+)$', self.content, re.MULTILINE)
        if match:
            return match.group(1).strip()

        # Look for title-like patterns
        patterns = [
            r'(?:Product Name|Title|Project):\s*(.+)',
            r'^(.{5,50})$'  # First short line
        ]

        for pattern in patterns:
            match = re.search(pattern, self.content, re.MULTILINE)
            if match:
                return match.group(1).strip()

        return "Untitled PRD"

    def _extract_intent(self) -> Dict[str, Any]:
        """Extract business intent, problem statement, and value proposition."""
        result = {
            "problem_statement": "",
            "value_proposition": "",
            "target_market": "",
            "success_criteria": []
        }

        # Extract problem statement
        problem_section = self._extract_section([
            "problem statement", "the problem", "background", "why we're doing this"
        ])
        if problem_section:
            result["problem_statement"] = self._summarize_text(problem_section)

        # Extract value proposition
        solution_section = self._extract_section([
            "solution", "value proposition", "our approach", "what we're building"
        ])
        if solution_section:
            result["value_proposition"] = self._summarize_text(solution_section)

        # Extract target market
        market_section = self._extract_section([
            "target market", "target audience", "who this is for", "users"
        ])
        if market_section:
            result["target_market"] = self._summarize_text(market_section)

        # Extract success criteria
        success_section = self._extract_section([
            "success criteria", "success metrics", "kpi", "metrics"
        ])
        if success_section:
            result["success_criteria"] = self._extract_bullet_points(success_section)

        return result

    def _extract_section(self, headings: List[str]) -> str:
        """Extract text content for a given section heading."""
        for heading in headings:
            # Match heading with various markdown formats
            patterns = [
                rf'^#+\s*{re.escape(heading)}.*$',
                rf'^{re.escape(heading)}:.*$'
            ]

            for pattern in patterns:
                match = re.search(pattern, self.content, re.IGNORECASE | re.MULTILINE)
                if match:
                    # Extract content until next heading
                    start = match.end()
                    next_heading = re.search(r'^#+\s+', self.content[start:], re.MULTILINE)
                    if next_heading:
                        return self.content[start:start + next_heading.start()].strip()
                    else:
                        return self.content[start:].strip()

        return ""

    def _summarize_text(self, text: str, max_length: int = 200) -> str:
        """Summarize text to a reasonable length."""
        # Remove markdown formatting
        text = re.sub(r'[#*`\[\]()]', '', text)
        # Get first meaningful sentences
        sentences = re.split(r'[.!?]+', text)
        result = ""
        for sentence in sentences[:3]:
            if len(result) + len(sentence) < max_length:
                result += sentence.strip() + ". "
            else:
                break
        return result.strip()

    def _extract_bullet_points(self, text: str) -> List[str]:
        """Extract bullet points from text."""
        bullets = re.findall(r'^[\s]*[-*+]\s+(.+)$', text, re.MULTILINE)
        return [b.strip() for b in bullets if len(b.strip()) > 0]

    def _extract_personas(self) -> List[Dict[str, Any]]:
        """Extract user personas from the PRD."""
        personas = []

        # Look for explicit persona sections
        persona_section = self._extract_section([
            "personas", "user personas", "users", "target users", "user types"
        ])

        if persona_section:
            # Try to identify individual persona blocks
            persona_blocks = re.split(
                r'\n(?=#{1,2}\s*|(?:Persona|User|Role)[\s:-])',
                persona_section
            )

            for block in persona_blocks:
                if len(block.strip()) < 50:
                    continue

                persona = self._parse_persona_block(block)
                if persona:
                    personas.append(persona)

        # If no explicit personas, look for user language throughout
        if not personas:
            personas = self._infer_personas_from_content()

        return [asdict(p) for p in personas]

    def _parse_persona_block(self, block: str) -> Optional[Persona]:
        """Parse a persona description block into structured data."""
        # Extract name/role (usually first line or bold text)
        name_match = re.search(r'^(?:##?\s*)?([A-Z][A-Za-z\s]+)(?::|,|\s-{)', block)
        role_match = re.search(r'\*\*([A-Za-z\s]+)\*\*', block)

        name = name_match.group(1) if name_match else "Unnamed User"
        role = role_match.group(1) if role_match else name

        # Extract goals
        goals = []
        goal_patterns = [
            r'goals?:?\s*([^\n]+)',
            r'wants?\s+to\s+([^\n.]+)',
            r'needs?\s+to\s+([^\n.]+)'
        ]
        for pattern in goal_patterns:
            matches = re.findall(pattern, block, re.IGNORECASE)
            goals.extend(matches[:3])

        # Extract pain points
        pain_points = []
        pain_patterns = [
            r'pains?:?\s*([^\n]+)',
            r'frustrat(?:ed|ion)\s+([^\n.]+)',
            r'problem(?:s)?:?\s*([^\n]+)'
        ]
        for pattern in pain_patterns:
            matches = re.findall(pattern, block, re.IGNORECASE)
            pain_points.extend(matches[:3])

        # Extract behaviors if mentioned
        behaviors = []
        behavior_patterns = [
            r'behaviors?:?\s*([^\n]+)',
            r'typically?\s+([^\n.]+)'
        ]
        for pattern in behavior_patterns:
            matches = re.findall(pattern, block, re.IGNORECASE)
            behaviors.extend(matches[:2])

        return Persona(
            name=name,
            role=role,
            goals=list(set(goals)) if goals else ["Achieve core product goals"],
            pain_points=list(set(pain_points)) if pain_points else ["Current solutions insufficient"],
            key_behaviors=list(set(behaviors)) if behaviors else ["Standard user patterns"]
        )

    def _infer_personas_from_content(self) -> List[Persona]:
        """Infer personas from general PRD content when not explicitly defined."""
        personas = []

        # Look for role mentions
        role_keywords = {
            "admin": "Administrator",
            "user": "End User",
            "manager": "Manager",
            "developer": "Developer",
            "customer": "Customer"
        }

        for keyword, role in role_keywords.items():
            if keyword in self.content.lower():
                personas.append(Persona(
                    name=role,
                    role=role,
                    goals=[f"Use {role} features effectively"],
                    pain_points=[f"Lack of {role}-specific tools"],
                    key_behaviors=[f"Typical {role.lower()} workflow"]
                ))

        return personas[:3] if personas else [Persona(
            name="Primary User",
            role="User",
            goals=["Complete core tasks"],
            pain_points=["Current solutions inadequate"],
            key_behaviors=["Standard interaction patterns"]
        )]

    def _classify_features(self) -> Dict[str, List[Dict[str, str]]]:
        """Classify features using MoSCoW framework."""
        result = {
            "must_have": [],
            "should_have": [],
            "could_have": [],
            "wont_have": []
        }

        # Extract feature descriptions
        features_section = self._extract_section([
            "features", "feature list", "functionality", "requirements",
            "user stories", "scope"
        ])

        if not features_section:
            # Look throughout the document
            features_section = self.content

        # Extract individual features
        feature_items = self._extract_bullet_points(features_section)

        # Also look for numbered items
        numbered_features = re.findall(
            r'^\s*\d+[\.)]\s*(.+)$',
            features_section,
            re.MULTILINE
        )
        feature_items.extend(numbered_features)

        for i, feature_desc in enumerate(set(feature_items)):
            if len(feature_desc) < 10:
                continue

            priority = self._classify_moscow(feature_desc)
            feature_id = f"feat-{i + 1}"

            feature = Feature(
                id=feature_id,
                description=feature_desc,
                rationale=self._extract_rationale(feature_desc),
                priority=priority
            )

            result[f"{priority.lower()}_have"].append(asdict(feature))

        return result

    def _classify_moscow(self, feature_text: str) -> str:
        """Determine MoSCoW priority from language cues."""
        feature_lower = feature_text.lower()

        # Check for explicit priority markers
        if re.search(self.MUST_PATTERNS, feature_lower):
            return "MUST"
        elif re.search(self.SHOULD_PATTERNS, feature_lower):
            return "SHOULD"
        elif re.search(self.COULD_PATTERNS, feature_lower):
            return "COULD"
        elif re.search(self.WON'T_PATTERNS, feature_lower):
            return "WON'T"

        # Check for position in document (earlier = higher priority)
        # First 30% of features are likely MUST, middle 40% SHOULD, last 30% COULD
        feature_pos = self.content.lower().find(feature_text[:50].lower())
        doc_length = len(self.content)
        relative_pos = feature_pos / doc_length if doc_length > 0 else 0.5

        if relative_pos < 0.3:
            return "MUST"
        elif relative_pos < 0.7:
            return "SHOULD"
        else:
            return "COULD"

    def _extract_rationale(self, feature_text: str) -> str:
        """Extract rationale for a feature."""
        # Look for "because", "so that", "in order to" patterns
        rationale_patterns = [
            r'(?:because|so that|in order to)\s+([^.]+)',
            r'(?:rationale|why|reason)[\s:]+([^.]+)'
        ]

        for pattern in rationale_patterns:
            match = re.search(pattern, feature_text, re.IGNORECASE)
            if match:
                return match.group(1).strip()

        return "Business requirement"

    def _identify_constraints(self) -> Dict[str, List[str]]:
        """Identify technical, business, and regulatory constraints."""
        result = {
            "technical": [],
            "business": [],
            "regulatory": [],
            "timeline": []
        }

        # Look for constraint sections
        constraint_section = self._extract_section([
            "constraints", "limitations", "restrictions",
            "technical requirements", "non-functional requirements"
        ])

        search_text = constraint_section if constraint_section else self.content

        # Technical constraint patterns
        technical_keywords = [
            r'\b(must support|needs to|requires?)\s+(?:integration|compatibility|api)',
            r'\b(?:compatibility|integration)[\s:]+([^\n]+)',
            r'\b(?:platform|framework|stack)[\s:]+([^\n]+)'
        ]
        for pattern in technical_keywords:
            matches = re.findall(pattern, search_text, re.IGNORECASE)
            result["technical"].extend(matches)

        # Business constraint patterns
        business_keywords = [
            r'\bbudget[\s:]+([^\n]+)',
            r'\b(?:cost|pricing)[\s:]+([^\n]+)',
            r'\b(?:resources|team|staffing)[\s:]+([^\n]+)'
        ]
        for pattern in business_keywords:
            matches = re.findall(pattern, search_text, re.IGNORECASE)
            result["business"].extend(matches)

        # Regulatory constraint patterns
        regulatory_keywords = [
            r'\b(?:compliance|compliant)[\s:]+([^\n]+)',
            r'\b(?:gdpr|hipaa|pci|soc2|security)\b',
            r'\b(?:regulation|legal|privacy)[\s:]+([^\n]+)'
        ]
        for pattern in regulatory_keywords:
            matches = re.findall(pattern, search_text, re.IGNORECASE)
            result["regulatory"].extend(matches)

        # Timeline constraint patterns
        timeline_keywords = [
            r'\b(?:deadline|due date|target date)[\s:]+([^\n]+)',
            r'\b(?:launch|release|delivery)[\s:]+([^\n]+)',
            r'\b(?:q[1-4]|quarter|month)\s+\d{4}'
        ]
        for pattern in timeline_keywords:
            matches = re.findall(pattern, search_text, re.IGNORECASE)
            result["timeline"].extend(matches)

        # Clean up and deduplicate
        for key in result:
            result[key] = list(set([s.strip() for s in result[key] if len(s.strip()) > 3]))

        return result

    def _detect_risks(self) -> List[Dict[str, str]]:
        """Detect risks in the PRD."""
        risks = []

        # Risk indicator patterns
        risk_patterns = [
            (r'(?:risk|challenge|concern)[\s:]+([^\n.]+)', 'general'),
            (r'(?:might|may|could|potentially)\s+(?:fail|break|cause|delay)\s+([^\n.]+)', 'technical'),
            (r'(?:depends? on|relies? on|requires?)\s+([^\n.]+)', 'dependency'),
            (r'(?:unclear|undefined|unknown|tbd|tbc)\s+([^\n.]+)', 'scope')
        ]

        for pattern, risk_type in risk_patterns:
            matches = re.findall(pattern, self.content, re.IGNORECASE)
            for match in matches[:5]:  # Limit per category
                risks.append({
                    "category": risk_type,
                    "description": match.strip(),
                    "severity": self._assess_risk_severity(match.strip()),
                    "mitigation": "Review and validate"
                })

        return risks

    def _assess_risk_severity(self, risk_description: str) -> str:
        """Assess risk severity based on language."""
        high_severity = r'\b(blocker|critical|show.stopper|major|severe)\b'
        medium_severity = r'\b(moderate|significant|notable|potential)\b'

        if re.search(high_severity, risk_description, re.IGNORECASE):
            return "high"
        elif re.search(medium_severity, risk_description, re.IGNORECASE):
            return "medium"
        else:
            return "low"

    def _extract_assumptions(self) -> List[Dict[str, Any]]:
        """Extract implicit assumptions from the PRD."""
        assumptions = []

        # Assumption patterns
        assumption_patterns = [
            r'(?:assume|assumption|assuming)\s+that?\s+([^\n.]+)',
            r'(?:we expect|intend to|plan to)\s+([^\n.]+)',
            r'\b(?:ideally|hopefully|preferably)\s+([^\n.]+)'
        ]

        for pattern in assumption_patterns:
            matches = re.findall(pattern, self.content, re.IGNORECASE)
            for match in matches:
                assumptions.append({
                    "description": match.strip(),
                    "validation_needed": True
                })

        return assumptions

    def _detect_ambiguities(self) -> List[Dict[str, str]]:
        """Detect ambiguous terms and undefined requirements."""
        ambiguities = []

        lines = self.content.split('\n')
        for i, line in enumerate(lines, 1):
            for pattern, suggestion in self.AMBIGUITY_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    ambiguities.append({
                        "location": f"Line {i}",
                        "issue": f"Ambiguous term: {line.strip()[:80]}",
                        "suggested_clarification": suggestion
                    })

        return ambiguities

    def _calculate_confidence(self) -> float:
        """Calculate overall confidence score for the analysis."""
        score = 0.0
        max_score = 6.0

        # Has business intent
        if self.analysis["business_intent"]["problem_statement"]:
            score += 1.0

        # Has personas
        if self.analysis["personas"]:
            score += 1.0

        # Has features classified
        total_features = sum(len(v) for v in self.analysis["features"].values())
        if total_features > 0:
            score += min(total_features / 5.0, 1.0)  # Max 1 point for 5+ features

        # Has constraints identified
        if any(self.analysis["constraints"].values()):
            score += 1.0

        # Low ambiguity ratio
        prd_word_count = len(self.content.split())
        ambiguity_count = len(self.analysis["ambiguities"])
        if ambiguity_count / max(prd_word_count / 100, 1) < 1.0:  # Less than 1 ambiguity per 100 words
            score += 1.0

        # Has MUST features
        if self.analysis["features"]["must_have"]:
            score += 1.0

        return min(score / max_score, 1.0)


def main():
    """CLI entry point for PRD parsing."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python prd_parser.py <prd_file.md>")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        prd_content = f.read()

    parser = PRDParser(prd_content)
    result = parser.parse()

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
