from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.controllers.issues_controller import router as issues_router
from app.db import get_issues_collection, init_db, close_db
from app.utils.indexing import ensure_issue_indexes


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    col = get_issues_collection()
    await ensure_issue_indexes(col)

    yield  # <-- the app runs here

    # Shutdown
    await close_db()


app = FastAPI(
    title="Issue Tracker API",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS (tweak origins as needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

# Routers
app.include_router(issues_router)

@app.get("/health")
async def health():
    return {"ok": True}
