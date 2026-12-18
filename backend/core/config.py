import os

class AstroConfig:
    APP_ENV = os.getenv("ASTRO_ENV", "development")

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    RUNWAY_API_KEY = os.getenv("RUNWAY_API_KEY", "")
    GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT", "")

    @classmethod
    def provider_status(cls):
        return {
            "openai": bool(cls.OPENAI_API_KEY),
            "anthropic": bool(cls.ANTHROPIC_API_KEY),
            "gemini": bool(cls.GEMINI_API_KEY),
            "runway": bool(cls.RUNWAY_API_KEY),
            "google_cloud": bool(cls.GOOGLE_CLOUD_PROJECT),
        }

astro_config = AstroConfig()
