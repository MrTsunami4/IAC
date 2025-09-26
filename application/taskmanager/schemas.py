from pydantic import BaseModel
from datetime import date, datetime

class TaskBase(BaseModel):
    title: str
    content: str
    due_date: date
    done: bool = False

class TaskCreate(TaskBase):
    request_timestamp: datetime

class TaskUpdate(TaskBase):
    request_timestamp: datetime

class TaskDelete(BaseModel):
    request_timestamp: datetime

class Task(TaskBase):
    id: int
    last_request_timestamp: datetime
    owner_id: int
    class Config:
        orm_mode = True
