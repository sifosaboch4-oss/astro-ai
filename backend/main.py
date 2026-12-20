import uuid
from datetime import datetime, timezone
from pathlib import Path

from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.middleware.cors import CORSMiddleware
from starlette.datastructures import UploadFile

from core.orchestrator import astro_orchestrator


async def home(request):
    return JSONResponse({
        "project": "ASTRO AI",
        "engine": "ASTRO CORE",
        "status": "online",
        "message": "Your Imagination. Infinite Creation.",
        "time": datetime.now(timezone.utc).isoformat()
    })


async def health(request):
    return JSONResponse({
        "status": "healthy",
        "backend": "running"
    })


async def create_video_request(request):
    try:
        form = await request.form()

        prompt = str(form.get("prompt", "")).strip()
        style = str(form.get("style", "cinematic"))
        duration = str(form.get("duration", "10"))

        if not prompt:
            return JSONResponse(
                {"error": "Video description is required"},
                status_code=400
            )

        if len(prompt) > 5000:
            return JSONResponse(
                {"error": "Description is too long"},
                status_code=400
            )

        if style not in (
            "cinematic", "realistic", "anime",
            "fantasy", "scifi"
        ):
            return JSONResponse(
                {"error": "Invalid video style"},
                status_code=400
            )

        if duration not in ("5", "10", "15"):
            return JSONResponse(
                {"error": "Invalid video duration"},
                status_code=400
            )

        image = form.get("image")
        image_path = None

        if isinstance(image, UploadFile) and image.filename:
            extension = Path(image.filename).suffix.lower()

            if extension not in (".jpg", ".jpeg", ".png", ".webp"):
                return JSONResponse(
                    {"error": "Unsupported image format"},
                    status_code=400
                )

            content = await image.read(10 * 1024 * 1024 + 1)

            if len(content) > 10 * 1024 * 1024:
                return JSONResponse(
                    {"error": "Image exceeds 10 MB"},
                    status_code=413
                )

            upload_dir = (
                Path(__file__).resolve().parent.parent / "uploads"
            )
            upload_dir.mkdir(parents=True, exist_ok=True)

            filename = f"{uuid.uuid4().hex}{extension}"
            saved_path = upload_dir / filename
            saved_path.write_bytes(content)
            image_path = str(saved_path)

        plan = await astro_orchestrator.process_request(
            prompt=prompt,
            duration=int(duration)
        )

        return JSONResponse({
            "status": "prepared",
            "request_id": uuid.uuid4().hex,
            "project": "ASTRO AI",
            "prompt": prompt,
            "style": style,
            "duration": int(duration),
            "reference_image": image_path,
            "planning": plan,
            "video_generation": plan["video_generation"],
            "message": "Video plan prepared. Real video generation is not connected yet."
        })

    except ValueError as error:
        return JSONResponse(
            {"error": str(error)},
            status_code=400
        )

    except Exception as error:
        print(
            f"ASTRO VIDEO REQUEST ERROR: {type(error).__name__}",
            flush=True
        )
        return JSONResponse(
            {"error": "Unable to prepare video request"},
            status_code=500
        )


async def astro_plan(request):
    try:
        data = await request.json()
        prompt = str(data.get("prompt", "")).strip()
        duration = int(data.get("duration", 10))

        if not prompt:
            return JSONResponse(
                {"error": "Video description is required"},
                status_code=400
            )

        result = await astro_orchestrator.process_request(
            prompt=prompt,
            duration=duration
        )

        return JSONResponse(result)

    except ValueError as error:
        return JSONResponse(
            {"error": str(error)},
            status_code=400
        )


routes = [
    Route("/", home),
    Route("/health", health),
    Route("/api/video-requests", create_video_request, methods=["POST"]),
    Route("/api/astro/plan", astro_plan, methods=["POST"])
]

app = Starlette(
    debug=False,
    routes=routes
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
