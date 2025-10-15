from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    db = next(get_db())
    tasks = crud.get_all(db)
    return templates.TemplateResponse("index.html", {"request": request, "tasks": tasks})

@app.post("/add_task")
async def add_task(request: Request):
    form = await request.form()
    print(form,"form")
    title = form.get("title")
    description = form.get("description")
    status = form.get("status")
    db = next(get_db())
    crud.create_task(db, title, description, status)
    return JSONResponse({"message": "Task added successfully"})

@app.post("/update_task")
async def update_task(request: Request):
    form = await request.form()
    task_id = form.get("id")
    title = form.get("title")
    description = form.get("description")
    status = form.get("status")
    db = next(get_db())
    crud.update_task(db, task_id, title, description, status)
    return JSONResponse({"message": "Task updated successfully"})

@app.post("/delete_task")
async def delete_task(request: Request):
    form = await request.form()
    task_id = form.get("id")
    db = next(get_db())
    crud.delete_task(db, task_id)
    return JSONResponse({"message": "Deleted"})
