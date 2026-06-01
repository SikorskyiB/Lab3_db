from sqlalchemy import Column, Integer, String, Float, Date
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class WeatherData(Base):
    __tablename__ = "weather_data"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    country = Column(String)
    last_updated = Column(Date)
    wind_degree = Column(Integer)
    wind_kph = Column(Float)
    wind_direction = Column(String)
    
    precip_mm = Column(Float)
    humidity = Column(Integer)
    cloud = Column(Integer)