from fastapi import FastAPI

from app.database import Base, engine
from app.routers.users import router as user_router

app = FastAPI(
    title="FastAPI CRUD with Redis",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(user_router)


@app.get("/")
def home():
    return {
        "message": "FastAPI CRUD API is Running"
    }