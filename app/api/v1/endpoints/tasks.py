import math
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Task, status_code=status.HTTP_201_CREATED)
def create_task(*, db: Session = Depends(get_db), task_in: schemas.TaskCreate):
    """
    Create a new task.
    """
    return crud.create(db=db, obj_in=task_in)

@router.get("/", response_model=schemas.TaskPagination)
def read_tasks(
    db: Session = Depends(get_db),
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    completed: Optional[bool] = Query(None, description="Filter by task completion status"),
    search: Optional[str] = Query(None, description="Search keyword in task title or description")
):
    """
    Retrieve tasks with pagination, search, and status filtering.
    """
    skip = (page - 1) * size
    items, total = crud.get_multi(
        db, skip=skip, limit=size, completed=completed, search=search
    )
    pages = math.ceil(total / size) if total > 0 else 0
    return schemas.TaskPagination(
        items=items,
        total=total,
        page=page,
        size=size,
        pages=pages
    )

@router.get("/{id}", response_model=schemas.Task)
def read_task(*, db: Session = Depends(get_db), id: int):
    """
    Get a specific task by ID.
    """
    db_obj = crud.get(db=db, id=id)
    if not db_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {id} not found"
        )
    return db_obj

@router.put("/{id}", response_model=schemas.Task)
def update_task(
    *,
    db: Session = Depends(get_db),
    id: int,
    task_in: schemas.TaskUpdate
):
    """
    Update a task.
    """
    db_obj = crud.get(db=db, id=id)
    if not db_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {id} not found"
        )
    return crud.update(db=db, db_obj=db_obj, obj_in=task_in)

@router.delete("/{id}", response_model=schemas.Task)
def delete_task(*, db: Session = Depends(get_db), id: int):
    """
    Delete a task.
    """
    db_obj = crud.get(db=db, id=id)
    if not db_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {id} not found"
        )
    return crud.remove(db=db, id=id)
