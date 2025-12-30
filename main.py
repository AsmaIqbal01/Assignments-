from fastapi import FastAPI, HTTPException
from typing import List
from models import Todo
from database import todos

app = FastAPI(title="Todo List APi")

@app.get("/")
def read_root():
    return {"message":"welcome to the Todo List API"}



@app.post("/todos/",response_model=Todo)
def create_todo(todo: Todo):
    todo.id = len(todos) + 1
    todos.append(todo)
    return todo

@app.get("/todos/",response_model=List[Todo])
def get_todos():
    return todos

@app.get("/todos/{todo_id}",response_model=Todo)
def get_todo(todo_id : int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail= "Todo not found")

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id:int, updated_todo:Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            updated_todo.id=todo_id
            todos[index]=updated_todo
            return updated_todo
        
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id : int):
    for index, todo in enumerate(todos):
        if todo_id == todo_id:
            todos.pop(index)
            return{"message":"Todo deleted successfully"}
        
    raise HTTPException(status_code=404, detail="Todo not found")
