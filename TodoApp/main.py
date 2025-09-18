from fastapi import FastAPI,Depends,HTTPException,Path,status
from sqlalchemy.orm import Session
from typing import Annotated
from models import Todos
from database import engine,SessionLocal
import models

from database import engine

from routers import auth,todos,admin,users

app=FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)
