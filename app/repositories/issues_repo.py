from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from motor.motor_asyncio import AsyncIOMotorCollection
from pymongo import ReturnDocument
from app.models import IssueCreate, IssueUpdate, IssueDB

class IssuesRepository:
    def __init__(self, col: AsyncIOMotorCollection):
        self.col = col

    async def _get_next_id(self) -> int:
        """
        Simple auto-increment counter using a separate 'counters' collection.
        This avoids race conditions for integer ids.
        """
        counters = self.col.database["counters"]
        doc = await counters.find_one_and_update(
            {"_id": "issues"},
            {"$inc": {"seq": 1}},
            upsert=True,
            return_document=ReturnDocument.AFTER,
        )
        return int(doc["seq"])

    async def create(self, payload: IssueCreate) -> IssueDB:
        now = datetime.now(timezone.utc)
        new_id = await self._get_next_id()
        doc = {
            "id": new_id,
            "title": payload.title,
            "description": payload.description,
            "status": payload.status,
            "priority": payload.priority,
            "assignee": payload.assignee,
            "createdAt": now,
            "updatedAt": now,
        }
        await self.col.insert_one(doc)
        return IssueDB(**doc)

    async def get_by_id(self, id_: int) -> Optional[IssueDB]:
        doc = await self.col.find_one({"id": id_})
        return IssueDB(**doc) if doc else None

    async def delete(self, id_: int) -> bool:
        res = await self.col.delete_one({"id": id_})
        return res.deleted_count == 1

    async def update(self, id_: int, payload: IssueUpdate) -> Optional[IssueDB]:
        updates: Dict[str, Any] = {k: v for k, v in payload.model_dump(exclude_unset=True).items()}
        updates["updatedAt"] = datetime.now(timezone.utc)
        doc = await self.col.find_one_and_update(
            {"id": id_},
            {"$set": updates},
            return_document=ReturnDocument.AFTER,
        )
        return IssueDB(**doc) if doc else None

    async def list(
        self,
        *,
        q: Optional[str] = None,           # title search
        status: Optional[str] = None,
        priority: Optional[str] = None,
        assignee: Optional[str] = None,
        page: int = 1,
        page_size: int = 20,
        order_desc: bool = True,           # updatedAt ordering
    ) -> Tuple[List[IssueDB], int]:
        filters: Dict[str, Any] = {}
        if status: filters["status"] = status
        if priority: filters["priority"] = priority
        if assignee: filters["assignee"] = assignee

        cursor = None
        if q:
            # text search on title; requires text index
            filters["$text"] = {"$search": q}

        sort = [("updatedAt", -1 if order_desc else 1)]
        skip = (max(page, 1) - 1) * page_size
        cursor = self.col.find(filters).sort(sort).skip(skip).limit(page_size)

        items = [IssueDB(**d) async for d in cursor]
        total = await self.col.count_documents(filters)
        return items, total
