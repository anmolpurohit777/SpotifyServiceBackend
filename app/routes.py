from fastapi import APIRouter
from app.services.recommendation_service import recommend_songs

router = APIRouter()

@router.get("/recommend")
def get_recommendation(emotion: str):
    print(f"Received emotion: {emotion}")  # debug log
    return recommend_songs(emotion)

