from weather_client import WeatherClient

class WeatherAnalyzer:
    def __init__(self, cities):
        self.cities = cities
        self.client = WeatherClient()
        self.processed_data = []

    def fetch_all_data(self):
        for city in self.cities:
            raw_data = self.client.get_weather_for_city(city)
            if raw_data:
                temp = raw_data['main']['temp']
                description = raw_data['weather'][0]['description']
                self.processed_data.append({
                    'oras': city,
                    'temperatura': temp,
                    'vremea': description
                })
        return self.processed_data

    def get_hottest_city(self):
        if not self.processed_data:
            return None

        hottest = self.processed_data[0]

        for item in self.processed_data:
            if item['temperatura'] > hottest['temperatura']:
                hottest = item

        return hottest