from weather_analyzer import WeatherAnalyzer
from database_manager import DatabaseManager

def main():
    cities = ["Paris", "London", "Roma", "Bucharest", "Madrid", "Berlin", "Berna", "Sofia", "Belgrad", "Kiev", "Helsinki", "Copenhagen"]
    analyzer = WeatherAnalyzer(cities)
    clean_data = analyzer.fetch_all_data()
    print("----Raport temperaturi Europa----")
    for item in clean_data:
        print(f"{item['oras']} | {item['temperatura']} grade C ({item['vremea']})")

    hottest_city = analyzer.get_hottest_city()
    if hottest_city:
        print(f"\nDestinatia recomandata in momentul de fata (cel mai cald): {hottest_city['oras']}")
        print(f"Temperatura este de {hottest_city['temperatura']} grade C")

    db = DatabaseManager()
    db.save_data(clean_data)

if __name__ == "__main__":
    main()
