from typing import List, Optional, Tuple
from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

def get(db: Session, id: int) -> Optional[Task]:
    return db.query(Task).filter(Task.id == id).first()

def get_multi(
    db: Session,
    *,
    skip: int = 0,
    limit: int = 100,
    completed: Optional[bool] = None,
    search: Optional[str] = None
) -> Tuple[List[Task], int]:
    query = db.query(Task)
    
    if completed is not None:
        query = query.filter(Task.completed == completed)
        
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            or_(
                Task.title.ilike(search_filter),
                Task.description.ilike(search_filter)
            )
        )
        
    total = query.count()
    items = query.order_by(Task.id.desc()).offset(skip).limit(limit).all()
    return items, total

def create(db: Session, *, obj_in: TaskCreate) -> Task:
    db_obj = Task(
        title=obj_in.title,
        description=obj_in.description,
        completed=obj_in.completed,
        due_date=obj_in.due_date
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, *, db_obj: Task, obj_in: TaskUpdate) -> Task:
    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def remove(db: Session, *, id: int) -> Optional[Task]:
    db_obj = db.query(Task).filter(Task.id == id).first()
    if db_obj:
        db.delete(db_obj)
        db.commit()
    return db_obj
