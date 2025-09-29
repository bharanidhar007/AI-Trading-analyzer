
from django.test import TestCase
from .models import MasterTrade, CopyProfile, BrokerAccount
from django.contrib.auth.models import User
from .tasks import broadcast_trade

class BroadcastTaskTest(TestCase):
    def setUp(self):
        self.master = User.objects.create_user(username='m1', password='pass')
        self.follower_user = User.objects.create_user(username='f1', password='pass')
        self.broker = BrokerAccount.objects.create(owner=self.master, broker_type='mock', account_id='ACC1')
        self.copy_profile = CopyProfile.objects.create(user=self.follower_user, lot_multiplier=1.0)
        self.trade = MasterTrade.objects.create(master=self.master, broker_account=self.broker, symbol='TEST', side='BUY', size=1.0, entry_price=100.0)

    def test_broadcast_runs(self):
        res = broadcast_trade(self, self.trade.pk)
        # Should return dict with replicated_trades
        self.assertIsInstance(res, dict)
        self.assertIn('replicated_trades', res)
