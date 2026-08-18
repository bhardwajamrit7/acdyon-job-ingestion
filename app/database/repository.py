import json

from app.database.db import get_connection
from app.models import Job


def upsert_jobs(jobs: list[Job]) -> int:
    inserted = 0

    with get_connection() as connection:
        for job in jobs:
            cursor = connection.execute(
                """
                INSERT INTO jobs (
                    source,
                    external_id,
                    title,
                    company,
                    location,
                    description,
                    tags,
                    apply_url,
                    job_url,
                    posted_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(source, external_id)
                DO UPDATE SET
                    title = excluded.title,
                    company = excluded.company,
                    location = excluded.location,
                    description = excluded.description,
                    tags = excluded.tags,
                    apply_url = excluded.apply_url,
                    job_url = excluded.job_url,
                    posted_at = excluded.posted_at
                """,
                (
                    job.source,
                    job.external_id,
                    job.title,
                    job.company,
                    job.location,
                    job.description,
                    json.dumps(job.tags),
                    job.apply_url,
                    job.job_url,
                    job.posted_at.isoformat() if job.posted_at else None,
                ),
            )

            if cursor.rowcount:
                inserted += 1

    return inserted


def get_jobs(limit: int = 100) -> list[dict]:
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT *
            FROM jobs
            ORDER BY posted_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [dict(row) for row in rows]