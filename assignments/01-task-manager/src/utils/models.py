from pydantic import BaseModel, field_validator
from typing import Optional

class AddTask(BaseModel):
    id: int
    task_name: str
    task_content: str

class TaskById(BaseModel):
    id: int

class UpdateTask(BaseModel):
    task_name: str | None = None
    task_content: str | None = None

    @field_validator("task_name", "task_content")
    @staticmethod
    def reject_explicit_null(value: str | None):
        if value is None:
            raise ValueError("Field cannot be null")
        return value