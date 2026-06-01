import pandas as pd
from database import SessionLocal
from models import WeatherData, PrecipitationData

def load_full_dataset(filepath: str):
    session = SessionLocal()
    print("Зчитуємо весь датасет з CSV. Це може зайняти трохи часу...")
    
    try:
        # Зчитуємо файл, ігноруючи можливі помилки кодування
        df = pd.read_csv(filepath, encoding='utf-8', encoding_errors='replace')
        df = df.where(pd.notna(df), None)
        
        # Очищаємо старі 150 записів, щоб завантажити все начисто
        session.query(PrecipitationData).delete()
        session.query(WeatherData).delete()
        session.commit()
        
        print(f"Починаємо завантаження {len(df)} записів у базу...")
        
        for index, row in df.iterrows():
            precip = float(row['precip_mm']) if row['precip_mm'] is not None else 0.0
            hum = int(row['humidity']) if row['humidity'] is not None else 0
            go_outside = False if (precip > 2.0 or hum > 95) else True
            
            precipitation_record = PrecipitationData(
                precip_mm=precip,
                humidity=hum,
                cloud=int(row['cloud']) if row['cloud'] is not None else 0,
                should_go_outside=go_outside
            )
            
            weather_record = WeatherData(
                country=str(row['country']),
                last_updated=pd.to_datetime(row['last_updated']).date(),
                wind_degree=int(row['wind_degree']) if row['wind_degree'] is not None else 0,
                wind_kph=float(row['wind_kph']) if row['wind_kph'] is not None else 0.0,
                wind_direction=str(row['wind_direction']),
                precipitation=precipitation_record 
            )
            
            session.add(weather_record)
            
            if index > 0 and index % 2000 == 0:
                session.commit()
                print(f"Завантажено {index} записів...")
                
        session.commit()
        print("Весь датасет успішно завантажено в базу!")
        
    except Exception as e:
        print("Сталася помилка:")
        print(repr(e))
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    dataset_file = "GlobalWeatherRepository.csv" 
    load_full_dataset(dataset_file)