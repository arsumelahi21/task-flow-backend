from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Project
from app.dependencies import get_current_user
from typing import Optional
from app.schemas import ProjectCreate

router = APIRouter(prefix="/projects", tags=["Projects"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_project(
    project: ProjectCreate,
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    new_project = Project(
        title=project.title,
        description=project.description,
        user_id=user_id,
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project


@router.get("/")
def list_projects(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return db.query(Project).filter(Project.user_id == user_id).all()


@router.get("/{project_id}")
def get_project_by_id(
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
        raise HTTPException(status_code=404, detail="Project not found")

    return project

@router.delete("/{project_id}")
def delete_project(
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

    db.delete(project)
    db.commit()
    return {"message": "Project deleted successfully"}
