import React from 'react';

import ForecastCard from './ForecastCard';

export default function MasterDashboard() {
  const sampleForecasts = {
    'EURUSD': { pred_high: 1.1200, pred_low: 1.1100, indicators: { macd: 0.3, momentum: 0.7 } }
  };
  return (
    <div className="card">
      <h2>Master Trader Dashboard</h2>
      <section>
        <h3>Account Monitoring</h3>
        <p>Balance: $10,000 | Equity: $9,800 | Open Trades: 2 | P/L: -$200</p>
      </section>
      <section>
        <h3>AI Forecasts</h3>
        <pre>{JSON.stringify(sampleForecasts, null, 2)}</pre>
      </section>
      <section>
        <h3>Trade Control</h3>
        <button>Approve AI Entry</button>
        <button>Bulk Close</button>
      </section>
    </div>
  );
}
