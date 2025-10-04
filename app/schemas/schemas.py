from pydantic import BaseModel
from datetime import date
from typing import Optional, List
from app.enums import UserRoleEnum
from pydantic import BaseModel, validator
import re

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
 # Deactivated for test purpose
 #   @validator("password")
 #   def password_complexity(cls, value):
 #       if len(value) < 8:
 #           raise ValueError("Password must be at least 8 characters long")
  #       if not re.search(r"[A-Za-z]", value):
  #            raise ValueError("Password must contain at least one letter")
  #      if not re.search(r"[0-9]", value):
  #            raise ValueError("Password must contain at least one digit")
  #       return value

 # to be added in 2nd sprint
 #  role: Optional[UserRoleEnum] = UserRoleEnum.USER


class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    role: UserRoleEnum
    class Config:
        from_attributes = True

class BookingCreate(BaseModel):
    room_id: int
    check_in: date
    check_out: date

class BookingOut(BaseModel):
    id: int
    user_id: int
    room_id: int
    check_in: date
    check_out: date

    class Config:
        from_attributes = True


class RoomCreate(BaseModel):
    hotel_id: int
    room_number: str
    room_size: str
    num_beds: int
    bed_size: str

class RoomOut(BaseModel):
    id: int
    hotel_id: int
    room_number: str
    room_size: str
    num_beds: int
    bed_size: str

    class Config:
        from_attributes = True
class RoomUpdate(BaseModel):
    room_number: str
    room_size: str
    num_beds: int
    bed_size: str
class HotelCreate(BaseModel):
    name: str
    location: str
    features: List[str]

class HotelOut(BaseModel):
    id: int
    name: str
    location: str
    features: List[str]

    class Config:
        from_attributes = True
        json_encoders = {
            str: lambda v: v.split(",") if "," in v else [v]
        }


class RatingCreate(BaseModel):
    hotel_id: int
    rating: int  # من 1 إلى 5
    comment: Optional[str]

class RatingOut(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    rating: int
    comment: Optional[str]

    class Config:
        from_attributes = True

class GuestRatingCreate(BaseModel):
    hotel_id: int
    rating: int
    comment: Optional[str] = None

class GuestRatingOut(BaseModel):
    id: int
    manager_id: int
    guest_id: int
    hotel_id: int
    rating: int
    comment: Optional[str]

    class Config:
        from_attributes = True