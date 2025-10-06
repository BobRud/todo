from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

with sqlite3.connect('database.db') as connection:
    cursor = connection.cursor()
    
    
    create_table_query = '''
    CREATE TABLE IF NOT EXISTS Tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL
    );
    '''
    cursor.execute(create_table_query)
    
    connection.commit()

    print('database created')


tasks = ['fish-apple', 'goat-mango', "cow-melon"]


# use pydantic here and in the function
#class Tasks(BaseModel):
    #title: str =  None
    #status: bool = False
    
#main page
@app.get("/")
def root():
    return('Hello World we play footy today or tomorrow')

#get all tasks
@app.get('/tasks') #response_model=list[Tasks]
def get_tasks():
    return tasks

#create a task
@app.post("/tasks")
def create_task(item: str):
    tasks.append(item)
    return {"tasks": tasks}

#get a task through id
@app.get("/tasks/{task_id}") #, response_model=Tasks )
def get_task(task_id: int) -> str:
    return {'task': tasks[task_id]}

#edit a task
@app.patch('/tasks/{task_id}')
def edit_task(task_id:int, updated_task:str):
    tasks[task_id] = updated_task
    return {"updated_tasks"}

#delete a task
@app.delete('/tasks/{task_id}')
def delete_task(task_id: int):
    deleted=  tasks.pop(task_id)
    return {'deleted': deleted, 'remaining': tasks}

    

