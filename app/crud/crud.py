from sqlalchemy.orm import Session
from app.models.models import Booking, Room, Hotel, Rating, User
from app.schemas import schemas
from app.schemas.schemas import RatingCreate, RoomCreate, UserCreate, HotelCreate, GuestRatingCreate
from datetime import date
from app.utils.password import hash_password
from app.enums import UserRoleEnum
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from app.schemas.schemas import GuestRatingCreate
from app.models.models import GuestRating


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
        room_number=room.room_number,
        room_size=room.room_size,
        num_beds=room.num_beds,
        bed_size=room.bed_size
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


def get_available_rooms(db: Session, hotel_id: int, check_in: date, check_out: date):
    try:
        # Get IDs of rooms that have overlapping bookings
        subquery = db.query(Booking.room_id).filter(
            Booking.check_in < check_out,
            Booking.check_out > check_in
        )

        # Return rooms not in the list of booked room_ids
        available_rooms = db.query(Room).filter(
            Room.hotel_id == hotel_id,
            ~Room.id.in_(subquery)
        ).all()

        return available_rooms

    except Exception as e:
        raise Exception(f"Failed to fetch available rooms: {e}")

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


def rate_guest(db: Session, manager_id: int, guest_id: int, data: GuestRatingCreate):
    # Verify the guest stayed at the manager's hotel
    booking = db.query(Booking).filter(
        Booking.hotel_id == data.hotel_id,
        Booking.user_id == guest_id,
        Booking.check_out < date.today()
    ).first()

    if not booking:
        raise HTTPException(status_code=400, detail="Guest has not completed a stay at this hotel.")

    guest_rating = GuestRating(
        manager_id=manager_id,
        guest_id=guest_id,
        hotel_id=data.hotel_id,
        rating=data.rating,
        comment=data.comment
    )

    db.add(guest_rating)
    db.commit()
    db.refresh(guest_rating)
    return guest_rating


def get_guest_ratings(db: Session, guest_id: int):
    return db.query(GuestRating).filter(GuestRating.guest_id == guest_id).all()
