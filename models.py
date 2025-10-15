import uuid
from sqlalchemy import Column, String
from database import Base

class Task(Base):
    __tablename__ = "tasks"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String)
    description = Column(String)
    status = Column(String)
