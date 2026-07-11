import React, { useState } from 'react';
import { PriceChart, VolatilityChart, EventsChart, StatisticsPanel } from './components/Charts';
import './App.css';

/**
 * Main Dashboard Application
 */
function App() {
    const [startDate, setStartDate] = useState('2015-01-01');
    const [endDate, setEndDate] = useState('2022-12-31');
    const [selectedCategory, setSelectedCategory] = useState('');
    const [showChangePoint, setShowChangePoint] = useState(true);

    return (
        <div className="App">
            <header className="App-header">
                <h1>Brent Oil Price Change Point Analysis</h1>
                <p>Analyzing how political and economic events affect oil prices</p>
            </header>

            <main className="App-main">
                {/* Control Panel */}
                <div className="control-panel">
                    <div className="control-group">
                        <label htmlFor="start-date">Start Date:</label>
                        <input
                            id="start-date"
                            type="date"
                            value={startDate}
                            onChange={(e) => setStartDate(e.target.value)}
                        />
                    </div>

                    <div className="control-group">
                        <label htmlFor="end-date">End Date:</label>
                        <input
                            id="end-date"
                            type="date"
                            value={endDate}
                            onChange={(e) => setEndDate(e.target.value)}
                        />
                    </div>

                    <div className="control-group">
                        <label htmlFor="category">Event Category:</label>
                        <select
                            id="category"
                            value={selectedCategory}
                            onChange={(e) => setSelectedCategory(e.target.value)}
                        >
                            <option value="">All Events</option>
                            <option value="Geopolitical">Geopolitical</option>
                            <option value="Supply">Supply</option>
                            <option value="Economic">Economic</option>
                            <option value="Policy">Policy</option>
                            <option value="Market">Market</option>
                        </select>
                    </div>

                    <div className="control-group">
                        <label htmlFor="show-cp">
                            <input
                                id="show-cp"
                                type="checkbox"
                                checked={showChangePoint}
                                onChange={(e) => setShowChangePoint(e.target.checked)}
                            />
                            Show Change Point
                        </label>
                    </div>
                </div>

                {/* Dashboard Panels */}
                <div className="dashboard-grid">
                    {/* Statistics */}
                    <section className="dashboard-panel full-width">
                        <StatisticsPanel />
                    </section>

                    {/* Price Chart */}
                    <section className="dashboard-panel">
                        <PriceChart
                            startDate={startDate}
                            endDate={endDate}
                            showChangePoint={showChangePoint}
                        />
                    </section>

                    {/* Volatility Chart */}
                    <section className="dashboard-panel">
                        <VolatilityChart startDate={startDate} endDate={endDate} />
                    </section>

                    {/* Events Chart */}
                    <section className="dashboard-panel full-width">
                        <EventsChart category={selectedCategory} />
                    </section>
                </div>
            </main>

            <footer className="App-footer">
                <p>Data: 1987-2022 | Methods: Bayesian Change Point Detection with PyMC</p>
                <p>© 2026 Birhan Energies | 10 Academy Week 10 Challenge</p>
            </footer>
        </div>
    );
}

export default App;
