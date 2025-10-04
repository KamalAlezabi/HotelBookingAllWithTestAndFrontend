from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from starlette.middleware.cors import CORSMiddleware

from app.routers import booking,hotel,rating,room,auth
from app.database.database import engine
from app.models import models
from fastapi.staticfiles import StaticFiles
from app.routers import calendar
from fastapi.openapi.utils import get_openapi
from app.routers import guest_rating
from fastapi.requests import Request

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5176"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory="static"), name="static")
@app.get("/", response_class=HTMLResponse)

def index():
    return """
    <html>   
     <head>
        <title>Hotel Booking</title>   
              <style> 
                   body {  background-color: white;    
                           margin: 0;  
                           padding: 40px;
                           box-sizing: border-box;   
                           height: 100vh; 
                           font-family: Arial, sans-serif;   
                           display: flex;  
                           justify-content: center;
                           align-items: center;            
                           }           
                            .background-box {    
                                               background-image: url('/static/background.png'); 
                                               background-size: cover;         
                                               background-repeat: no-repeat;  
                                               background-position: top center;          
                                               flex: 1;           
                                               width: 100%;          
                                               height: 100%;  
                                               border-radius: 12px;     
                                               display: flex;           
                                               flex-direction: column;        
                                               justify-content: space-between;      
                                               align-items: center;            
                                               color: white;             
                                               text-align: center;     
                                               padding: 40px;         
                                               box-sizing: border-box;       
                                            }           
                                            .top-text { margin-top: 100px;  }  
                                                          .button {   padding: 14px 30px;  
                                                               font-size: 18px;      
                                                                background-color: #C8F169;   
                                                                color: #2c3e50;            
                                                                border: none;             
                                                                border-radius: 8px;        
                                                                text-decoration: none;      
                                                                cursor: pointer;       
                                                                transition: background-color 0.3s; 
                                                                    }                 
                                                                .button:hover {        
                                                                        background-color: #b2dd5b;
                                                                              }      
                    </style>  
        </head>   
         <body>    
             <div class="background-box">   
                      <div class="top-text">    
                        </div>         
                        <a href="/docs" class="button">Go to Swagger UI</a>   
        </body></html>
    
    """
models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(hotel.router)
app.include_router(room.router)
app.include_router(booking.router)
app.include_router(rating.router)
app.include_router(calendar.router)
app.include_router(guest_rating.router)



def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Hotel Booking API",
        version="1.0.0",
        description="This API provides the backend services for a hotel booking system developed using FastAPI.",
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