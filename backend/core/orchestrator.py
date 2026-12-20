from core.router import astro_router
from core.quality import quality_director
from core.scene_planner import scene_planner
from core.openai_client import generate_text


class AstroOrchestrator:

    async def process_request(self, prompt: str, duration: int = 10):

        if not prompt or not prompt.strip():
            raise ValueError("Video description is required")

        quality = quality_director.evaluate(prompt)
        scene_plan = scene_planner.create_plan(prompt, duration)

        ai_planning = {
            "status": "not_configured",
            "result": None
        }

        if astro_router.providers["openai"].enabled:
            try:
                ai_result = await generate_text(
                    "You are ASTRO AI's cinematic scene planner. "
                    "Create a professional scene-by-scene video plan. "
                    "Include visual action, camera movement, lighting, "
                    "transitions and continuity. "
                    f"Requested duration: {duration} seconds. "
                    f"User idea: {prompt}"
                )
                ai_planning = {
                    "status": "success",
                    "result": ai_result
                }
            except Exception as error:
                print(
                    f"ASTRO OPENAI ERROR: {type(error).__name__}: {error}",
                    flush=True
                )
                ai_planning = {
                    "status": "error",
                    "message": f"OpenAI request failed: {type(error).__name__}"
                }

        return {
            "engine": "ASTRO AI ORCHESTRATOR",
            "status": "prepared",
            "quality": {
                "score": quality.score,
                "status": quality.status,
                "issues": quality.issues,
                "recommendations": quality.recommendations,
                "analysis": quality.analysis
            },
            "scene_plan": scene_plan,
            "ai_planning": ai_planning,
            "providers": astro_router.status(),
            "video_generation": {
                "status": "not_connected",
                "message": "A real video generation API is required."
            }
        }


astro_orchestrator = AstroOrchestrator()
