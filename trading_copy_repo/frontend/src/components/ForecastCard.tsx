import React from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';

export default function ForecastCard({ symbol = 'EURUSD' }: { symbol?: string }) {
  const [data, setData] = React.useState<any | null>(null);
  const [loading, setLoading] = React.useState(false);

  React.useEffect(() => {
    setLoading(true);
    axios.get(`/api/forecast/?symbol=${symbol}`).then(res => {
      setData(res.data.result);
    }).catch(err => {
      console.error(err);
    }).finally(() => setLoading(false));
  }, [symbol]);

  if (loading) return <div>Loading forecast...</div>;
  if (!data) return <div>No forecast available</div>;

  const chartData = data.prophet.dates.map((d: string, i: number) => ({
    date: d,
    yhat: data.prophet.yhat[i],
    upper: data.prophet.yhat_upper[i],
    lower: data.prophet.yhat_lower[i]
  }));

  return (
    <div>
      <h4>AI Forecast - {data.symbol}</h4>
      <p>Last close: {data.last_close}</p>
      <div style={{ width: '100%', height: 300 }}>
        <LineChart width={700} height={300} data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="date" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="yhat" stroke="#8884d8" strokeWidth={2} dot />
        </LineChart>
      </div>
      <pre>Indicators: {JSON.stringify(data.ta, null, 2)}</pre>
    </div>
  );
}
