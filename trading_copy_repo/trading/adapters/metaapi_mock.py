
import time, random
def execute_order(broker_account, symbol, side, size, price=None):
    """Simulate order execution: return dict with executed_price, order_id, latency_ms"""
    latency = random.randint(5, 200)
    time.sleep(latency / 1000.0)
    slippage = random.uniform(-0.0005, 0.0005)
    executed_price = (price if price is not None else 100.0) * (1 + slippage)
    return {
        'executed_price': round(executed_price, 6),
        'order_id': f'MOCK-{int(time.time()*1000)}',
        'latency_ms': latency,
        'slippage': slippage
    }
