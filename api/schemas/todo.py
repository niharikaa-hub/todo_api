from pydantic import BaseModel,Field
from typing import Optional
from tortoise.contrib.pydantic import pydantic_model_creator
from api.models.todo import Todo
from datetime import date


GetTodo=pydantic_model_creator(Todo,name="Todo")

class PostTodo(BaseModel):
    task:str=Field(...,max_length=100)
    done:bool=False
    priority: str
    due_date: date

class PutTodo(BaseModel):
    task: Optional[str] = Field(None, max_length=100)
    done: Optional[bool] = None
    priority: Optional[str] = None
    due_date: Optional[date] = None