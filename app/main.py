from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Emotion to Music API")
app.include_router(router)

