from dataclasses import dataclass
from datetime import datetime


@dataclass
class Job:
    source: str
    external_id: str
    title: str
    company: str
    location: str | None
    description: str
    tags: list[str]
    apply_url: str
    job_url: str
    posted_at: datetime | None