from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

class Todo(BaseModel):
    title: str
    description: str = ""
    completed: bool = False

# In-memory database using a dictionary
todos_db: Dict[int, Todo] = {}

# Create a new todo
@app.post("/todos/{todo_id}", response_model=Todo)
async def create_todo(todo_id: int, todo: Todo):
    if todo_id in todos_db:
        raise HTTPException(status_code=400, detail="Todo already exists")
    todos_db[todo_id] = todo
    return todo

# Get all todos
@app.get("/todos", response_model=Dict[int, Todo])
async def read_todos():
    return todos_db

# Get a specific todo
@app.get("/todos/{todo_id}", response_model=Todo)
async def read_todo(todo_id: int):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todos_db[todo_id]

# Update a todo
@app.put("/todos/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, todo: Todo):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    todos_db[todo_id] = todo
    return todo

# Delete a todo
@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    del todos_db[todo_id]
    return {"message": "Todo deleted"}