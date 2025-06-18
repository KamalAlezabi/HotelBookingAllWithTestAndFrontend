from pydantic import BaseModel
from datetime import date
from typing import Optional, List
from app.enums import UserRoleEnum

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
 # to be added in 2nd sprint
 #   role: Optional[UserRoleEnum] = UserRoleEnum.USER


class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    # to be added in 2nd sprint
    # role: UserRoleEnum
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

class RoomOut(BaseModel):
    id: int
    hotel_id: int
    room_number: str
    class Config:
        from_attributes = True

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