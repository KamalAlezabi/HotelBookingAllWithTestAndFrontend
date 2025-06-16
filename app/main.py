from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.routers import booking,hotel,rating,room,auth
from app.database.database import engine
from app.models import models


app = FastAPI()
@app.get("/", response_class=HTMLResponse)
def index():
    return """
    <html>
        <head>
            <title>Hotel Booking</title>
        </head>
        <body style="text-align: center; margin-top: 100px; font-family: Arial;">
            <h1 style="font-size: 48px; color: #2c3e50;">Welcome to Hotel Booking System</h1>
            <p style="font-size: 20px;">Book your stay with ease and comfort.</p>
        </body>
    </html>
    """
models.Base.metadata.create_all(bind=engine)
app.include_router(hotel.router)
app.include_router(room.router)
app.include_router(booking.router)
app.include_router(rating.router)
app.include_router(auth.router)

from fastapi.openapi.utils import get_openapi

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Hotel Booking API",
        version="1.0.0",
        description="API for hotel booking system",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    for path in openapi_schema["paths"].values():
        for method in path.values():
            method["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi