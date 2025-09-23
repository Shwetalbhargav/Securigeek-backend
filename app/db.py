# app/db.py
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConfigurationError, ServerSelectionTimeoutError
from app.config import settings

_client: Optional[AsyncIOMotorClient] = None

def get_client() -> AsyncIOMotorClient:
    """
    Lazily create and reuse a single Motor client.
    Raises a clear error if MONGODB_URI is missing.
    """
    global _client
    if _client is None:
        if not settings.mongodb_uri:
            raise RuntimeError("MONGODB_URI is not set. Check your .env file.")
        _client = AsyncIOMotorClient(
            settings.mongodb_uri,
            serverSelectionTimeoutMS=5000,   # faster fail if cluster unreachable
        )
    return _client

def get_db():
    return get_client()[settings.mongodb_db]

def get_issues_collection():
    return get_db()[settings.issues_collection]

async def init_db() -> None:
    """
    Call this on FastAPI startup to validate connectivity once.
    """
    try:
        # ping admin to ensure client is connected and credentials are valid
        await get_client().admin.command("ping")
    except (ConfigurationError, ServerSelectionTimeoutError) as e:
        # surface a clear error during startup
        raise RuntimeError(f"MongoDB connection failed: {e}") from e

async def close_db() -> None:
    """
    Call this on shutdown to close sockets cleanly.
    """
    global _client
    if _client is not None:
        _client.close()
        _client = None

        
