from fastapi import FastAPI, Depends, HTTPException, Header, status, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import List, Optional
from . import models, schemas, database, auth
from datetime import datetime

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme)):
    user = auth.verify_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return user

def get_correlation_id(correlation_id: Optional[str] = Header(None)):
    if not correlation_id:
        raise HTTPException(status_code=400, detail="Missing correlation_id header")
    return correlation_id

@app.post("/tasks", response_model=schemas.Task, status_code=201)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db), user=Depends(get_current_user), correlation_id=Depends(get_correlation_id)):
    db_task = models.Task(**task.dict(), owner_id=user.id, last_request_timestamp=task.request_timestamp)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.get("/tasks", response_model=List[schemas.Task])
def list_tasks(db: Session = Depends(get_db), user=Depends(get_current_user), correlation_id=Depends(get_correlation_id)):
    return db.query(models.Task).filter(models.Task.owner_id == user.id).all()

@app.get("/tasks/{task_id}", response_model=schemas.Task)
def get_task(task_id: int, db: Session = Depends(get_db), user=Depends(get_current_user), correlation_id=Depends(get_correlation_id)):
    task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=schemas.Task)
def update_task(task_id: int, update: schemas.TaskUpdate, db: Session = Depends(get_db), user=Depends(get_current_user), correlation_id=Depends(get_correlation_id)):
    task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if update.request_timestamp <= task.last_request_timestamp:
        raise HTTPException(status_code=409, detail="Outdated request_timestamp")
    for field, value in update.dict(exclude_unset=True).items():
        setattr(task, field, value)
    task.last_request_timestamp = update.request_timestamp
    db.commit()
    db.refresh(task)
    return task

@app.delete("/tasks/{task_id}", status_code=200)
def delete_task(task_id: int, body: schemas.TaskDelete, db: Session = Depends(get_db), user=Depends(get_current_user), correlation_id=Depends(get_correlation_id)):
    task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if body.request_timestamp <= task.last_request_timestamp:
        raise HTTPException(status_code=409, detail="Outdated request_timestamp")
    db.delete(task)
    db.commit()
    return {"detail": "Deleted"}
