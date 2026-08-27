from fastapi import FastAPI
from database import engine
from models import Base
from routers import student,auth

app = FastAPI(
    title="Student Management API",
    description="REST API for managing students and users",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)
app.include_router(student.router)
app.include_router(auth.router)







