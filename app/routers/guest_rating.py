from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.database.database import get_db
from app.enums import UserRoleEnum
from app.models.models import User
from app.schemas.schemas import GuestRatingCreate, GuestRatingOut
from app.crud.crud import rate_guest, get_guest_ratings
from typing import List

router = APIRouter(
    prefix="/guests",
    tags=["Ratings"]
)

@router.post("/{guest_id}/rate", response_model=GuestRatingOut)
def rate_guest_endpoint(
    guest_id: int,
    rating: GuestRatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can rate guests")

    return rate_guest(db, current_user.id, guest_id, rating)

@router.get("/{guest_id}/ratings", response_model=List[GuestRatingOut])
def get_guest_ratings_endpoint(
    guest_id: int,
    db: Session = Depends(get_db)
):
    return get_guest_ratings(db, guest_id)
