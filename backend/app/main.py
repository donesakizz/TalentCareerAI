from fastapi import FastAPI

from app.database.database import engine
from app.database.database import Base
from app.models.user import User

from app.api.users import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CareerTalent AI",
    version="1.0.0"
)

app.include_router(user_router)

@app.get("/")
def home():
    return {
        "message": "CareerTalent AI Backend is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "OK"
    }