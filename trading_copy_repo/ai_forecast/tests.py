
import os
import tempfile
import pandas as pd
from django.test import TestCase, Client
from .utils import get_historical_ohlcv

class ForecastTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_forecast_endpoint_returns_payload(self):
        resp = self.client.get('/api/forecast/?symbol=TESTSYM&days=30')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn('result', data)
        result = data['result']
        self.assertIn('ta', result)
        self.assertIn('prophet', result)
        self.assertIn('last_close', result)

    def test_upload_and_read_csv(self):
        # create a temp CSV and upload
        df = pd.DataFrame({
            'ds': pd.date_range('2020-01-01', periods=5, freq='D'),
            'open': [1,2,3,4,5],
            'high': [1.1,2.1,3.1,4.1,5.1],
            'low': [0.9,1.9,2.9,3.9,4.9],
            'close': [1.05,2.05,3.05,4.05,5.05],
            'volume': [100,110,120,130,140]
        })
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.csv')
        df.to_csv(tmp.name, index=False)
        tmp.close()
        with open(tmp.name, 'rb') as fh:
            resp = self.client.post('/api/upload_ohlcv/', {'file': fh, 'symbol': 'TESTCSV'})
            self.assertEqual(resp.status_code, 200)
        df2 = get_historical_ohlcv('TESTCSV', period_days=5)
        self.assertEqual(len(df2), 5)
        os.unlink(tmp.name)
