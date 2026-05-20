from pydantic import BaseModel
from typing import Optional


class LogEventCreate(BaseModel):

    timestamp: str

    service: str

    severity: str

    message: str

    trace_id: Optional[str] = None