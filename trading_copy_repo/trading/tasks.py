from celery import shared_task
from django.utils import timezone
from .models import MasterTrade, CopyProfile, FollowerTrade, TradeExecutionLog
from .adapters import metaapi_mock

@shared_task(bind=True, max_retries=3)
def broadcast_trade(self, master_trade_id):
    """Broadcasts a master trade to active followers. Simplified implementation for scaffold."""
    try:
        mt = MasterTrade.objects.get(pk=master_trade_id)
        followers = CopyProfile.objects.filter(is_paused=False)
        results = []
        for follower in followers:
            # basic sizing logic
            size = float(mt.size) * float(follower.lot_multiplier)
            try:
                res = metaapi_mock.execute_order(follower.user if hasattr(follower,'user') else follower, mt.symbol, mt.side, size, price=float(mt.entry_price))
                executed_price = res.get('executed_price')
                ft = FollowerTrade.objects.create(
                    copy_profile=follower,
                    master_trade=mt,
                    executed_price=executed_price,
                    status='EXECUTED',
                )
                TradeExecutionLog.objects.create(
                    master_trade=mt,
                    follower=follower,
                    latency_ms=res.get('latency_ms',0),
                    slippage_pips=res.get('slippage',0),
                    exec_result='OK'
                )
                results.append(ft.pk)
            except Exception as e:
                TradeExecutionLog.objects.create(
                    master_trade=mt,
                    follower=follower,
                    latency_ms=0,
                    slippage_pips=0,
                    exec_result='ERROR',
                    error_message=str(e)
                )
        return {'master_trade': mt.pk, 'replicated_trades': results}
    except Exception as exc:
        raise self.retry(exc=exc, countdown=5)
