from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .controllers.issues_controller import router as issues_router
from .db import get_issues_collection, init_db, close_db
from .utils.indexing import ensure_issue_indexes

app = FastAPI(title="Issue Tracker API", version="1.0.0")

# CORS (tweak origins as needed for your frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    col = get_issues_collection()
    await ensure_issue_indexes(col)

app.include_router(issues_router)

@app.get("/health")
async def health():
    return {"ok": True}
