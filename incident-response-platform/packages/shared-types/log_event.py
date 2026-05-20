from pydantic import BaseModel

class LogEvent(BaseModel):
    timestamp: str
    service: str
    severity: str
    message: str