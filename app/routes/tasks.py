from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

from app.database import SessionLocal
from app.models import Task, Project
from app.dependencies import get_current_user
from app.schemas import TaskCreate, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




@router.post("/project/{project_id}")
def create_task(
    project_id: int,
    task: TaskCreate,  # 👈 BODY
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.user_id == user_id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    new_task = Task(
        title=task.title,
        description=task.description,
        status=task.status,
        project_id=project_id,
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task



@router.get("/project/{project_id}")
def list_tasks(
    project_id: int,
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.user_id == user_id)
        .first()
    )

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    return db.query(Task).filter(Task.project_id == project_id).all()


@router.put("/{task_id}")
def update_task(
    task_id: int,
    task: TaskUpdate,  
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    db_task = (
        db.query(Task)
        .join(Project)
        .filter(Task.id == task_id, Project.user_id == user_id)
        .first()
    )

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db_task.title = task.title
    db_task.status = task.status
    db_task.description = task.description

    db.commit()
    db.refresh(db_task)

    return db_task



@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    task = (
        db.query(Task)
        .join(Project)
        .filter(Task.id == task_id, Project.user_id == user_id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}
