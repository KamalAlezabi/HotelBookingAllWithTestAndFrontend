from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.schemas import RoomCreate, RoomOut, RoomUpdate
from app.crud.crud import create_room, get_rooms_by_hotel
from typing import List
from app.auth import get_current_user
from app.models.models import User,Room
from app.enums import UserRoleEnum

#To show rooms in Swagger
router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

#@router.post("/", response_model=RoomOut, tags=["Manager Only"])
@router.post("/", response_model=RoomOut)
def create_room_endpoint(
    room: RoomCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # User must be logged in
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can create rooms")
    return create_room(db, room)


@router.get("/hotels/{hotel_id}/rooms", response_model=List[RoomOut])
def read_rooms(hotel_id: int, db: Session = Depends(get_db)):
    return get_rooms_by_hotel(db, hotel_id)

@router.put("/{room_id}", response_model=RoomOut)
def update_room(
    room_id: int,
    updated_room: RoomUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can update rooms")

    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    room.room_number = updated_room.room_number
    room.room_size = updated_room.room_size
    room.num_beds = updated_room.num_beds
    room.bed_size = updated_room.bed_size

    db.commit()
    db.refresh(room)

    return room

@router.delete("/{room_id}")
def delete_room(
    room_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can delete hotels")

    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    db.delete(room)
    db.commit()
    return {"message": f"Room {room.room_number} deleted successfully."}