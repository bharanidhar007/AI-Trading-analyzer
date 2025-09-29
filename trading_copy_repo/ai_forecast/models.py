from django.db import models
from django.contrib.auth.models import User

class ForecastCache(models.Model):
    symbol = models.CharField(max_length=32)
    timeframe = models.CharField(max_length=32, default='1D')
    generated_at = models.DateTimeField(auto_now=True)
    payload = models.JSONField()  # stored JSON of forecast results

    def __str__(self):
        return f'{self.symbol} {self.timeframe} @ {self.generated_at}'
