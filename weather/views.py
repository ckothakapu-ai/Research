from rest_framework import viewsets
from .models import WeatherData
from .serializers import WeatherDataSerializer

class WeatherDataViewSet(viewsets.ReadOnlyModelViewSet):
    """
    A viewset for viewing weather data instances.
    """
    queryset = WeatherData.objects.all()
    serializer_class = WeatherDataSerializer
