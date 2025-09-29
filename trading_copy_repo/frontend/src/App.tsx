import AnalyticsDashboard from './components/AnalyticsDashboard';
import React from 'react';
import MasterDashboard from './components/MasterDashboard';
import CopyDashboard from './components/CopyDashboard';
import './styles.css';

export default function App() {
  const [view, setView] = React.useState<'master'|'copy'|'analytics'>('master');
  return (
    <div className="app">
      <header>
        <h1>Copy Trading Platform (Mock)</h1>
        <div className="nav">
          <button onClick={() => setView('master')}>Master</button>
          <button onClick={() => setView('copy')}>Copy Trader</button>
        </div>
      </header>
      <main>
        {view === 'master' ? <MasterDashboard /> : view === 'copy' ? <CopyDashboard /> : <AnalyticsDashboard />}
      </main>
    </div>
  );
}
