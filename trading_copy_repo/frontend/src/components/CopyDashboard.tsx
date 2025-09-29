import React from 'react';

export default function CopyDashboard() {
  const sampleTrades = [
    { symbol: 'EURUSD', side: 'BUY', size: 0.5, executed_price: 1.1150, pl: 12.5 },
    { symbol: 'AAPL', side: 'SELL', size: 1, executed_price: 178.3, pl: -8.0 }
  ];
  return (
    <div className="card">
      <h2>Copy Trader Dashboard</h2>
      <section>
        <h3>Mirrored Trades</h3>
        <table>
          <thead><tr><th>Symbol</th><th>Side</th><th>Size</th><th>Price</th><th>P/L</th></tr></thead>
          <tbody>
            {sampleTrades.map((t,i) => (
              <tr key={i}>
                <td>{t.symbol}</td><td>{t.side}</td><td>{t.size}</td><td>{t.executed_price}</td><td>{t.pl}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
      <section>
        <h3>Risk Settings</h3>
        <p>Lot Multiplier: 1.0 | Equity Stop: 20% | Max Daily Loss: $100</p>
        <button>Pause Copying</button>
      </section>
    </div>
  );
}
