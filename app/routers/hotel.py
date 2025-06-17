from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.schemas.schemas import HotelCreate, HotelOut
from app.database.database import get_db
from app.crud.crud import create_hotel
from typing import List, Optional
from datetime import date
from app.crud.crud import get_ratings_by_hotel, get_available_rooms as get_rooms_crud
from app.models.models import Hotel
from app.models.models import User
from app.auth import get_current_user
from sqlalchemy import or_
from app.enums import UserRoleEnum


#Tags to  show hotels gets and post together in Swagger
router = APIRouter(
    prefix="/hotels",
    tags=["Hotels"])


@router.get("/search", response_model=List[HotelOut])
def search_hotels(
    location: Optional[str] = None,
    check_in: Optional[date] = None,
    check_out: Optional[date] = None,
    features: List[str] = Query(default=[]),
    db: Session = Depends(get_db)
):
    try:
        print("Searching for:", location, features)
        query = db.query(Hotel)

        if location:
            query = query.filter(Hotel.location.ilike(f"%{location}%"))

        if features:
            print("Filtering for features (OR logic):", features)
            filters = [Hotel.features.ilike(f"%{feature}%") for feature in features]
            query = query.filter(or_(*filters))

        hotels = query.all()
        print("Hotels found after filters:", hotels)

        result = []
        for hotel in hotels:
            if check_in and check_out:
                rooms = get_rooms_crud(db, hotel.id, check_in, check_out)
                if not rooms:
                    continue
            result.append(
                HotelOut(
                    id=hotel.id,
                    name=hotel.name,
                    location=hotel.location,
                    features=hotel.features.split(",") if hotel.features else []
                )
            )

        return result

    except Exception as e:
        print("Error during hotel search:", e)
        raise HTTPException(status_code=500, detail="Something went wrong during hotel search.")

# To be activated in sprint 2
#@router.post("/", response_model=HotelOut)
#def create_hotel_endpoint(
#    hotel: HotelCreate,
#    db: Session = Depends(get_db),
#    current_user: User = Depends(get_current_user)
#):
#    if current_user.role != UserRoleEnum.MANAGER:
#        raise HTTPException(status_code=403, detail="Only managers can create hotels")
#
#    # Convert list of features to comma-separated string before saving
#    hotel.features = ",".join(hotel.features)
#    new_hotel = create_hotel(db, hotel)
#
#    # Convert back to list before returning
#    return HotelOut(
#        id=new_hotel.id,
#        name=new_hotel.name,
#        location=new_hotel.location,
#        features=new_hotel.features.split(",") if new_hotel.features else []
#    )


@router.get("/{hotel_id}/ratings")
def read_ratings(hotel_id: int, db: Session = Depends(get_db)):
    return get_ratings_by_hotel(db, hotel_id)