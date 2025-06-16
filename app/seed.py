from app.database.database import SessionLocal
from app.models.models import Hotel, Room

db = SessionLocal()
#Need to be modified
hotel = Hotel(name="Hilton Cairo")
db.add(hotel)
db.commit()
db.refresh(hotel)

room1 = Room(hotel_id=hotel.id, room_number="101")
room2 = Room(hotel_id=hotel.id, room_number="102")
db.add_all([room1, room2])
db.commit()

print("One hotel with 2 rooms input successfully.")
db.close()


from datetime import date
from app.database.database import SessionLocal
from app.models.models import User, Hotel, Room, Booking


user = User(id=1, username="kamal", email="kamal@example.com", password="hashed123")
db.merge(user)



room = Room(id=1, hotel_id=3, room_number="101")
db.merge(room)

booking = Booking(
    user_id=1,
    hotel_id=3,
    room_id=1,
    check_in=date(2024, 1, 1),
    check_out=date(2024, 1, 5)
)
db.add(booking)

db.commit()
print("your data is Successfully saved ")
db.close()