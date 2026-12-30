from fastapi import FastAPI
from database import Base,engine
from model.student_model import Student
from fastapi.middleware.cors import CORSMiddleware
from controller.student_controller import router

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],

)


Base.metadata.create_all(engine)

app.include_router(router)


