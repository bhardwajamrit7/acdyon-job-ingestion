import logging
from datetime import datetime

import requests

from app.models import Job


logger = logging.getLogger(__name__)

REMOTE_OK_API_URL = "https://remoteok.com/api"


class RemoteOKClient:
    def __init__(self, timeout: int = 10, max_retries: int = 3):
        self.timeout = timeout
        self.max_retries = max_retries

    def fetch_jobs(self) -> list[Job]:
        last_error = None

        for attempt in range(1, self.max_retries + 1):
            try:
                response = requests.get(
                    REMOTE_OK_API_URL,
                    timeout=self.timeout,
                    headers={
                        "User-Agent": "ACDYON-Job-Ingestion/1.0"
                    },
                )

                response.raise_for_status()

                data = response.json()

                if not isinstance(data, list):
                    raise ValueError(
                        "Remote OK API returned an unexpected response format."
                    )

                return self._parse_jobs(data)

            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                logger.warning(
                    "Remote OK request failed (attempt %s/%s): %s",
                    attempt,
                    self.max_retries,
                    exc,
                )

        raise RuntimeError(
            f"Remote OK ingestion failed after {self.max_retries} attempts"
        ) from last_error

    def _parse_jobs(self, data: list) -> list[Job]:
        jobs = []

        for record in data:
            if not isinstance(record, dict) or "id" not in record:
                continue

            posted_at = None

            if record.get("date"):
                try:
                    posted_at = datetime.fromisoformat(
                        record["date"].replace("Z", "+00:00")
                    )
                except (TypeError, ValueError):
                    logger.warning(
                        "Invalid date for Remote OK job %s",
                        record.get("id"),
                    )

            jobs.append(
                Job(
                    source="remoteok",
                    external_id=str(record["id"]),
                    title=str(record.get("position") or "").strip(),
                    company=str(record.get("company") or "").strip(),
                    location=(
                        str(record["location"]).strip()
                        if record.get("location")
                        else None
                    ),
                    description=str(
                        record.get("description") or ""
                    ).strip(),
                    tags=[
                        str(tag).strip()
                        for tag in record.get("tags", [])
                        if tag
                    ],
                    apply_url=str(
                        record.get("apply_url") or ""
                    ).strip(),
                    job_url=str(
                        record.get("url") or ""
                    ).strip(),
                    posted_at=posted_at,
                )
            )

        if not jobs:
            raise ValueError("Remote OK returned no valid jobs.")

        return jobs