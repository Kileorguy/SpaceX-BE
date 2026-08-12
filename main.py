from fastapi import FastAPI

from database import Base, engine
from models import models
from routers import launch

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(launch.router)
@app.get("/")
def root():
    return {"message": "FastAPI is running"}
