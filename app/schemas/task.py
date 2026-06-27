from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="The title of the task")
    description: Optional[str] = Field(None, max_length=1000, description="Detailed description of the task")
    completed: bool = Field(default=False, description="Completion status of the task")
    due_date: Optional[datetime] = Field(None, description="Due date and time for the task")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100, description="The title of the task")
    description: Optional[str] = Field(None, max_length=1000, description="Detailed description of the task")
    completed: Optional[bool] = Field(None, description="Completion status of the task")
    due_date: Optional[datetime] = Field(None, description="Due date and time for the task")

class TaskInDBBase(TaskBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class Task(TaskInDBBase):
    pass

class TaskPagination(BaseModel):
    items: List[Task]
    total: int
    page: int
    size: int
    pages: int
