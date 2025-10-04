from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.schemas import UserCreate, UserLogin, UserOut
from app.database.database import get_db
from app.crud.crud import create_user, get_user_by_username
from app.auth import verify_password, create_access_token, get_current_user
from app.models.models import User



router = APIRouter(
    prefix="/auth",
    tags=["Users"]
)

#Romoved for 1st spring
##@router.get("/me", response_model=UserOut)
#def read_current_user(current_user: User = Depends(get_current_user)):
 #   return current_user
@router.get("/me", response_model=UserOut)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user

@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_username(db, user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    return create_user(db, user)

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    #to check
    print(" Login attempt:", user.username)

    db_user = get_user_by_username(db, user.username)
    #if and else added to check
    if not db_user:
        print(" User not found")
    else:
        print("User found:", db_user.username)
    if not db_user or not verify_password(user.password, db_user.password):
        # to check
        print(" User not found")

        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": db_user.username})

    print("TOKEN CREATED:", token)

    return {"access_token": token, "token_type": "bearer"}
#Romoved from swagger
##@router.post("/logout")
#def logout(current_user: User = Depends(get_current_user)):
 #   return {
 #       "message": f"User '{current_user.username}' logged out successfully. Please discard the token on the client side."
 #   }