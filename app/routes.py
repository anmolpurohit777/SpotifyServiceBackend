from fastapi import APIRouter
from app.services.recommendation_service import recommend_songs

router = APIRouter()
# Allow CORS

origins = [
    "http://localhost:5173",  # frontend origin
    "http://localhost:5174",  # frontend origin
    "http://127.0.0.1:5173",  # in case browser uses this
]




@router.get("/recommend")
def get_recommendation(emotion: str):
    print(f"Received emotion: {emotion}")  # debug log
    return recommend_songs(emotion)

