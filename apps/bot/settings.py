from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    # Bot Core
    BOT_PREFIX: str = "."
    BOT_NAME: str = "Leon"
    BOT_DESCRIPTION: str = "Autonomous AI assistant across platforms."
    BOT_AUTHOR: str = "Hi-kue"

    # Discord
    DISCORD_BOT_TOKEN: Optional[str] = None

    # Bluesky
    BLUESKY_HANDLE: Optional[str] = None
    BLUESKY_PASSWORD: Optional[str] = None

    # Twitter / X
    TWITTER_API_KEY: Optional[str] = None
    TWITTER_API_SECRET: Optional[str] = None
    TWITTER_ACCESS_TOKEN: Optional[str] = None
    TWITTER_ACCESS_SECRET: Optional[str] = None

    # Mastodon
    MASTODON_ACCESS_TOKEN: Optional[str] = None
    MASTODON_API_BASE_URL: Optional[str] = None

    # AI & Services
    DATABASE_URL: Optional[str] = None
    LLM_PROVIDER: str = "ollama"  # ollama | openrouter | gemini
    DEFAULT_MODEL: str = "llama3"
    TTS_ENGINE: str = "kokoro"  # qwen3 | kokoro

    API_URL: Optional[str] = None
    API_ENV: str = "dev"  # dev | staging | prod

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


settings = Settings()
