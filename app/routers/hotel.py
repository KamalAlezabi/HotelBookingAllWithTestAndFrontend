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
from app.crud.crud import get_user_by_username
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime


#Tags to  show hotels gets and post together in Swagger
router = APIRouter(
    prefix="/hotels",
    tags=["Hotels"] )



templates = Jinja2Templates(directory="Templates")


@router.get("/search-form", response_class=HTMLResponse, tags=["UI"])
def show_search_form(request: Request):
    return templates.TemplateResponse("search_hotels.html", {"request": request})

from datetime import datetime

@router.get("/search", response_model=List[HotelOut])
def search_hotels(
    location: Optional[str] = "",
    check_in: Optional[str] = None,
    check_out: Optional[str] = None,
    features: Optional[str] = "",
    db: Session = Depends(get_db)
):
    try:
        print("Searching for:", location, features)

        check_in_date = None
        check_out_date = None

        if check_in and check_in.strip():
            check_in_date = datetime.strptime(check_in.strip(), "%Y-%m-%d").date()

        if check_out and check_out.strip():
            check_out_date = datetime.strptime(check_out.strip(), "%Y-%m-%d").date()

        query = db.query(Hotel)

        if location:
            query = query.filter(Hotel.location.ilike(f"%{location}%"))

        feature_list = features.split(",") if features else []
        feature_list = [f.strip() for f in feature_list if f.strip()]

        if feature_list:
            print("Filtering for features (OR logic):", feature_list)
            filters = [Hotel.features.ilike(f"%{feature}%") for feature in feature_list]
            query = query.filter(or_(*filters))

        hotels = query.all()
        print("Hotels found after filters:", hotels)

        result = []
        for hotel in hotels:
            if check_in_date and check_out_date:
                rooms = get_rooms_crud(db, hotel.id, check_in_date, check_out_date)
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


#@router.post("/", response_model=HotelOut, tags=["Manager Only"])
@router.post("/", response_model=HotelOut)

def create_hotel_endpoint(
    hotel: HotelCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can create hotels")

    # Convert features list to comma-separated string for storage
    hotel.features = ",".join(hotel.features)
    new_hotel = create_hotel(db, hotel)

    # Return hotel with features as list
    return HotelOut(
        id=new_hotel.id,
        name=new_hotel.name,
        location=new_hotel.location,
        features=new_hotel.features.split(",") if new_hotel.features else []
    )


# Edit hotel (Only manager)
#@router.put("/{hotel_id}", response_model=HotelOut, tags=["Manager Only"])
@router.put("/{hotel_id}", response_model=HotelOut)
def update_hotel(
    hotel_id: int,
    updated_hotel: HotelCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can update hotels")

    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")

    hotel.name = updated_hotel.name
    hotel.location = updated_hotel.location
    hotel.features = ",".join(updated_hotel.features)

    db.commit()
    db.refresh(hotel)

    return HotelOut(
        id=hotel.id,
        name=hotel.name,
        location=hotel.location,
        features=hotel.features.split(",")
    )


# Delete hotel (Only manager)
@router.delete("/{hotel_id}")
def delete_hotel(
    hotel_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRoleEnum.MANAGER:
        raise HTTPException(status_code=403, detail="Only managers can delete hotels")

    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")

    db.delete(hotel)
    db.commit()
    return {"message": f"Hotel {hotel.name} deleted successfully."}
