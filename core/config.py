import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    MODEL_FAMILY: str = os.getenv("MODEL_FAMILY", "openai")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    CLAUDE_MODEL: str = os.getenv("CLAUDE_MODEL", "claude-3-haiku-20240307")
    APP_HOST: str = os.getenv("APP_HOST", "127.0.0.1")
    APP_PORT: int = int(os.getenv("APP_PORT", "8000"))

settings = Settings()
