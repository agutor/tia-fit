from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from database import create_db_and_tables, get_session
from models import DailyLog
from datetime import date

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/logs/", response_model=DailyLog)
def create_log(log: DailyLog, session: Session = Depends(get_session)):
    # Lógica simple de rewards (ejemplo hardcodeado)
    if log.calories <= 2000 and log.protein >= 140:
        log.goals_met = True
    
    session.add(log)
    session.commit()
    session.refresh(log)
    return log

@app.get("/logs/{log_date}", response_model=DailyLog)
def get_log(log_date: date, session: Session = Depends(get_session)):
    log = session.get(DailyLog, log_date)
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log

@app.get("/logs/", response_model=list[DailyLog])
def read_logs(offset: int = 0, limit: int = 30, session: Session = Depends(get_session)):
    logs = session.exec(select(DailyLog).offset(offset).limit(limit)).all()
    return logs