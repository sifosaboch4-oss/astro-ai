from dataclasses import dataclass
from backend.core.config import astro_config


@dataclass
class ModelProvider:
    name: str
    tasks: tuple
    enabled: bool = False


class AstroRouter:
    def __init__(self):
        status = astro_config.provider_status()

        self.providers = {
            "openai": ModelProvider(
                name="OpenAI",
                tasks=("planning", "text", "analysis"),
                enabled=status["openai"]
            ),
            "anthropic": ModelProvider(
                name="Claude",
                tasks=("planning", "text", "analysis"),
                enabled=status["anthropic"]
            ),
            "google": ModelProvider(
                name="Gemini",
                tasks=("planning", "text", "analysis"),
                enabled=status["gemini"]
            ),
            "video": ModelProvider(
                name="Video Engine",
                tasks=("video",),
                enabled=status["runway"]
            ),
        }

    def available_providers(self, task):
        return [
            provider.name
            for provider in self.providers.values()
            if provider.enabled and task in provider.tasks
        ]

    def status(self):
        return {
            "engine": "ASTRO CORE",
            "router": "ready",
            "connected_providers": [
                provider.name
                for provider in self.providers.values()
                if provider.enabled
            ],
            "provider_status": astro_config.provider_status()
        }


astro_router = AstroRouter()
