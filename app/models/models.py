from sqlalchemy import Column, Integer, String, ForeignKey, Date,Enum
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.enums import UserRoleEnum
from sqlalchemy import UniqueConstraint

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(255), unique=True)
    email = Column(String(255), unique=True)
    password = Column(String(255))
    role = Column(Enum(UserRoleEnum), default=UserRoleEnum.USER)
    ratings = relationship("Rating", back_populates="user")




class Hotel(Base):
    __tablename__ = "hotels"
    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    location = Column(String(255))
    features = Column(String(255))  # e.g., "wifi,pool,parking"

    ratings = relationship("Rating", back_populates="hotel")
    rooms = relationship("Room", back_populates="hotel", cascade="all, delete")



class Room(Base):
    __tablename__ = "rooms"
    id = Column(Integer, primary_key=True)
    hotel_id = Column(Integer, ForeignKey("hotels.id", ondelete="CASCADE"), nullable=False)
    room_number = Column(String(50))
    room_size = Column(String(50))
    num_beds = Column(Integer)
    bed_size = Column(String(50))

    hotel = relationship("Hotel", back_populates="rooms")

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    hotel_id = Column(Integer, ForeignKey("hotels.id"))
    room_id = Column(Integer, ForeignKey("rooms.id"))
    check_in = Column(Date)
    check_out = Column(Date)

    user = relationship("User")
    room = relationship("Room")

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

# User can rate hotel many times
#class Rating(Base):
#    __tablename__ = "ratings"

 #   id = Column(Integer, primary_key=True)
 #   user_id = Column(Integer, ForeignKey("users.id"))
 #   hotel_id = Column(Integer, ForeignKey("hotels.id"))
  #  rating = Column(Integer)
  #  comment = Column(String(250), nullable=True)

   # user = relationship("User", back_populates="ratings")
   # hotel = relationship("Hotel", back_populates="ratings")

class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    hotel_id = Column(Integer, ForeignKey("hotels.id"))
    rating = Column(Integer)
    comment = Column(String(250), nullable=True)

    user = relationship("User", back_populates="ratings")
    hotel = relationship("Hotel", back_populates="ratings")

    __table_args__ = (
        UniqueConstraint('user_id', 'hotel_id', name='uix_user_hotel_rating'),
    )

class GuestRating(Base):
    __tablename__ = "guest_ratings"

    id = Column(Integer, primary_key=True)
    manager_id = Column(Integer, ForeignKey("users.id"))
    guest_id = Column(Integer, ForeignKey("users.id"))
    hotel_id = Column(Integer, ForeignKey("hotels.id"))
    rating = Column(Integer)
    comment = Column(String(250), nullable=True)

    manager = relationship("User", foreign_keys=[manager_id])
    guest = relationship("User", foreign_keys=[guest_id])
    hotel = relationship("Hotel")