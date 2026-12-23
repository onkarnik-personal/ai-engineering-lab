from pydantic import BaseModel, field_validator
from datetime import datetime

class AddTask(BaseModel):
    id: int
    task_name: str
    task_content: str
    time_stamp: datetime = datetime.now()

class TaskById(BaseModel):
    id: int

class UpdateTask(BaseModel):
    task_name: str | None = None
    task_content: str | None = None
    time_stamp: datetime = datetime.now()

    @field_validator("task_name", "task_content")
    @staticmethod
    def reject_explicit_null(value: str | None):
        if value is None:
            raise ValueError("Field cannot be null")
        return value