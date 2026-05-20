from fastapi import FastAPI
from app.core.database import Base, engine,SessionLocal
from app.models.log_event import LogEvent
from app.services.parser import parse_log


from sqlalchemy.orm import Session


app = FastAPI()

Base.metadata.create_all(bind=engine)

import re


def parse_log(raw_log: str):

    pattern = r"(\d{2}:\d{2})\s(.+)"

    match = re.match(pattern, raw_log)

    if not match:
        return None

    timestamp = match.group(1)

    message = match.group(2)

    severity = "info"

    if "error" in message.lower():
        severity = "error"

    elif "fail" in message.lower():
        severity = "critical"

    service = "unknown"

    if "checkout-service" in message:
        service = "checkout-service"

    elif "payment-service" in message:
        service = "payment-service"

    return {
        "timestamp": timestamp,
        "service": service,
        "severity": severity,
        "message": message
    }


@app.post("/ingest")
def ingest_logs(logs: list[str]):

    db: Session = SessionLocal()

    inserted = []

    for raw_log in logs:

        parsed = parse_log(raw_log)

        if not parsed:
            continue

        log_event = LogEvent(**parsed)

        db.add(log_event)

        inserted.append(parsed)

    db.commit()

    return {
        "inserted": len(inserted),
        "logs": inserted
    }


@app.get("/logs")

def get_logs():

    db: Session = SessionLocal()

    logs = db.query(LogEvent).all()

    return logs



@app.get("/")
def root():
    return {
        "message": "Incident Response Platform API"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }

