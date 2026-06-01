from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Рядок підключення для SQLAlchemy (використовує встановлений psycopg2)
DATABASE_URL = "postgresql+psycopg2://postgres:g535lora535@localhost:5432/weather_pg_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)