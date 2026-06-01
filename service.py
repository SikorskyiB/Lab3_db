import pandas as pd
from database import SessionLocal
from models import WeatherData

def load_csv_to_db(filepath: str):
    session = SessionLocal()
    print("Зчитуємо дані з CSV...")
    
    try:
        df = pd.read_csv(filepath, encoding='utf-8', encoding_errors='replace')
        
        df = df.where(pd.notna(df), None)
        
        df_subset = df.head(150)
        print("Додаємо дані в базу PostgreSQL...")
        
        for index, row in df_subset.iterrows():
            weather_record = WeatherData(
                country=str(row['country']),
                last_updated=pd.to_datetime(row['last_updated']).date(),
                wind_degree=int(row['wind_degree']) if row['wind_degree'] is not None else 0,
                wind_kph=float(row['wind_kph']) if row['wind_kph'] is not None else 0.0,
                wind_direction=str(row['wind_direction']),
                precip_mm=float(row['precip_mm']) if row['precip_mm'] is not None else 0.0,
                humidity=int(row['humidity']) if row['humidity'] is not None else 0,
                cloud=int(row['cloud']) if row['cloud'] is not None else 0
            )
            session.add(weather_record)
            
        session.commit()
        print(" Дані успішно завантажено в базу!")
        
    except Exception as e:
        print("Сталася помилка під час запису в БД:")
        print(repr(e))
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    dataset_file = "GlobalWeatherRepository.csv" 
    load_csv_to_db(dataset_file)