
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

#DATABASE_URL = "mysql+mysqlconnector://root:Kamal75%40ms@localhost/hotel_booking"
#engine = create_engine(DATABASE_URL)

DATABASE_URL = "sqlite:///./hotel_booking.db"
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
