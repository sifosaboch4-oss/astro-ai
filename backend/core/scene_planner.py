from dataclasses import dataclass


@dataclass
class Scene:
    scene_number: int
    title: str
    description: str
    camera: str
    lighting: str
    transition: str
    duration_seconds: int


class AstroScenePlanner:

    def create_plan(self, prompt: str, total_duration: int = 10):
        if not prompt or not prompt.strip():
            raise ValueError("Video description is required")

        if total_duration not in (5, 10, 15):
            raise ValueError("Unsupported video duration")

        story = prompt.strip()

        scene_templates = [
            {
                "title": "Opening — Establishing Shot",
                "description": (
                    f"Introduce the setting and main subject: {story}. "
                    "Establish the atmosphere and visual context."
                ),
                "camera": "Wide cinematic establishing shot with a slow push-in.",
                "lighting": "Atmospheric lighting with clear subject separation.",
                "transition": "Smooth cinematic fade."
            },
            {
                "title": "Development — Main Action",
                "description": (
                    f"Develop the central action: {story}. "
                    "Show meaningful movement and visual progression."
                ),
                "camera": "Dynamic tracking shot with controlled camera movement.",
                "lighting": "Directional lighting emphasizing movement and depth.",
                "transition": "Continuous motion match cut."
            },
            {
                "title": "Climax — Final Moment",
                "description": (
                    f"Deliver the visual climax and conclusion of: {story}. "
                    "End with a memorable cinematic composition."
                ),
                "camera": "Dramatic close-up followed by a final wide composition.",
                "lighting": "Dramatic cinematic lighting with a strong final silhouette.",
                "transition": "Smooth final fade-out."
            }
        ]

        base_duration = total_duration // 3
        remainder = total_duration % 3

        scenes = []

        for index, template in enumerate(scene_templates):
            duration = base_duration + (1 if index < remainder else 0)

            scenes.append(
                Scene(
                    scene_number=index + 1,
                    title=template["title"],
                    description=template["description"],
                    camera=template["camera"],
                    lighting=template["lighting"],
                    transition=template["transition"],
                    duration_seconds=duration
                )
            )

        return {
            "engine": "ASTRO CINEMATIC SCENE PLANNER",
            "total_duration": total_duration,
            "scene_count": len(scenes),
            "scenes": [
                {
                    "scene_number": scene.scene_number,
                    "title": scene.title,
                    "description": scene.description,
                    "camera": scene.camera,
                    "lighting": scene.lighting,
                    "transition": scene.transition,
                    "duration_seconds": scene.duration_seconds
                }
                for scene in scenes
            ]
        }


scene_planner = AstroScenePlanner()
