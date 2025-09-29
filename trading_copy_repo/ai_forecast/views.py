
import json
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponse
from django.views.decorators.http import require_GET, require_POST
from .utils import get_historical_ohlcv, compute_ta_indicators, prophet_forecast
from .models import ForecastCache
from django.utils import timezone
from datetime import timedelta
from django.views.decorators.csrf import csrf_exempt
from pathlib import Path
import os

@require_GET
def forecast_view(request):
    symbol = request.GET.get('symbol', 'EURUSD')
    timeframe = request.GET.get('timeframe', '1D')
    days = int(request.GET.get('days', '90'))
    cache = ForecastCache.objects.filter(symbol=symbol, timeframe=timeframe).order_by('-generated_at').first()
    if cache and (timezone.now() - cache.generated_at) < timedelta(minutes=10):
        return JsonResponse({'cached': True, 'result': cache.payload})
    df = get_historical_ohlcv(symbol, period_days=days)
    ta = compute_ta_indicators(df)
    prophet = prophet_forecast(df, periods=7)
    result = {
        'symbol': symbol,
        'timeframe': timeframe,
        'ta': ta,
        'prophet': prophet,
        'last_close': float(df['close'].iloc[-1])
    }
    ForecastCache.objects.create(symbol=symbol, timeframe=timeframe, payload=result)
    return JsonResponse({'cached': False, 'result': result})

@csrf_exempt
@require_POST
def upload_ohlcv(request):
    f = request.FILES.get('file')
    if not f:
        return JsonResponse({'error': 'no file provided'}, status=400)
    symbol = request.POST.get('symbol')
    if not symbol:
        symbol = os.path.splitext(f.name)[0]
    save_dir = Path(__file__).resolve().parent / 'data'
    save_dir.mkdir(parents=True, exist_ok=True)
    out_path = save_dir / f"{symbol}.csv"
    with open(out_path, 'wb') as fp:
        for chunk in f.chunks():
            fp.write(chunk)
    return JsonResponse({'saved': str(out_path)})
