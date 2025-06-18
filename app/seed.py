import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from sqlalchemy.orm import Session
from app.database.database import SessionLocal, Base, engine
from app.models.models import User, Hotel, Room, Booking, Rating
from app.enums import UserRoleEnum
from datetime import date
from app.utils.password import hash_password

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

db: Session = SessionLocal()
user1 = User(username="nick", email="kamal@example.com", password=hash_password("111"))
user2 = User(username="ahm", email="ahm@example.com", password=hash_password("111"))
user3 = User(username="mar", email="mar@example.com", password=hash_password("111"))

db.add_all([user1, user2, user3])
db.commit()
db.refresh(user1)
db.refresh(user2)
db.refresh(user3)

hotels = [
    Hotel(name="Hotel Alpha", location="London", features="wifi,pool,parking"),
    Hotel(name="Hotel Beta", location="Paris", features="gym,spa"),
    Hotel(name="Hotel Gamma", location="Berlin", features="wifi,breakfast"),
    Hotel(name="Hotel Delta", location="Rome", features="parking,restaurant")
]
db.add_all(hotels)
db.commit()

for hotel in hotels:
    for i in range(3):
        room = Room(hotel_id=hotel.id, room_number=str(101 + i))
        db.add(room)
db.commit()

booking1_5may = Booking(
    user_id=user1.id,
    hotel_id=hotels[1].id,
    room_id=1,
    check_in=date(2025, 5, 1),
    check_out=date(2025, 5, 5)
)
db.add(booking1_5may)

booking_april = Booking(
    user_id=user1.id,
    hotel_id=hotels[2].id,
    room_id=1,  # same room is OK, since no overlap
    check_in=date(2025, 4, 20),
    check_out=date(2025, 4, 25)
)

# Booking in early May for a different room (no overlap with room_id=1)
booking_early_may = Booking(
    user_id=user1.id,
    hotel_id=hotels[0].id,
    room_id=2,  # use a different room to avoid conflict
    check_in=date(2025, 5, 3),
    check_out=date(2025, 5, 6)
)

db.add_all([booking_april, booking_early_may])
db.commit()

ratings = [
    Rating(user_id=user1.id, hotel_id=hotels[0].id, rating=5, comment="Great!"),
    Rating(user_id=user2.id, hotel_id=hotels[0].id, rating=4, comment="Good"),
    Rating(user_id=user3.id, hotel_id=hotels[0].id, rating=3, comment="Okay")
]
db.add_all(ratings)

db.commit()
db.close()
