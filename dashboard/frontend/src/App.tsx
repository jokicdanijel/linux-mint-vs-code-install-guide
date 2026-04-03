import React, { useState, useEffect } from 'react';
import './App.css';

interface Widget {
  id: string;
  title: string;
  type: string;
  data: any;
}

function App() {
  const [widgets, setWidgets] = useState<Widget[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/dashboard');
      const data = await response.json();
      setWidgets(data.widgets);
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">🔄 Loading Hyperdashboard...</div>;
  }

  return (
    <div className="App">
      <header className="App-header">
        <h1>🎯 Hyperdashboard</h1>
        <p>Modern Data Visualization Platform</p>
      </header>
      
      <main className="dashboard-grid">
        {widgets.map((widget) => (
          <div key={widget.id} className="widget-card">
            <h3>{widget.title}</h3>
            <div className="widget-content">
              {widget.type === 'chart' && (
                <div className="chart-widget">
                  {widget.data.labels?.map((label: string, index: number) => (
                    <div key={label} className="chart-item">
                      <span>{label}: {widget.data.values[index]}%</span>
                      <div 
                        className="progress-bar"
                        style={{ 
                          width: `${widget.data.values[index]}%`,
                          backgroundColor: widget.data.colors[index]
                        }}
                      />
                    </div>
                  ))}
                </div>
              )}
              
              {widget.type === 'timeline' && (
                <div className="timeline-widget">
                  {widget.data.events?.map((event: any, index: number) => (
                    <div key={index} className={`timeline-item ${event.status}`}>
                      <span className="time">{event.time}</span>
                      <span className="event">{event.event}</span>
                      <span className="status">{event.status}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        ))}
      </main>
    </div>
  );
}

export default App;
