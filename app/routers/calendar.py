from fastapi import APIRouter, Depends, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.auth import get_current_user
from app.models.models import User
from app.enums import UserRoleEnum

router = APIRouter(
    prefix="/calendar",
    tags=["Calendar"]
)

templates = Jinja2Templates(directory="templates")
security = HTTPBearer()

@router.get("/hotels/{hotel_id}/view", response_class=HTMLResponse)
def calendar_view(request: Request, hotel_id: int):
   token = request.query_params.get("token")
   if not token:
       raise HTTPException(status_code=401, detail="Token required")

   return templates.TemplateResponse("calendar_view.html", {
       "request": request,
       "hotel_id": hotel_id,
       "token": token
   })

@router.get("/hotels/{hotel_id}/overview")
def get_calendar_overview(hotel_id: int, db: Session = Depends(get_db)):
    from app.models.models import Room, Booking
    rooms = db.query(Room).filter(Room.hotel_id == hotel_id).all()
    result = []

    for room in rooms:
        bookings = db.query(Booking).filter(Booking.room_id == room.id).all()
        room_data = {
            "room_number": room.room_number,
            "bookings": [
                {
                    "check_in": booking.check_in.isoformat(),
                    "check_out": booking.check_out.isoformat()
                }
                for booking in bookings
            ]
        }
        result.append(room_data)

    return result
