import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from sqlalchemy.orm import Session
from app.database.database import SessionLocal, Base, engine
from app.models.models import User, Hotel, Room, Booking, Rating, GuestRating
from app.enums import UserRoleEnum
from datetime import date
from app.utils.password import hash_password

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

db: Session = SessionLocal()
user0 = User(username="mngr", email="klm@example.com", password=hash_password("111"),
        role=UserRoleEnum.MANAGER  # 👈 Manager role
)
user1 = User(username="nick", email="kamal@example.com", password=hash_password("111"))
user2 = User(username="ahm", email="ahm@example.com", password=hash_password("111"))
user3 = User(username="mar", email="mar@example.com", password=hash_password("111"))

db.add_all([user0, user1, user2, user3])
db.commit()
db.refresh(user0)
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
        room = Room(
            hotel_id=hotel.id,
            room_number=str(101 + i),
            room_size="30 sqm",
            num_beds=2,
            bed_size="Queen"
        )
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

bookings_for_gamma = [
    Booking(
        user_id=user2.id,
        hotel_id=hotels[2].id,
        room_id=7,  # room 101 of Hotel Gamma (3rd hotel × 3 rooms = IDs 7-9)
        check_in=date(2025, 6, 22),
        check_out=date(2025, 6, 25)
    ),
    Booking(
        user_id=user3.id,
        hotel_id=hotels[2].id,
        room_id=8,
        check_in=date(2025, 6, 24),
        check_out=date(2025, 6, 28)
    ),
    Booking(
        user_id=user1.id,
        hotel_id=hotels[2].id,
        room_id=9,
        check_in=date(2025, 6, 26),
        check_out=date(2025, 6, 30)
    )
]
db.add_all(bookings_for_gamma)
db.commit()

ratings = [
    Rating(user_id=user1.id, hotel_id=hotels[0].id, rating=5, comment="Great!"),
    Rating(user_id=user2.id, hotel_id=hotels[0].id, rating=4, comment="Good"),
    Rating(user_id=user3.id, hotel_id=hotels[0].id, rating=3, comment="Okay")
]
db.add_all(ratings)
db.commit()
guest_rating = GuestRating(
    manager_id=user0.id,   # user0 is the manager
    guest_id=user1.id,     # user1 is a guest who stayed
    hotel_id=hotels[0].id, # The hotel the guest stayed at
    rating=5,
    comment="Polite and on time"
)
db.add(guest_rating)

db.commit()

db.close()
