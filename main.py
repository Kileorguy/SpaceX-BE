from fastapi import FastAPI

from database import Base, engine
from models import models
from routers import launch, landing

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(launch.router)
app.include_router(landing.router)
@app.get("/")
def root():
    return {"message": "FastAPI is running"}
