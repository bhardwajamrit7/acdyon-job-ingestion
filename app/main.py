import logging
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.database.db import initialize_database
from app.database.repository import get_jobs, upsert_jobs
from app.ingestion.remote_ok import RemoteOKClient


logging.basicConfig(level=logging.INFO)

app = FastAPI(title="ACDYON Job Ingestion")

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static",
)


@app.on_event("startup")
def startup() -> None:
    initialize_database()


@app.get("/")
def frontend():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ingest")
def ingest_jobs():
    try:
        jobs = RemoteOKClient().fetch_jobs()
        stored = upsert_jobs(jobs)

        return {
            "status": "success",
            "fetched": len(jobs),
            "stored": stored,
        }

    except Exception as exc:
        logging.exception("Ingestion failed")

        raise HTTPException(
            status_code=502,
            detail="Job source ingestion failed.",
        ) from exc


@app.get("/jobs")
def list_jobs(
    limit: int = Query(default=50, ge=1, le=500)
):
    return get_jobs(limit)