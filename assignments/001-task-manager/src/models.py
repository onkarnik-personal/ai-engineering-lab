from pydantic import BaseModel
from typing import Optional

class AddTask(BaseModel):
    id: int
    taskName: str
    taskContent: str

class TaskById(BaseModel):
    id: int

class UpdateTask(BaseModel):
    taskName: Optional[str] = None
    taskContent: Optional[str] = None