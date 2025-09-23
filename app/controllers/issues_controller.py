from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from app.db import get_issues_collection
from app.repositories.issues_repo import IssuesRepository
from app.models import IssueCreate, IssueUpdate, IssueDB

router = APIRouter(prefix="/issues", tags=["issues"])

def get_repo() -> IssuesRepository:
    col = get_issues_collection()
    return IssuesRepository(col)

@router.post("", response_model=IssueDB, status_code=201)
async def create_issue(payload: IssueCreate, repo: IssuesRepository = Depends(get_repo)):
    return await repo.create(payload)

@router.get("/{issue_id}", response_model=IssueDB)
async def get_issue(issue_id: int, repo: IssuesRepository = Depends(get_repo)):
    issue = await repo.get_by_id(issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue

@router.put("/{issue_id}", response_model=IssueDB)
async def update_issue(issue_id: int, payload: IssueUpdate, repo: IssuesRepository = Depends(get_repo)):
    updated = await repo.update(issue_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Issue not found")
    return updated

@router.delete("/{issue_id}", status_code=204)
async def delete_issue(issue_id: int, repo: IssuesRepository = Depends(get_repo)):
    ok = await repo.delete(issue_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Issue not found")

@router.get("", response_model=List[IssueDB])
async def list_issues(
    q: Optional[str] = Query(default=None, description="Search in title"),
    status: Optional[str] = None,
    priority: Optional[str] = None,
    assignee: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
    repo: IssuesRepository = Depends(get_repo),
):
    items, _total = await repo.list(
        q=q, status=status, priority=priority, assignee=assignee, page=page, page_size=page_size
    )
    return items
