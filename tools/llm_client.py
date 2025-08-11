import os

class LLMClient:
    def __init__(self, family: str = "openai", model: str = "gpt-4o-mini"):
        self.family = family
        self.model = model
        self.api_key = os.getenv("OPENAI_API_KEY")

    async def complete(self, prompt: str) -> str:
        return f"[LLM:{self.model}] " + prompt[:200]
