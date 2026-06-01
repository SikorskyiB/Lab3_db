from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class WeatherData(Base):
    __tablename__ = "weather_data"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    country = Column(String)
    last_updated = Column(Date)
    wind_degree = Column(Integer)
    wind_kph = Column(Float)
    wind_direction = Column(String)
    
    precipitation = relationship("PrecipitationData", back_populates="weather", uselist=False)

class PrecipitationData(Base):
    __tablename__ = "precipitation_data"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    weather_id = Column(Integer, ForeignKey("weather_data.id"))
    precip_mm = Column(Float)
    humidity = Column(Integer)
    cloud = Column(Integer)
    should_go_outside = Column(Boolean)
    
    weather = relationship("WeatherData", back_populates="precipitation")