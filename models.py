from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from database import Base 

class AQILog(Base):
    __tablename__ = "aqi_logs"
    id = Column(Integer, primary_key=True, index=True)
    city = Column(String)
    aqi_value = Column(Integer)
    pm25 = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)