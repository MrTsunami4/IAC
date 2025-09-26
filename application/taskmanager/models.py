from sqlalchemy import Column, Integer, String, Date, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    due_date = Column(Date, nullable=False)
    done = Column(Boolean, default=False)
    last_request_timestamp = Column(DateTime, nullable=False)
    owner_id = Column(Integer, nullable=False)
