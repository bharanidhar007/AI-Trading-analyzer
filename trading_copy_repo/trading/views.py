import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import MasterTrade, FollowerTrade
from .tasks import broadcast_trade
import os

@login_required
def master_dashboard(request):
    # Minimal example: return recent master trades and a placeholder for AI forecasts
    trades = list(MasterTrade.objects.filter(master=request.user).order_by('-open_time')[:10].values())
    forecasts = {'AAPL': {'pred_high': 180.0, 'pred_low': 170.0, 'indicators': {'macd': 0.5}}}
    return JsonResponse({'trades': trades, 'forecasts': forecasts})

@login_required
def copy_dashboard(request):
    # Return follower's mirrored trades
    follower_trades = list(FollowerTrade.objects.filter(copy_profile__user=request.user).order_by('-executed_time')[:20].values())
    return JsonResponse({'follower_trades': follower_trades})

@csrf_exempt
def stripe_webhook(request):
    # Basic Stripe webhook scaffold; verify signature in production
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    # In production: use stripe.Webhook.construct_event and your endpoint secret
    try:
        event = json.loads(payload)
    except Exception:
        return HttpResponse(status=400)
    # handle a few example events
    typ = event.get('type')
    data = event.get('data', {}).get('object', {})
    if typ == 'invoice.paid':
        # create Invoice record, mark subscription active, etc.
        pass
    elif typ == 'invoice.payment_failed':
        # mark subscription as failed, alert user
        pass
    return HttpResponse(status=200)
