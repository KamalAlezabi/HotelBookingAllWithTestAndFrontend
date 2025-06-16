from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database.database import get_db
from app.schemas.schemas import RatingCreate, RatingOut
from app.crud.crud import rate_hotel, get_ratings_for_hotel
from app.models.models import User

def get_current_user():
    return User(id=1)

router = APIRouter(
prefix="/ratings",
    tags=["Ratings"])
#without tags and prefix the following line code can be written as
#@router.post("/ratings/", response_model=RatingOut)

@router.post("/", response_model=RatingOut)
def create_rating(
    rating: RatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return rate_hotel(db, current_user.id, rating)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/hotels/{hotel_id}/ratings", response_model=List[RatingOut])
def read_ratings(hotel_id: int, db: Session = Depends(get_db)):
    return get_ratings_for_hotel(db, hotel_id)