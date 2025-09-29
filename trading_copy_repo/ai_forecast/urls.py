
from django.urls import path
from .views import forecast_view, upload_ohlcv

urlpatterns = [
    path('forecast/', forecast_view, name='ai_forecast'),
    path('upload_ohlcv/', upload_ohlcv, name='upload_ohlcv'),
]
