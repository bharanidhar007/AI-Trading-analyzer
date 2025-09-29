
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.db.models import Sum, Count
from .models import MasterTrade, FollowerTrade, TradeExecutionLog, Invoice
from django.contrib.auth.models import User
from django.db.models.functions import TruncDate

@require_GET
def master_earnings_over_time(request, master_id):
    # returns daily earnings from Invoice or from closed trades (simplified)
    earnings = Invoice.objects.filter(user__id=master_id).annotate(day=TruncDate('created_at')).values('day').annotate(total=Sum('amount')).order_by('day')
    series = [{'day': e['day'].isoformat(), 'total': float(e['total'] or 0)} for e in earnings]
    return JsonResponse({'series': series})

@require_GET
def slippage_stats(request, master_id):
    # returns average slippage per day for trades by master
    logs = TradeExecutionLog.objects.filter(master_trade__master__id=master_id).annotate(day=TruncDate('master_trade__open_time')).values('day').annotate(avg_slippage=Sum('slippage_pips')/Count('id')).order_by('day')
    series = [{'day': l['day'].isoformat(), 'avg_slippage': float(l['avg_slippage'] or 0)} for l in logs]
    return JsonResponse({'series': series})
