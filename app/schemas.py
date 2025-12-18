from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ProjectCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TaskBase(BaseModel):
    title: str
    status: str = "pending"


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "pending"


class TaskUpdate(BaseModel):
    title: str = Field(..., min_length=1)
    status: str
    description: Optional[str] = None

class TaskOut(TaskBase):
    id: int
    project_id: int

    class Config:
        from_attributes = True
