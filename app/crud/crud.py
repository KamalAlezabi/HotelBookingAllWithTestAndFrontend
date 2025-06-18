from sqlalchemy.orm import Session
from app.models.models import Booking, Room, Hotel, Rating, User
from app.schemas import schemas
from app.schemas.schemas import RatingCreate, RoomCreate, UserCreate, HotelCreate
from datetime import date
from app.utils.password import hash_password
from app.enums import UserRoleEnum
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
def create_user(db: Session, user: UserCreate):
    hashed_pw = hash_password(user.password)
    db_user = User(
        username=user.username,
        email=user.email,
        password=hashed_pw,
       # To activated in 2nd sprint
       # role=user.role if user.role else UserRoleEnum.USER
        role=UserRoleEnum.USER

    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def create_hotel(db: Session, hotel: HotelCreate):
    new_hotel = Hotel(
        name=hotel.name,
        location=hotel.location,
        features=hotel.features
    )
    db.add(new_hotel)
    db.commit()
    db.refresh(new_hotel)
    return new_hotel

def create_room(db: Session, room: RoomCreate):
    db_room = Room(
        hotel_id=room.hotel_id,
        room_number=room.room_number
    )
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

def create_booking(db: Session, booking: dict):
    overlapping = db.query(Booking).filter(
        Booking.room_id == booking["room_id"],
        Booking.check_in < booking["check_out"],
        Booking.check_out > booking["check_in"]
    ).first()

    if overlapping:
        raise Exception("Room already booked during this period.")

    db_booking = Booking(**booking)
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

#This
def get_available_rooms(db: Session, hotel_id: int, check_in, check_out):
    print(f"hotel_id: {hotel_id}, check_in: {check_in}, check_out: {check_out}")
    try:
        subquery = db.query(Booking.room_id).filter(
            Booking.check_in < check_out,
            Booking.check_out > check_in
        )
        print("subquery done")

        rooms = db.query(Room).filter(
            Room.hotel_id == hotel_id,
            ~Room.id.in_(subquery)
        ).all()
        print(f"rooms fetched: {rooms}")
        return rooms
    except Exception as e:
        print("ERROR:", e)
        raise
def get_rooms_by_hotel(db: Session, hotel_id: int):
    return db.query(Room).filter(Room.hotel_id == hotel_id).all()

def rate_hotel(db: Session, user_id: int, rating_data: RatingCreate):
    booking = db.query(Booking).filter(
        Booking.user_id == user_id,
        Booking.hotel_id == rating_data.hotel_id,
        Booking.check_out < date.today()
    ).first()

    if not booking:
        raise Exception("You can only rate a hotel after staying in it.")

    rating = Rating(
        user_id=user_id,
        hotel_id=rating_data.hotel_id,
        rating=rating_data.rating,
        comment=rating_data.comment
    )

    try:
        db.add(rating)
        db.commit()
        db.refresh(rating)
        return rating
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="You have already rated this hotel.")


def get_ratings_for_hotel(db: Session, hotel_id: int):
    return db.query(Rating).filter(Rating.hotel_id == hotel_id).all()

def get_ratings_by_hotel(db: Session, hotel_id: int):
    return db.query(Rating).filter(Rating.hotel_id == hotel_id).all()
