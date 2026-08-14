from fastapi import FastAPI

from database import engine
from base import Base

from models.classroom import Classroom
from models.student import Student

from routers.student import router as student_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(student_router)