from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field


app = FastAPI(title="Task API", version="0.1.0")


# 内存存储
tasks: dict[int, dict] = {}
next_id = 1


# Pydantic 模型
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None
    completed: bool = False


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    global next_id
    task_data = {
        "id": next_id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
    }
    tasks[next_id] = task_data
    next_id += 1
    return task_data


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.get("/tasks", response_model=list[TaskResponse])
def list_tasks(
    completed: bool | None = Query(default=None, description="按完成状态筛选"),
    limit: int = Query(default=10, ge=1, le=100),
):
    result = list(tasks.values())
    if completed is not None:
        result = [t for t in result if t["completed"] == completed]
    return result[:limit]