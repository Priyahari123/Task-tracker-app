from models import Task
from sqlalchemy.orm import Session

def get_all(db: Session):
    return db.query(Task).all()

def create_task(db: Session, title, description, status):
    db_task = Task(title=title, description=description, status=status)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id, title, description, status):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        task.title = title
        task.description = description
        task.status = status
        db.commit()
        db.refresh(task)
    return task

def delete_task(db: Session, task_id):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
