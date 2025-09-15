import requests
from django.test import TestCase
from django.core.management import call_command
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch, MagicMock

from .models import WeatherData

class WeatherDataModelTest(TestCase):
    def test_weather_data_creation(self):
        """Test that a WeatherData object can be created."""
        data = WeatherData.objects.create(
            latitude=52.52,
            longitude=13.41,
            temperature=15.0,
            windspeed=10.0
        )
        self.assertEqual(WeatherData.objects.count(), 1)
        self.assertEqual(data.latitude, 52.52)
        self.assertEqual(str(data), f"Weather at (52.52, 13.41) on {data.timestamp}")

class WeatherAPITest(APITestCase):
    def setUp(self):
        """Create some initial data for tests."""
        self.weather_data = WeatherData.objects.create(
            latitude=52.52,
            longitude=13.41,
            temperature=15.0,
            windspeed=10.0
        )
        self.list_url = reverse('weatherdata-list')

    def test_list_weather_data(self):
        """Test that the API can list weather data."""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['temperature'], 15.0)

    def test_retrieve_weather_data(self):
        """Test that the API can retrieve a single weather data object."""
        detail_url = reverse('weatherdata-detail', kwargs={'pk': self.weather_data.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['latitude'], 52.52)

class FetchWeatherCommandTest(TestCase):
    @patch('requests.get')
    def test_fetch_weather_command_success(self, mock_get):
        """Test the fetch_weather management command with a mocked successful API response."""
        # Mock the API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'current_weather': {
                'temperature': 20.0,
                'windspeed': 5.0
            }
        }
        mock_get.return_value = mock_response

        # Call the command
        call_command('fetch_weather')

        # Check that the data was saved
        self.assertEqual(WeatherData.objects.count(), 1)
        data = WeatherData.objects.first()
        self.assertEqual(data.temperature, 20.0)
        self.assertEqual(data.windspeed, 5.0)

    @patch('requests.get')
    def test_fetch_weather_command_api_error(self, mock_get):
        """Test the fetch_weather management command with a mocked API error."""
        # Mock a request exception
        mock_get.side_effect = requests.exceptions.RequestException("API is down")

        # Call the command and check that it handles the error gracefully
        call_command('fetch_weather')

        # No new data should be created
        self.assertEqual(WeatherData.objects.count(), 0)
