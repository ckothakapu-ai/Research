from django.db import models

class WeatherData(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()
    temperature = models.FloatField()
    windspeed = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Weather at ({self.latitude}, {self.longitude}) on {self.timestamp}"
