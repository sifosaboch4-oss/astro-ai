from dataclasses import dataclass


@dataclass
class QualityReport:
    score: int
    status: str
    issues: list[str]
    recommendations: list[str]
    analysis: dict


class AstroQualityDirector:

    def evaluate(self, prompt: str) -> QualityReport:
        text = prompt.strip()
        lowered = text.lower()

        if not text:
            raise ValueError("Video description is required")

        issues = []
        recommendations = []
        analysis = {}

        categories = {
            "subject": (
                ["hero", "person", "character", "man", "woman",
                 "شخصية", "رجل", "امرأة", "بطل", "طفل"],
                "Describe the main subject clearly."
            ),
            "action": (
                ["run", "walk", "fight", "fly", "move", "dance",
                 "running", "moving", "يجري", "يمشي", "يقاتل",
                 "يطير", "يتحرك"],
                "Describe what the subject does."
            ),
            "environment": (
                ["city", "forest", "room", "street", "mountain",
                 "ocean", "مدينة", "غابة", "شارع", "جبل", "بحر"],
                "Add details about the environment and background."
            ),
            "camera": (
                ["camera", "shot", "close-up", "wide shot",
                 "tracking", "كاميرا", "لقطة", "تصوير"],
                "Add camera angles and movement."
            ),
            "lighting": (
                ["light", "lighting", "shadow", "sunset", "neon",
                 "إضاءة", "ظلال", "غروب", "نيون"],
                "Describe lighting, shadows and atmosphere."
            ),
            "style": (
                ["cinematic", "realistic", "anime", "fantasy",
                 "scifi", "واقعي", "سينمائي", "أنمي", "خيالي"],
                "Choose a clear visual style."
            )
        }

        weights = {
            "subject": 20,
            "action": 20,
            "environment": 15,
            "camera": 20,
            "lighting": 15,
            "style": 10
        }

        score = 0

        for category, (keywords, recommendation) in categories.items():
            found = any(word in lowered for word in keywords)
            analysis[category] = found

            if found:
                score += weights[category]
            else:
                recommendations.append(recommendation)

        if len(text) < 30:
            issues.append("Description lacks sufficient detail.")

        if len(text) > 4000:
            issues.append("Description is too long.")

        if len(text) >= 150:
            score = min(100, score + 5)

        score = max(0, min(100, score - len(issues) * 5))

        if score >= 80:
            status = "excellent"
        elif score >= 60:
            status = "good"
        elif score >= 40:
            status = "needs_improvement"
        else:
            status = "weak"

        return QualityReport(
            score=score,
            status=status,
            issues=issues,
            recommendations=recommendations,
            analysis=analysis
        )


quality_director = AstroQualityDirector()
