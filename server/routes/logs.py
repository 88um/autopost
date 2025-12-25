from fastapi import APIRouter, HTTPException
from configs import *

log_router = APIRouter()
@log_router.post("/logs")
def add_log(log: LogModel):
    log = Log(**log.dict())
    db = SessionLocal()
    try:
        db.add(log)
        db.commit()
        return {"message": "Log added successfully"}
    except (IntegrityError, IERROR):
        db.rollback()
        raise HTTPException(status_code=400, detail="Log already exists")

@log_router.get("/logs/{username}")
def get_logs(username: str):
    db = SessionLocal()
    logs = db.query(Log).filter(Log.username == username).all()
    log_strings = [log.log for log in logs]
    return {"logs": log_strings}