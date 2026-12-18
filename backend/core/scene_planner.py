from dataclasses import dataclass


@dataclass
class Scene:
    scene_number: int
    description: str
    duration_seconds: int


class AstroScenePlanner:

    def create_plan(self, prompt: str, total_duration: int = 10):
        if not prompt.strip():
            raise ValueError("Video description is required")

        if total_duration not in (5, 10, 15):
            raise ValueError("Unsupported video duration")

        scene_count = 3
        base_duration = total_duration // scene_count
        remainder = total_duration % scene_count

        scenes = []

        for index in range(scene_count):
            duration = base_duration + (1 if index < remainder else 0)

            scenes.append(
                Scene(
                    scene_number=index + 1,
                    description=prompt.strip(),
                    duration_seconds=duration
                )
            )

        return {
            "engine": "ASTRO SCENE PLANNER",
            "total_duration": total_duration,
            "scene_count": len(scenes),
            "scenes": [
                {
                    "scene_number": scene.scene_number,
                    "description": scene.description,
                    "duration_seconds": scene.duration_seconds
                }
                for scene in scenes
            ]
        }


scene_planner = AstroScenePlanner()
