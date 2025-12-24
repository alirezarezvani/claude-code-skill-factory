#!/usr/bin/env python3
"""
Risk Analyzer - Specialized risk detection and ambiguity identification for PRDs.

Identifies technical, business, timeline, and scope risks in Product Requirements
Documents with severity assessment and mitigation suggestions.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Tuple
import re


class RiskAnalyzer:
    """
    Analyzes PRD content for risks, ambiguities, and assumptions.

    Provides categorized risk assessment with severity levels and
    suggested mitigation strategies.
    """

    # Risk category patterns
    TECHNICAL_RISKS = [
        r'\b(?:integration|api|compatibility|migration)\s+(?:might|may|could)\s+(?:fail|break|error)',
        r'\b(?:technical debt|legacy|refactoring)\b',
        r'\b(?:unclear|undefined|unknown)\s+(?:architecture|design|approach)',
        r'\b(?:performance|scalability|reliability)\s+(?:concerns?|issues?|risks?)'
    ]

    BUSINESS_RISKS = [
        r'\b(?:budget|resource|staffing)\s+(?:constraint|limitation|shortage)',
        r'\b(?:timeline|schedule|deadline)\s+(?:tight|aggressive|uncertain)',
        r'\b(?:market|competitor|customer)\s+(?:uncertainty|change|risk)',
        r'\b(?:revenue|monetization|pricing)\s+(?:unclear|undefined|tbd)'
    ]

    TIMELINE_RISKS = [
        r'\b(?:depends? on|waiting for|blocked by)\b',
        r'\b(?:uncertain|unclear|estimated)\s+(?:timeline|schedule|dates?)',
        r'\b(?:q[1-4]|month)\s+\d{4}.*?(?:tentative|target|goal)',
        r'\b(?:phased|staged|rolled out)\s+(?:over|across)\s+(?:multiple|several)'
    ]

    SCOPE_RISKS = [
        r'\b(?:scope creep|feature creep|bloat)\b',
        r'\b(?:nice to have|could|would be good)\s+',
        r'\b(?:future|later|phase 2|roadmap)\b',
        r'\b(?:mvp|minimum viable)\s+(?:product|version)'
    ]

    # Ambiguity patterns with suggestions
    AMBIGUITY_PATTERNS = [
        (r'\b(fast|quick|responsive)\s+(?:loading|performance|speed)', {
            'issue': 'undefined performance metric',
            'suggestion': 'Define specific performance targets (e.g., page load < 2s, API response < 200ms)'
        }),
        (r'\b(scalable|scales?\s+well)\s+', {
            'issue': 'undefined scale requirements',
            'suggestion': 'Define scale targets (e.g., 10k concurrent users, 1M requests/day)'
        }),
        (r'\b(user.?friendly|intuitive|easy\s+to\s+use)\b', {
            'issue': 'subjective usability criteria',
            'suggestion': 'Define measurable usability metrics (e.g., task completion rate, time to complete)'
        }),
        (r'\b(modern|clean|professional)\s+(?:design|ui|interface)', {
            'issue': 'subjective design criteria',
            'suggestion': 'Provide design reference or specific design system requirements'
        }),
        (r'\b(secure|security)\s+(?:measures?|features?|requirements?)?', {
            'issue': 'undefined security requirements',
            'suggestion': 'Specify security standards (e.g., OWASP compliance, encryption, authentication)'
        }),
        (r'\b(reliable|robust|stable)\s+', {
            'issue': 'undefined reliability metrics',
            'suggestion': 'Define uptime/downtime requirements (e.g., 99.9% uptime, < 5min downtime/month)'
        }),
        (r'\b(seamless|smooth|integrated)\s+', {
            'issue': 'vague integration description',
            'suggestion': 'Describe specific integration points and data flow'
        }),
        (r'\b(real.?time|live|instant)\s+', {
            'issue': 'undefined timing requirements',
            'suggestion': 'Specify acceptable latency (e.g., < 100ms for updates, < 1s for notifications)'
        }),
        (r'\b(customers?|users?)\s+(?:want|need|expect)\s+', {
            'issue': 'undefined user requirements',
            'suggestion': 'Replace with specific, validated user stories or requirements'
        }),
        (r'\b(?:data|information|content)\s+(?:management|handling|processing)\b', {
            'issue': 'vague data handling description',
            'suggestion': 'Specify data types, volumes, retention policies, and processing requirements'
        })
    ]

    def __init__(self, prd_content: str):
        """
        Initialize the risk analyzer.

        Args:
            prd_content: Raw PRD text content to analyze
        """
        self.content = prd_content
        self.risks: List[Dict[str, str]] = []
        self.ambiguities: List[Dict[str, str]] = []

    def analyze_all(self) -> Dict[str, Any]:
        """
        Perform complete risk and ambiguity analysis.

        Returns:
            Dictionary with categorized risks and ambiguities
        """
        return {
            "risks": self.detect_all_risks(),
            "ambiguities": self.detect_all_ambiguities(),
            "summary": self.generate_summary()
        }

    def detect_all_risks(self) -> List[Dict[str, str]]:
        """Detect all risk types in the PRD."""
        self.risks = []

        # Detect each risk category
        self.risks.extend(self._detect_by_pattern(self.TECHNICAL_RISKS, "technical"))
        self.risks.extend(self._detect_by_pattern(self.BUSINESS_RISKS, "business"))
        self.risks.extend(self._detect_by_pattern(self.TIMELINE_RISKS, "timeline"))
        self.risks.extend(self._detect_by_pattern(self.SCOPE_RISKS, "scope"))

        # Add severity and mitigation to each risk
        for risk in self.risks:
            risk["severity"] = self.assess_risk_severity(risk["description"])
            risk["mitigation"] = self.suggest_mitigation(risk)

        return self.risks

    def _detect_by_pattern(self, patterns: List[str], category: str) -> List[Dict[str, str]]:
        """Detect risks using regex patterns."""
        detected = []

        for pattern in patterns:
            matches = re.finditer(pattern, self.content, re.IGNORECASE | re.MULTILINE)
            for match in matches:
                # Get context (full line or sentence)
                context = self._get_context(match.start(), match.end())

                detected.append({
                    "category": category,
                    "description": context.strip(),
                    "severity": "medium"  # Will be refined
                })

        return detected

    def _get_context(self, start: int, end: int) -> str:
        """Get surrounding context for a match."""
        # Get the full line
        line_start = self.content.rfind('\n', 0, start) + 1
        line_end = self.content.find('\n', end)
        if line_end == -1:
            line_end = len(self.content)

        return self.content[line_start:line_end]

    def assess_risk_severity(self, risk_description: str) -> str:
        """
        Assess risk severity based on language and content.

        Args:
            risk_description: The risk description text

        Returns:
            Severity level: 'critical', 'high', 'medium', or 'low'
        """
        risk_lower = risk_description.lower()

        # Critical indicators
        critical_patterns = [
            r'\b(blocker|show.?stopper|critical|cannot|impossible|failure)\b',
            r'\b(no|zero|none)\s+(?:budget|resource|time|way)\b',
            r'\b(dependent|blocked|waiting)\s+(?:entirely|completely|only)\b'
        ]
        for pattern in critical_patterns:
            if re.search(pattern, risk_lower):
                return "critical"

        # High indicators
        high_patterns = [
            r'\b(major|significant|serious|severe|important)\b',
            r'\b(risk|concern|issue|problem)\s+(?:significant|major|serious)\b',
            r'\b(highly|very|extremely)\s+(?:uncertain|unclear|risky|complex)\b'
        ]
        for pattern in high_patterns:
            if re.search(pattern, risk_lower):
                return "high"

        # Low indicators
        low_patterns = [
            r'\b(minor|small|slight|unlikely)\b',
            r'\b(low|minimal)\s+(?:risk|concern|impact)\b'
        ]
        for pattern in low_patterns:
            if re.search(pattern, risk_lower):
                return "low"

        # Default to medium
        return "medium"

    def suggest_mitigation(self, risk: Dict[str, str]) -> str:
        """
        Suggest mitigation strategy based on risk category and severity.

        Args:
            risk: Risk dictionary with category and severity

        Returns:
            Mitigation suggestion text
        """
        category = risk["category"]
        severity = risk["severity"]

        mitigations = {
            "technical": {
                "critical": "Immediate technical assessment required. Conduct spike or proof-of-concept.",
                "high": "Technical review and architecture decision needed before development.",
                "medium": "Include in technical planning. Allocate buffer time.",
                "low": "Monitor during development. Address if issues arise."
            },
            "business": {
                "critical": "Executive review required. Reassess project viability.",
                "high": "Stakeholder alignment needed. May require scope adjustment.",
                "medium": "Product owner review. Consider priority adjustments.",
                "low": "Track as assumption. Validate with stakeholders."
            },
            "timeline": {
                "critical": "Immediate schedule review with project management.",
                "high": "Critical path analysis needed. Adjust milestones or resources.",
                "medium": "Include timeline buffer. Monitor dependencies closely.",
                "low": "Track milestone dates. Update schedule regularly."
            },
            "scope": {
                "critical": "Scope reassessment required. Redefine MVP boundaries.",
                "high": "Prioritization exercise needed. Apply strict MoSCoW framework.",
                "medium": "Product owner to validate feature priorities.",
                "low": "Park for future iterations. Maintain backlog visibility."
            }
        }

        return mitigations.get(category, {}).get(severity, "Review and validate with relevant stakeholders.")

    def detect_all_ambiguities(self) -> List[Dict[str, str]]:
        """Detect all ambiguous terms in the PRD."""
        self.ambiguities = []

        lines = self.content.split('\n')
        for i, line in enumerate(lines, 1):
            for pattern, details in self.AMBIGUITY_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    self.ambiguities.append({
                        "location": f"Line {i}",
                        "issue": details['issue'],
                        "suggested_clarification": details['suggestion'],
                        "excerpt": line.strip()[:100]
                    })

        return self.ambiguities

    def generate_summary(self) -> Dict[str, Any]:
        """Generate summary statistics of risks and ambiguities."""
        risk_counts = {}
        for risk in self.risks:
            category = risk["category"]
            severity = risk["severity"]
            key = f"{category}_{severity}"
            risk_counts[key] = risk_counts.get(key, 0) + 1

        ambiguity_count = len(self.ambiguities)
        word_count = len(self.content.split())

        return {
            "total_risks": len(self.risks),
            "risks_by_category": self._count_by_field(self.risks, "category"),
            "risks_by_severity": self._count_by_field(self.risks, "severity"),
            "total_ambiguities": ambiguity_count,
            "ambiguity_ratio": round(ambiguity_count / max(word_count / 100, 1), 2),
            "critical_risks": risk_counts.get("technical_critical", 0) + risk_counts.get("business_critical", 0),
            "recommendations": self._generate_recommendations()
        }

    def _count_by_field(self, items: List[Dict], field: str) -> Dict[str, int]:
        """Count items by a specific field."""
        counts = {}
        for item in items:
            value = item.get(field, "unknown")
            counts[value] = counts.get(value, 0) + 1
        return counts

    def _generate_recommendations(self) -> List[str]:
        """Generate prioritized recommendations based on analysis."""
        recommendations = []

        # Count critical and high risks
        critical_count = sum(1 for r in self.risks if r["severity"] == "critical")
        high_count = sum(1 for r in self.risks if r["severity"] == "high")
        ambiguity_ratio = len(self.ambiguities) / max(len(self.content.split()) / 100, 1)

        if critical_count > 0:
            recommendations.append(f"URGENT: {critical_count} critical risks identified. Address before development start.")

        if high_count > 3:
            recommendations.append(f"{high_count} high-severity risks require stakeholder review.")

        if ambiguity_ratio > 1.0:
            recommendations.append(f"High ambiguity detected ({len(self.ambiguities)} issues). Consider PRD revision.")

        if not self._count_by_field(self.risks, "category").get("technical"):
            recommendations.append("No explicit technical risks identified - may indicate incomplete analysis.")

        return recommendations


def main():
    """CLI entry point for risk analysis."""
    import sys
    import json

    if len(sys.argv) < 2:
        print("Usage: python risk_analyzer.py <prd_file.md>")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        prd_content = f.read()

    analyzer = RiskAnalyzer(prd_content)
    result = analyzer.analyze_all()

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
