import requests
import config

class WeatherClient:
    def __init__(self):
        self.api_key = config.API_KEY
        self.base_url = config.BASE_URL

    def get_weather_for_city(self, name_of_city):
        url = f"{self.base_url}?q={name_of_city}&appid={self.api_key}&units=metric"

        try:

            response = requests.get(url)

            if response.status_code == 200:
                return response.json()
            else:
                print(f"Eroare pentru orasul {name_of_city}, cod: {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Eroare de conexiune la internet: {e}")
            return None