from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from utils.models import AddTask, UpdateTask
from utils.exceptions import ApiException, NotFoundException, DuplicateException

app = FastAPI()

@app.exception_handler(ApiException)
async def exception_handler(request: Request, exc: ApiException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.message}
    )


task_dict = {}

@app.post("/tasks")
def addTask(task: AddTask):
    if task_dict.get(task.id):
        raise DuplicateException()
    result = task_dict[task.id] = task.model_dump()
    return result


@app.get("/tasks")
def listAllTask():
    tasks = list(task_dict.values())
    return tasks


@app.get("/tasks/{id}")
def getTaskById(id: int):
    res = task_dict.get(id)
    if not res:
        raise NotFoundException()

    return res


@app.patch("/tasks/{id}")
def updateTask(id: int, task: UpdateTask):
    existing_task = task_dict.get(id)

    if not existing_task:
        raise NotFoundException()

    task_dict[id] = {**existing_task, **task.model_dump(exclude_unset=True)}

    return task_dict[id]


@app.delete("/tasks/{id}")
def deleteTask(id: int):
    if not task_dict.get(id):
        raise NotFoundException()
    result = task_dict.pop(id)
    return result