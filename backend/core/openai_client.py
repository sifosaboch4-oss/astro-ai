from openai import AsyncOpenAI
from backend.core.config import astro_config


def get_openai_client():
    if not astro_config.OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is not configured")

    return AsyncOpenAI(api_key=astro_config.OPENAI_API_KEY)


async def generate_text(prompt: str):
    client = get_openai_client()

    response = await client.responses.create(
        model="gpt-6.3-astra",
        input=prompt
    )

    return response.output_text
