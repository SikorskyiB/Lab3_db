from database import SessionLocal
from models import WeatherData

def run_cli():
    session = SessionLocal()
    print("=== Погодна База Даних ===")
    
    while True:
        print("\n" + "="*35)
        country_input = input("Введіть країну (наприклад, Ukraine або exit для виходу): ").strip()
        
        if country_input.lower() == 'exit':
            break
            
        # Запитуємо дату в користувача 
        date_input = input("Введіть дату у форматі РРРР-ММ-ДД (або натисніть Enter, щоб побачити всі дати): ").strip()
            
        # Будуємо базовий запит (пошук за країною) 
        query = session.query(WeatherData).filter(WeatherData.country.ilike(country_input))
        
        # Якщо користувач ввів дату, додаємо додатковий фільтр до нашого запиту 
        if date_input:
            query = query.filter(WeatherData.last_updated == date_input)
            
        results = query.all()
        
        if not results:
            print("Даних за вашим запитом не знайдено.")
            continue
            
        print(f"\nЗнайдено записів: {len(results)}. Виводимо результати:")
        for r in results[:5]:  # Виводимо до 5 записів, щоб не перевантажувати термінал
            print("-" * 35)
            print(f"Країна: {r.country} | Дата: {r.last_updated}")
            print(f"Вітер: {r.wind_kph} км/год, Напрямок: {r.wind_direction}")
            
            # Перевіряємо, чи є пов'язані дані про опади
            if r.precipitation:
                print(f"Опади: {r.precipitation.precip_mm} мм | 💧 Вологість: {r.precipitation.humidity}%")
                
                # Аналізуємо стан для конкретного дня і виводимо рекомендацію [cite: 24, 26]
                status = "ТАК" if r.precipitation.should_go_outside else "НІ"
                print(f"🚶 Чи варто виходити на вулицю: {status}")
            else:
                print("Дані про опади відсутні.")
                
    session.close()
    print("Роботу завершено.")

if __name__ == "__main__":
    run_cli()