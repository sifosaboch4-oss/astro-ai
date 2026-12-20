from dataclasses import dataclass
from core.config import astro_config


@dataclass
class ModelProvider:
    name: str
    tasks: tuple
    enabled: bool = False


class AstroRouter:

    PRIORITY = {
        "planning": ("anthropic", "google", "openai"),
        "text": ("anthropic", "google", "openai"),
        "analysis": ("google", "anthropic", "openai"),
        "video": ("video",)
    }

    def __init__(self):
        self.providers = {
            "openai": ModelProvider(
                "OpenAI",
                ("planning", "text", "analysis"),
                bool(astro_config.OPENAI_API_KEY)
            ),
            "anthropic": ModelProvider(
                "Claude",
                ("planning", "text", "analysis"),
                bool(astro_config.ANTHROPIC_API_KEY)
            ),
            "google": ModelProvider(
                "Gemini",
                ("planning", "text", "analysis"),
                bool(astro_config.GEMINI_API_KEY)
            ),
            "video": ModelProvider(
                "Video Engine",
                ("video",),
                bool(astro_config.RUNWAY_API_KEY)
            )
        }

    def available_providers(self, task):
        return [
            provider.name
            for provider in self.providers.values()
            if provider.enabled and task in provider.tasks
        ]

    def select_provider(self, task, preferred=None):
        if task not in self.PRIORITY:
            return None

        order = list(self.PRIORITY[task])

        if preferred in order:
            order.remove(preferred)
            order.insert(0, preferred)

        for provider_id in order:
            provider = self.providers[provider_id]

            if provider.enabled and task in provider.tasks:
                return {
                    "id": provider_id,
                    "name": provider.name,
                    "fallback": provider_id != order[0]
                }

        return None

    def status(self):
        configured = {
            key: provider.enabled
            for key, provider in self.providers.items()
        }

        return {
            "engine": "ASTRO CORE",
            "router": "ready",
            "configured_providers": [
                provider.name
                for provider in self.providers.values()
                if provider.enabled
            ],
            "provider_status": {
                "openai": configured["openai"],
                "anthropic": configured["anthropic"],
                "gemini": configured["google"],
                "runway": configured["video"],
                "google_cloud": bool(
                    astro_config.GOOGLE_CLOUD_PROJECT
                )
            },
            "note": "Configured keys do not guarantee API availability."
        }


astro_router = AstroRouter()
