
from datetime import datetime
from typing import Optional, Literal

from pydantic import BaseModel, Field


class TaskRequest(BaseModel):
    task: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Description of the workflow task",
    )


class TaskResponse(BaseModel):
    task_id: str
    task: str
    status: Literal["pending", "running", "completed", "failed"]
    message: str
    created_at: datetime


class TaskResult(BaseModel):
    task_id: str
    status: str
    result: Optional[str] = None
    error: Optional[str] = None
