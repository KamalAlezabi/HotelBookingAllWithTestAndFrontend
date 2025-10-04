from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app.auth import get_current_user
from app.models.models import User,Booking
from app.schemas.schemas import BookingCreate, BookingOut, RoomOut
from app.crud.crud import create_booking, get_available_rooms as get_rooms_crud
from app.database.database import get_db

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)
#kkkkkk

@router.get("/hotels/{hotel_id}/available-rooms", response_model=List[RoomOut])
def get_available_rooms_endpoint(
    hotel_id: int,
    check_in: date,
    check_out: date,
    db: Session = Depends(get_db)
):
    return get_rooms_crud(db, hotel_id, check_in, check_out)

@router.post("/", response_model=BookingOut)
def book_room(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        booking_data = booking.dict()
        booking_data["user_id"] = current_user.id  #  inject user_id
        return create_booking(db, booking_data)    #  pass dict directly
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/my-bookings", response_model=List[BookingOut])
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Booking).filter(Booking.user_id == current_user.id).all()

