from dataclasses import dataclass


@dataclass
class QualityReport:
    score: int
    status: str
    issues: list[str]
    recommendations: list[str]


class AstroQualityDirector:

    def evaluate(self, prompt: str) -> QualityReport:
        issues = []
        recommendations = []

        text = prompt.strip()

        if len(text) < 20:
            issues.append("Description is too short.")
            recommendations.append(
                "Add details about the scene, subject and action."
            )

        if len(text) > 4000:
            issues.append("Description is too long.")

        if not any(word in text.lower() for word in (
            "camera", "shot", "close-up", "wide shot",
            "cinematic", "لقطة", "كاميرا", "مشهد"
        )):
            recommendations.append(
                "Consider adding camera and framing instructions."
            )

        score = 100 - (len(issues) * 25)
        score = max(0, score)

        status = "ready" if score >= 75 else "needs_improvement"

        return QualityReport(
            score=score,
            status=status,
            issues=issues,
            recommendations=recommendations
        )


quality_director = AstroQualityDirector()
