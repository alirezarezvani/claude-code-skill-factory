#!/usr/bin/env python3
"""
Validation QA - Quality validator for prompt sequences.

Validates prompt sequences against original PRD requirements with
comprehensive scoring algorithm (completeness, clarity, consistency,
executability) and approval decision logic.

Author: Skills Factory
Version: 1.0.0
"""

from typing import Dict, List, Any, Optional, Tuple
import json
import re
from datetime import datetime
from dataclasses import dataclass, field


@dataclass
class Issue:
    """Represents a validation issue."""
    category: str  # completeness, clarity, consistency, executability
    severity: str  # critical, high, medium
    prompt_step: Optional[int]
    description: str
    recommendation: str


@dataclass
class MetricScore:
    """Represents a validation metric score."""
    score: int
    max_score: int
    details: str
    issues: List[Issue] = field(default_factory=list)


class ValidationQA:
    """
    Validates prompt sequences against PRD requirements.

    Scores on four metrics (completeness, clarity, consistency, executability)
    and provides approval decision with actionable recommendations.
    """

    # Scoring thresholds
    APPROVED_THRESHOLD = 90
    CONDITIONAL_MIN = 75

    # Ambiguity patterns
    AMBIGUITY_PATTERNS = [
        r'\b(approximately|roughly|about|around)\b',
        r'\b(some|few|several|multiple)\s+(?:components?|features?|items?)\b',
        r'\b(as needed|appropriate|suitable)\b',
        r'\betc\.?\b',
        r'\b(?:and|or)\s+so\s+on\b'
    ]

    # Feature keywords for coverage detection
    FEATURE_KEYWORDS = [
        r'\b(authentication|login|signup|sso)\b',
        r'\b(dashboard|overview|summary)\b',
        r'\b(?:create|add|edit|delete|update)\b',
        r'\b(filter|search|sort)\b',
        r'\b(export|download|report)\b',
        r'\b(settings|configuration|preferences)\b'
    ]

    def __init__(
        self,
        prompt_sequence: Dict[str, Any],
        prd_analysis: Dict[str, Any],
        architecture: Dict[str, Any]
    ):
        """
        Initialize the validation QA.

        Args:
            prompt_sequence: Generated prompts from prompt-generator
            prd_analysis: PRD analysis from prd-parser
            architecture: Component architecture from component-analyzer
        """
        self.prompts = prompt_sequence
        self.prd = prd_analysis
        self.architecture = architecture
        self.issues: List[Issue] = []

    def validate(self) -> Dict[str, Any]:
        """
        Execute complete validation pipeline.

        Returns:
            Complete validation report with scores and approval status
        """
        # Score each metric
        completeness = self._score_completeness()
        clarity = self._score_clarity()
        consistency = self._score_consistency()
        executability = self._score_executability()

        # Calculate overall score
        overall_score = (
            completeness.score +
            clarity.score +
            consistency.score +
            executability.score
        )

        overall_percentage = round(
            (overall_score / 100) * 100,
            2
        )

        # Determine approval status
        approval_status = self._calculate_approval(overall_percentage)

        # Generate recommendations
        recommendations = self._generate_recommendations(
            overall_percentage,
            approval_status
        )

        # Collect all issues
        all_issues = (
            completeness.issues +
            clarity.issues +
            consistency.issues +
            executability.issues
        )

        return {
            "metadata": {
                "validated_at": datetime.now().isoformat(),
                "total_prompts": len(self.prompts.get("prompts", [])),
                "target_platform": self.prompts.get("metadata", {}).get("target_platform", "unknown")
            },
            "scores": {
                "completeness": self._serialize_metric(completeness),
                "clarity": self._serialize_metric(clarity),
                "consistency": self._serialize_metric(consistency),
                "executability": self._serialize_metric(executability),
                "overall": {
                    "score": overall_score,
                    "max": 100,
                    "percentage": overall_percentage
                }
            },
            "issues": [self._serialize_issue(i) for i in all_issues],
            "approval_status": approval_status,
            "recommendations": recommendations
        }

    def _score_completeness(self) -> MetricScore:
        """Score completeness metric (0-25)."""
        score = 25
        issues = []
        details = "All requirements covered"

        prompts = self.prompts.get("prompts", [])
        features = self.prd.get("features", {})

        # Check MUST feature coverage
        must_features = features.get("must_have", [])
        must_coverage = self._check_feature_coverage(prompts, must_features, "MUST")

        missing_must = [f for f in must_coverage if not f["covered"]]
        if missing_must:
            score -= 5 * len(missing_must)
            for feature in missing_must:
                issues.append(Issue(
                    category="completeness",
                    severity="critical",
                    prompt_step=None,
                    description=f"MUST feature not covered: {feature['description']}",
                    recommendation=f"Add prompt to address: {feature['description']}"
                ))

        # Check SHOULD feature coverage
        should_features = features.get("should_have", [])
        should_coverage = self._check_feature_coverage(prompts, should_features, "SHOULD")

        missing_should = [f for f in should_coverage if not f["covered"]]
        if missing_should:
            score -= 2 * len(missing_should)
            for feature in missing_should:
                issues.append(Issue(
                    category="completeness",
                    severity="high",
                    prompt_step=None,
                    description=f"SHOULD feature not covered: {feature['description']}",
                    recommendation=f"Consider adding prompt or document deferral: {feature['description']}"
                ))

        # Check constraint coverage
        constraints = self.prd.get("constraints", {})
        constraint_coverage = self._check_constraint_coverage(prompts, constraints)

        if constraint_coverage < 1.0:
            score -= 5 * (1 - constraint_coverage)
            issues.append(Issue(
                category="completeness",
                severity="medium",
                prompt_step=None,
                description=f"Only {int(constraint_coverage * 100)}% of constraints reflected in prompts",
                recommendation="Review and add constraint references to relevant prompts"
            ))

        if score < 25:
            details = f"Missing {len(missing_must)} MUST, {len(missing_should)} SHOULD features"

        return MetricScore(
            score=max(0, score),
            max_score=25,
            details=details,
            issues=issues
        )

    def _score_clarity(self) -> MetricScore:
        """Score clarity metric (0-25)."""
        score = 25
        issues = []
        ambiguous_count = 0

        prompts = self.prompts.get("prompts", [])

        for prompt_data in prompts:
            prompt = prompt_data.get("prompt", "")
            step = prompt_data.get("step")

            # Check for ambiguity patterns
            for pattern in self.AMBIGUITY_PATTERNS:
                if re.search(pattern, prompt, re.IGNORECASE):
                    ambiguous_count += 1
                    # Deduct points for ambiguity
                    score -= 1
                    issues.append(Issue(
                        category="clarity",
                        severity="medium",
                        prompt_step=step,
                        description=f"Ambiguous language in step {step}",
                        recommendation=f"Replace vague terms with specific requirements"
                    ))
                    break

            # Check for clear expected output
            expected_output = prompt_data.get("expected_output", [])
            if not expected_output or len(expected_output) == 0:
                score -= 2
                issues.append(Issue(
                    category="clarity",
                    severity="high",
                    prompt_step=step,
                    description=f"No expected output specified for step {step}",
                    recommendation="Add list of expected files/components"
                ))

        if ambiguous_count > 0:
            score = max(0, score)
            if len(issues) > 0:
                issues[0].description = f"Found {ambiguous_count} ambiguous phrases across prompts"

        details = f"Prompts are clear" if score == 25 else f"{ambiguous_count} ambiguous phrases detected"

        return MetricScore(
            score=score,
            max_score=25,
            details=details,
            issues=issues
        )

    def _score_consistency(self) -> MetricScore:
        """Score consistency metric (0-25)."""
        score = 25
        issues = []

        # Check design system consistency
        design_systems = set()
        prompts = self.prompts.get("prompts", [])

        for prompt_data in prompts:
            design_notes = prompt_data.get("design_notes", {})
            comp_library = design_notes.get("Component Library", "")
            if comp_library:
                design_systems.add(comp_library)

        if len(design_systems) > 1:
            score -= 5
            issues.append(Issue(
                category="consistency",
                severity="high",
                prompt_step=None,
                description=f"Inconsistent design systems: {', '.join(design_systems)}",
                recommendation="Use consistent component library across all prompts"
            ))

        # Check tech stack consistency
        tech_stack_refs = set()
        for prompt_data in prompts:
            constraints = prompt_data.get("constraints", [])
            for constraint in constraints:
                if "React" in constraint or "Vue" in constraint or "Angular" in constraint:
                    tech_stack_refs.add(constraint.split()[0])

        if len(tech_stack_refs) > 1:
            score -= 3
            issues.append(Issue(
                category="consistency",
                severity="medium",
                prompt_step=None,
                description=f"Multiple framework references: {', '.join(tech_stack_refs)}",
                recommendation="Ensure consistent framework across prompts"
            ))

        # Check business intent alignment
        business_intent = self.prd.get("business_intent", {})
        value_prop = business_intent.get("value_proposition", "").lower()

        # Check if any prompt mentions the core value proposition
        intent_found = False
        for prompt_data in prompts:
            prompt = prompt_data.get("prompt", "").lower()
            # Simple check: does prompt address key business terms
            if any(term in prompt for term in value_prop.split()[:5] if len(term) > 3):
                intent_found = True
                break

        if not intent_found:
            score -= 2
            issues.append(Issue(
                category="consistency",
                severity="low",
                prompt_step=None,
                description="Business intent not explicitly referenced in prompts",
                recommendation="Consider adding value proposition context to system prompt"
            ))

        details = "Perfect alignment" if score == 25 else f"{len(issues)} consistency issues found"

        return MetricScore(
            score=score,
            max_score=25,
            details=details,
            issues=issues
        )

    def _score_executability(self) -> MetricScore:
        """Score executability metric (0-25)."""
        score = 25
        issues = []

        prompts = self.prompts.get("prompts", [])
        platform = self.prompts.get("metadata", {}).get("target_platform", "generic")

        # Check dependency chain
        prompt_map = {p["step"]: p for p in prompts}
        for prompt_data in prompts:
            step = prompt_data.get("step")
            depends_on = prompt_data.get("depends_on", [])

            # Verify dependencies exist in earlier steps
            for dep in depends_on:
                dep_found = False
                for other in prompts:
                    if other.get("name") == dep and other.get("step", 999) < step:
                        dep_found = True
                        break

                if not dep_found:
                    score -= 5
                    issues.append(Issue(
                        category="executability",
                        severity="critical",
                        prompt_step=step,
                        description=f"Dependency '{dep}' not found in earlier steps",
                        recommendation=f"Add prompt for '{dep}' before step {step} or remove dependency"
                    ))

        # Check platform compatibility
        platform_notes = [p.get("platform_notes", "") for p in prompts]
        if not any(platform_notes):
            score -= 2
            issues.append(Issue(
                category="executability",
                severity="medium",
                prompt_step=None,
                description="No platform-specific optimization notes",
                recommendation=f"Add {platform} platform notes to prompts"
            ))

        # Check for actionable task descriptions
        for prompt_data in prompts:
            prompt = prompt_data.get("prompt", "")
            step = prompt_data.get("step")

            # Check for action verbs
            action_verbs = r'\b(create|build|implement|add|generate|develop|design)\b'
            if not re.search(action_verbs, prompt, re.IGNORECASE):
                score -= 1
                issues.append(Issue(
                    category="executability",
                    severity="medium",
                    prompt_step=step,
                    description=f"Step {step} lacks clear action verb",
                    recommendation="Start prompt with 'Create', 'Build', 'Implement', etc."
                ))

        details = "All prompts executable" if score == 25 else f"{len(issues)} executability issues"

        return MetricScore(
            score=max(0, score),
            max_score=25,
            details=details,
            issues=issues
        )

    def _check_feature_coverage(
        self,
        prompts: List[Dict],
        features: List[Dict],
        priority: str
    ) -> List[Dict[str, Any]]:
        """Check which features are covered in prompts."""
        coverage = []

        all_prompts_text = " ".join([p.get("prompt", "") for p in prompts]).lower()

        for feature in features:
            description = feature.get("description", "").lower()
            feature_id = feature.get("id", "")

            # Extract key terms from feature description
            key_terms = re.findall(r'\b[a-z]{4,}\b', description)

            # Check if any key terms appear in prompts
            covered = False
            for term in key_terms:
                if term in all_prompts_text:
                    covered = True
                    break

            coverage.append({
                "id": feature_id,
                "description": feature.get("description", ""),
                "priority": priority,
                "covered": covered
            })

        return coverage

    def _check_constraint_coverage(
        self,
        prompts: List[Dict],
        constraints: Dict[str, List[str]]
    ) -> float:
        """Calculate constraint coverage ratio."""
        all_prompts_text = " ".join([p.get("prompt", "") for p in prompts]).lower()

        total_constraints = sum(len(v) for v in constraints.values() if v)
        if total_constraints == 0:
            return 1.0

        covered = 0
        for category, constraint_list in constraints.items():
            for constraint in constraint_list:
                constraint_lower = constraint.lower()
                # Check if key terms from constraint appear in prompts
                key_terms = re.findall(r'\b[a-z]{4,}\b', constraint_lower)
                if any(term in all_prompts_text for term in key_terms):
                    covered += 1

        return covered / total_constraints if total_constraints > 0 else 1.0

    def _calculate_approval(self, overall_score: float) -> str:
        """Determine approval status from overall score."""
        if overall_score >= self.APPROVED_THRESHOLD:
            return "APPROVED"
        elif overall_score >= self.CONDITIONAL_MIN:
            return "CONDITIONAL"
        else:
            return "BLOCKED"

    def _generate_recommendations(
        self,
        score: float,
        status: str
    ) -> List[str]:
        """Generate actionable recommendations."""
        recommendations = []

        if status == "APPROVED":
            recommendations.append("Prompt sequence is production-ready")
            recommendations.append("All critical requirements have been addressed")
            recommendations.append("Proceed to export and implementation")
        elif status == "CONDITIONAL":
            recommendations.append("Review all issues and recommendations")
            recommendations.append("Address critical and high-severity issues")
            recommendations.append("Re-run validation after fixes")
        else:  # BLOCKED
            recommendations.append("Significant gaps identified - must fix before proceeding")
            recommendations.append("Focus on missing MUST features and broken dependencies")
            recommendations.append("Consider regenerating prompt sequence")

        # Add score-specific recommendations
        if score >= 95:
            recommendations.append("Excellent quality - minor improvements optional")
        elif score >= 90:
            recommendations.append("Very good quality - ready for implementation")
        elif score >= 85:
            recommendations.append("Good quality - address recommendations for improvement")
        elif score >= 80:
            recommendations.append("Fair quality - review and fix high-severity issues")
        elif score >= 75:
            recommendations.append("Marginal quality - significant improvements needed")

        return recommendations

    def _serialize_metric(self, metric: MetricScore) -> Dict:
        """Serialize metric to dict."""
        return {
            "score": metric.score,
            "max": metric.max_score,
            "details": metric.details,
            "issues": [self._serialize_issue(i) for i in metric.issues]
        }

    def _serialize_issue(self, issue: Issue) -> Dict:
        """Serialize issue to dict."""
        return {
            "category": issue.category,
            "severity": issue.severity,
            "prompt_step": issue.prompt_step,
            "description": issue.description,
            "recommendation": issue.recommendation
        }


def main():
    """CLI entry point for validation."""
    import sys

    if len(sys.argv) < 4:
        print("Usage: python validation_qa.py <prompts.json> <prd.json> <architecture.json>")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        prompts = json.load(f)

    with open(sys.argv[2], 'r', encoding='utf-8') as f:
        prd = json.load(f)

    with open(sys.argv[3], 'r', encoding='utf-8') as f:
        architecture = json.load(f)

    validator = ValidationQA(prompts, prd, architecture)
    result = validator.validate()

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
