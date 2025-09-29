from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class BrokerAccount(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    broker_type = models.CharField(max_length=32)
    account_id = models.CharField(max_length=128)
    api_credentials = models.JSONField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.owner.username} - {self.broker_type}'

class MasterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    payout_account = models.CharField(max_length=256, blank=True, null=True)
    commission_pct = models.DecimalField(max_digits=5, decimal_places=2, default=20.0)

class CopyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    lot_multiplier = models.DecimalField(max_digits=8, decimal_places=4, default=1.0)
    equity_stop_pct = models.DecimalField(max_digits=5, decimal_places=2, default=20.0)
    max_daily_loss = models.DecimalField(max_digits=10, decimal_places=2, default=100.0)
    is_paused = models.BooleanField(default=False)
    stripe_customer_id = models.CharField(max_length=128, blank=True, null=True)

class MasterTrade(models.Model):
    STATUS_CHOICES = [('OPEN', 'Open'), ('CLOSED', 'Closed'), ('CANCELLED', 'Cancelled')]
    master = models.ForeignKey(User, on_delete=models.CASCADE)
    broker_account = models.ForeignKey(BrokerAccount, on_delete=models.CASCADE, null=True)
    symbol = models.CharField(max_length=16)
    side = models.CharField(max_length=4)
    size = models.DecimalField(max_digits=12, decimal_places=4)
    entry_price = models.DecimalField(max_digits=20, decimal_places=8)
    stoploss = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    takeprofit = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    open_time = models.DateTimeField(default=timezone.now)
    close_time = models.DateTimeField(null=True, blank=True)
    external_order_id = models.CharField(max_length=128, blank=True, null=True)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='OPEN')

    def __str__(self):
        return f'{self.master.username} {self.symbol} {self.side} {self.size}'

class FollowerTrade(models.Model):
    copy_profile = models.ForeignKey(CopyProfile, on_delete=models.CASCADE)
    master_trade = models.ForeignKey(MasterTrade, on_delete=models.CASCADE)
    follower_order_id = models.CharField(max_length=128, blank=True, null=True)
    executed_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    slippage = models.DecimalField(max_digits=12, decimal_places=6, default=0)
    status = models.CharField(max_length=32, default='PENDING')
    executed_time = models.DateTimeField(null=True, blank=True)

class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    plan_id = models.CharField(max_length=128)
    stripe_subscription_id = models.CharField(max_length=128)
    status = models.CharField(max_length=32)
    next_billing_date = models.DateTimeField(null=True, blank=True)

class Invoice(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=8, default='USD')
    stripe_invoice_id = models.CharField(max_length=128, blank=True, null=True)
    pdf_path = models.CharField(max_length=512, blank=True, null=True)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class TradeExecutionLog(models.Model):
    master_trade = models.ForeignKey(MasterTrade, on_delete=models.CASCADE)
    follower = models.ForeignKey(CopyProfile, on_delete=models.CASCADE)
    latency_ms = models.IntegerField(default=0)
    slippage_pips = models.DecimalField(max_digits=12, decimal_places=6, default=0)
    exec_result = models.CharField(max_length=128, blank=True, null=True)
    error_message = models.TextField(blank=True, null=True)


class StripeConnectAccount(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    stripe_account_id = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)
    charges_enabled = models.BooleanField(default=False)

class PaymentTransaction(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=8, default='USD')
    provider = models.CharField(max_length=32, default='stripe')
    provider_tx_id = models.CharField(max_length=128, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    success = models.BooleanField(default=False)
