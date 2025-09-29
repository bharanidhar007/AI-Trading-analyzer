
import pandas as pd
import numpy as np
import datetime
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def get_historical_ohlcv(symbol: str, period_days: int = 90):
    """Return a pandas DataFrame with columns ['ds','open','high','low','close','volume'].
    Priority:
    1) If CSV exists at ai_forecast/data/{symbol}.csv, load that (expects ds,open,high,low,close,volume).
    2) Otherwise generate synthetic data (scaffold).
    """
    csv_path = Path(__file__).resolve().parent / 'data' / f'{symbol}.csv'
    if csv_path.exists():
        try:
            df = pd.read_csv(csv_path, parse_dates=['ds'])
            required = {'ds','open','high','low','close','volume'}
            if required.issubset(set(df.columns)):
                df = df[['ds','open','high','low','close','volume']].copy()
                df.sort_values('ds', inplace=True)
                df.reset_index(drop=True, inplace=True)
                return df
            else:
                logger.warning('CSV for %s missing required columns: %s', symbol, df.columns.tolist())
        except Exception as e:
            logger.warning('Failed to load CSV for %s: %s', symbol, e)

    # fallback synthetic data
    end = datetime.datetime.utcnow()
    dates = pd.date_range(end - datetime.timedelta(days=period_days), end, freq='D')
    n = len(dates)
    price = 100.0 + np.cumsum(np.random.randn(n)) * 0.5
    df = pd.DataFrame({
        'ds': dates,
        'open': price + np.random.randn(n)*0.1,
        'high': price + np.abs(np.random.randn(n))*0.5,
        'low': price - np.abs(np.random.randn(n))*0.5,
        'close': price + np.random.randn(n)*0.1,
        'volume': np.random.randint(100,1000,size=n)
    })
    df.reset_index(drop=True, inplace=True)
    return df

def compute_ta_indicators(df):
    """Compute simple TA indicators. Use TA-Lib if available, otherwise fallback simple versions."""
    try:
        import talib
        macd, macd_signal, macd_hist = talib.MACD(df['close'].values)
        momentum = talib.MOM(df['close'].values, timeperiod=10)
        rsi = talib.RSI(df['close'].values, timeperiod=14)
        return {
            'macd': float(macd[-1]) if macd is not None else None,
            'macd_signal': float(macd_signal[-1]) if macd_signal is not None else None,
            'momentum': float(momentum[-1]) if momentum is not None else None,
            'rsi': float(rsi[-1]) if rsi is not None else None,
        }
    except Exception as e:
        # fallback simple indicators
        logger.info('TA-Lib not available, using fallback indicators: %s', e)
        close = df['close']
        macd = close.ewm(span=12).mean() - close.ewm(span=26).mean()
        signal = macd.ewm(span=9).mean()
        momentum = close.diff(5).iloc[-1]
        # compute RSI fallback
        delta = close.diff()
        up = delta.clip(lower=0)
        down = -1 * delta.clip(upper=0)
        roll_up = up.rolling(14).mean()
        roll_down = down.rolling(14).mean().replace(0, 1e-9)
        rs = roll_up / roll_down
        rsi = 100 - (100 / (1 + rs))
        return {
            'macd': float(macd.iloc[-1]),
            'macd_signal': float(signal.iloc[-1]),
            'momentum': float(momentum),
            'rsi': float(rsi.iloc[-1]) if not pd.isna(rsi.iloc[-1]) else None
        }

def prophet_forecast(df, periods=7):
    """Use Prophet to forecast next `periods` values for 'close'. Fallback to simple linear trend if Prophet unavailable."""
    try:
        from prophet import Prophet
        m = Prophet()
        m.fit(df[['ds','close']].rename(columns={'close':'y'}))
        future = m.make_future_dataframe(periods=periods)
        forecast = m.predict(future)
        pred = forecast[['ds','yhat','yhat_lower','yhat_upper']].iloc[-periods:]
        return {
            'dates': pred['ds'].dt.strftime('%Y-%m-%d').tolist(),
            'yhat': pred['yhat'].round(6).tolist(),
            'yhat_lower': pred['yhat_lower'].round(6).tolist(),
            'yhat_upper': pred['yhat_upper'].round(6).tolist(),
        }
    except Exception as e:
        logger.info('Prophet not available, using linear trend fallback: %s', e)
        idx = np.arange(len(df))
        coeffs = np.polyfit(idx, df['close'].values, 1)
        slope, intercept = coeffs
        future_idx = np.arange(len(df), len(df)+periods)
        yhat = intercept + slope * future_idx
        yhat_lower = yhat * 0.995
        yhat_upper = yhat * 1.005
        dates = [(df['ds'].iloc[-1] + datetime.timedelta(days=i+1)).strftime('%Y-%m-%d') for i in range(periods)]
        return {
            'dates': dates,
            'yhat': [float(round(v,6)) for v in yhat],
            'yhat_lower': [float(round(v,6)) for v in yhat_lower],
            'yhat_upper': [float(round(v,6)) for v in yhat_upper],
        }
