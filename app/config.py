# app/config.py
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    # TIP: keep DB name in env if you ever want to split environments
    mongodb_uri: str = Field(..., env="MONGODB_URI")
    mongodb_db: str = Field("IssueTracker", env="MONGODB_DB")
    issues_collection: str = Field("issues", env="MONGODB_COLLECTION_ISSUES")
    port: int = Field(8000, env="PORT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
