from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from database import Base, engine
from models import models
from routers import launch, landing, payload

Base.metadata.create_all(bind=engine)

app = FastAPI()
origins = ["http://localhost:3000", "https://yourfrontend.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(launch.router)
app.include_router(landing.router)
app.include_router(payload.router)
@app.get("/")
def root():
    return {"message": "FastAPI is running"}
