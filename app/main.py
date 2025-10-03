from fastapi import FastAPI
from app.routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Emotion to Music API")

origins = [
    "http://localhost:5173",  # frontend origin
    "http://127.0.0.1:5173",  # in case browser uses this
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # allow your frontend
    allow_credentials=True,
    allow_methods=["*"],            # allow all methods (GET, POST, etc.)
    allow_headers=["*"],            # allow all headers
)


app.include_router(router)

