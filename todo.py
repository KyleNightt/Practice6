from fastapi import APIRouter, Path, HTTPException, status, Request, Depends, Form
from fastapi.templating import Jinja2Templates
from model import Todo, TodoItem, TodoItems

# Инициализация роутера и данных
todo_router = APIRouter()
todo_list = []
templates = Jinja2Templates(directory="templates/")

# Маршруты
@todo_router.post("/todo")
async def add_todo(request: Request, item: str = Form(...)):
    todo = Todo(id=len(todo_list) + 1, item=item)
    todo_list.append(todo)
    return templates.TemplateResponse("todo.html", {
        "request": request,
        "todos": todo_list
    })

@todo_router.get("/todo")
async def retrieve_todo(request: Request):
    return templates.TemplateResponse("todo.html", {
        "request": request,
        "todos": todo_list
    })

@todo_router.get("/todo/{todo_id}")
async def get_single_todo(request: Request, todo_id: int = Path(..., title="The ID of the todo to retrieve.")):
    for todo in todo_list:
        if todo.id == todo_id:
            return templates.TemplateResponse("todo.html", {
                "request": request,
                "todo": todo
            })
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo with supplied ID doesn't exist",
    )

# Дополнительные маршруты для управления задачами (опционально)
@todo_router.put("/todo/{todo_id}")
async def update_todo(todo_id: int, todo_item: TodoItem):
    for todo in todo_list:
        if todo.id == todo_id:
            todo.item = todo_item.item
            return {"message": "Todo updated successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")

@todo_router.delete("/todo/{todo_id}")
async def delete_todo(todo_id: int):
    for index, todo in enumerate(todo_list):
        if todo.id == todo_id:
            del todo_list[index]
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")