from fastapi import FastAPI
from src.infrastructure.api.routes import router

app = FastAPI()

app.include_router(router)