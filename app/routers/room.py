from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.schemas import RoomCreate, RoomOut
from app.crud.crud import create_room, get_rooms_by_hotel
from typing import List
from app.auth import get_current_user
from app.models.models import User
from app.enums import UserRoleEnum

#To show rooms in Swagger
router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

#@router.post("/", response_model=RoomOut)
#def create_room_endpoint(room: RoomCreate, db: Session = Depends(get_db)):
 #   return create_room(db, room)
# To be activated for sprint 2
#@router.post("/", response_model=RoomOut)
#def create_room_endpoint(
#    room: RoomCreate,
#    db: Session = Depends(get_db),
#    current_user: User = Depends(get_current_user)  #  User must be logged in
#):
#    if current_user.role != UserRoleEnum.MANAGER:
#        raise HTTPException(status_code=403, detail="Only managers can create rooms")
#    return create_room(db, room)

@router.get("/hotels/{hotel_id}/rooms", response_model=List[RoomOut])
def read_rooms(hotel_id: int, db: Session = Depends(get_db)):
    return get_rooms_by_hotel(db, hotel_id)