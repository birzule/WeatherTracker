from weather_client import WeatherClient

def main():
    client = WeatherClient()
    city = "Paris"
    print(f"Aducem datele pentru {city}")
    weather_data = client.get_weather_for_city(city)

    if weather_data:
        temperature = weather_data['main']['temp']
        print(f"Succes! In {city} sunt {temperature} grade C.")

if __name__ == "__main__":
    main()
