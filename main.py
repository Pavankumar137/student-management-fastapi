from fastapi import FastAPI
from database import engine
from models import Base
from routers import student

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(student.router)







