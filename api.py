from fastapi import FastAPI
from routers.student_router import router as student_router
from config.database import Base, engine
from models.student_model import StudentModel
from routers.user_router import router as user_router

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000",
                   "https://student-frontend-inky.vercel.app"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(student_router)
app.include_router(user_router)


@app.get("/")
def home():
    return {"message": "Student Management API"}