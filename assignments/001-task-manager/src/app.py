from fastapi import FastAPI, HTTPException
from models import AddTask, TaskById, UpdateTask
from exceptions import DuplicateExeption
import json

app = FastAPI()

taskDict = {}

@app.post("/task")
def addTask(task: AddTask):

    if taskDict.get(task.id):
        raise DuplicateExeption(f"Task with id:{task.id} already exists!")

    result = taskDict[task.id] = task.model_dump()
    return result


@app.get("/task")
def listAllTask():
    tasks = list(taskDict.values())

    return tasks


@app.get("/task/{id}")
def getTaskById(id: int):
    print('task id:', id)
    print('taskDict :', taskDict) 
    res = taskDict.get(id)
    print('res:', res)
    if not res:
        raise HTTPException( status_code=404 ,detail="Task not found")

    return res


@app.patch("/task/{id}")
def updateTask(id: int, task: UpdateTask):
    existing_task = taskDict.get(id)

    if not existing_task:
        raise HTTPException( status_code=404 ,detail="Task not found")

    taskDict[id] = {**existing_task, **task.model_dump(exclude_unset=True)}

    return taskDict[id]


@app.delete("/task/{id}")
def deleteTask(id: int):
    result = taskDict.pop(id)
    return result
