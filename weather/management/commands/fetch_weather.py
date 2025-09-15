import requests
from django.core.management.base import BaseCommand
from weather.models import WeatherData

class Command(BaseCommand):
    help = 'Fetches weather data from the Open-Meteo API and stores it in the database.'

    def handle(self, *args, **options):
        # Coordinates for Berlin, Germany
        latitude = 52.52
        longitude = 13.41

        url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

        try:
            response = requests.get(url)
            response.raise_for_status()  # Raise an exception for bad status codes
            data = response.json()

            current_weather = data.get('current_weather')

            if not current_weather:
                self.stdout.write(self.style.ERROR('Could not find current_weather data in the API response.'))
                return

            temperature = current_weather.get('temperature')
            windspeed = current_weather.get('windspeed')

            if temperature is None or windspeed is None:
                self.stdout.write(self.style.ERROR('Could not parse temperature or windspeed from the API response.'))
                return

            # Create and save the weather data
            WeatherData.objects.create(
                latitude=latitude,
                longitude=longitude,
                temperature=temperature,
                windspeed=windspeed
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully fetched and stored weather data for {latitude}, {longitude}.'))

        except requests.exceptions.RequestException as e:
            self.stdout.write(self.style.ERROR(f'An error occurred while fetching data: {e}'))
