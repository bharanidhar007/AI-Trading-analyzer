
import React from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, Bar, BarChart } from 'recharts';

export default function AnalyticsDashboard({ masterId = 1 }: { masterId?: number }) {
  const [earnings, setEarnings] = React.useState<any[]>([]);
  const [slippage, setSlippage] = React.useState<any[]>([]);
  React.useEffect(() => {
    axios.get(`/api/analytics/master-earnings/${masterId}/`).then(res => setEarnings(res.data.series)).catch(() => {});
    axios.get(`/api/analytics/slippage/${masterId}/`).then(res => setSlippage(res.data.series)).catch(() => {});
  }, [masterId]);

  return (
    <div className="card">
      <h2>Analytics</h2>
      <section>
        <h3>Earnings Over Time</h3>
        {earnings.length === 0 ? <p>No data</p> :
        <LineChart width={700} height={300} data={earnings}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="day" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="total" stroke="#82ca9d" />
        </LineChart>}
      </section>
      <section>
        <h3>Average Slippage Over Time</h3>
        {slippage.length === 0 ? <p>No data</p> :
        <BarChart width={700} height={300} data={slippage}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="day" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="avg_slippage" />
        </BarChart>}
      </section>
    </div>
  );
}
