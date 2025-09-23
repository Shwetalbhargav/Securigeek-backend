# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from urllib.parse import urlsplit


class Settings(BaseSettings):
    # Load from .env; ignore unexpected keys (like stray lowercase env vars)
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",         # <-- important
        case_sensitive=False,   # <-- helpful on Windows
    )

    mongodb_uri: str = Field(..., env="MONGODB_URI")
    mongodb_db: str = Field("IssueTracker", env="MONGODB_DB")
    issues_collection: str = Field("issues", env="MONGODB_COLLECTION_ISSUES")
    port: int = Field(8000, env="PORT")

settings = Settings()

masked = settings.mongodb_uri.split("@")[-1]  # everything after '@'
print(f"[CONFIG] Using Mongo URI hosts: {masked}")