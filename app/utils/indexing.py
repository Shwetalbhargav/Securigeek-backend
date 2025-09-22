from motor.motor_asyncio import AsyncIOMotorCollection
from pymongo import ASCENDING, DESCENDING, TEXT

async def ensure_issue_indexes(col: AsyncIOMotorCollection) -> None:
    # 1) updatedAt desc
    await col.create_index([("updatedAt", DESCENDING)], name="idx_issues_updatedAt_desc")

    # 2) title text (for free-text search)
    # If you prefer prefix matching (regex), change to ASCENDING and adjust queries.
    await col.create_index([("title", TEXT)], name="idx_issues_title")

    # 3) combined filter
    await col.create_index(
        [("status", ASCENDING), ("priority", ASCENDING), ("assignee", ASCENDING)],
        name="idx_issues_status_priority_assignee",
    )
