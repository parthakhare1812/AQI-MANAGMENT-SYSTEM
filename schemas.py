from pydantic import BaseModel
from datetime import datetime

class AQIResponse(BaseModel):
    city: str
    aqi: int
    pm25: float
    status: str
    timestamp: datetime
    lat: float
    lon: float

    class Config:
        from_attributes = True # Supports SQLAlchemy models