import React, { useState, useEffect } from 'react';
import {
    LineChart, Line, AreaChart, Area, BarChart, Bar,
    XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';
import apiService from '../services/apiService';

/**
 * PriceChart Component
 * Displays historical Brent oil prices with optional change point indicator
 */
export function PriceChart({ startDate, endDate, showChangePoint }) {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [changePoint, setChangePoint] = useState(null);

    useEffect(() => {
        const loadData = async () => {
            try {
                setLoading(true);

                // Get prices
                const priceResponse = await apiService.getPrices(startDate, endDate);
                if (priceResponse.success) {
                    const chartData = priceResponse.data.dates.map((date, index) => ({
                        date,
                        price: priceResponse.data.prices[index],
                        return: priceResponse.data.returns[index],
                        volatility: priceResponse.data.volatility[index]
                    }));
                    setData(chartData);
                }

                // Get change point if requested
                if (showChangePoint) {
                    const cpResponse = await apiService.getChangepoints();
                    if (cpResponse.success) {
                        setChangePoint(cpResponse.data);
                    }
                }
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, [startDate, endDate, showChangePoint]);

    if (loading) return <div>Loading price data...</div>;
    if (error) return <div>Error: {error}</div>;

    return (
        <div style={{ width: '100%', height: 400 }}>
            <h3>Brent Oil Price</h3>
            <ResponsiveContainer width="100%" height="100%">
                <LineChart data={data} margin={{ top: 5, right: 30, left: 0, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="date" />
                    <YAxis />
                    <Tooltip />
                    <Legend />
                    <Line
                        type="monotone"
                        dataKey="price"
                        stroke="#8884d8"
                        dot={false}
                        name="Price (USD/barrel)"
                    />
                    {changePoint && (
                        <Line
                            type="monotone"
                            dataKey="changePoint"
                            stroke="#ff7300"
                            name="Change Point"
                        />
                    )}
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}

/**
 * VolatilityChart Component
 * Displays rolling volatility over time
 */
export function VolatilityChart({ startDate, endDate }) {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadData = async () => {
            try {
                setLoading(true);
                const response = await apiService.getPrices(startDate, endDate);
                if (response.success) {
                    const chartData = response.data.dates.map((date, index) => ({
                        date,
                        volatility: response.data.volatility[index] || 0
                    }));
                    setData(chartData);
                }
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, [startDate, endDate]);

    if (loading) return <div>Loading volatility data...</div>;
    if (error) return <div>Error: {error}</div>;

    return (
        <div style={{ width: '100%', height: 300 }}>
            <h3>Rolling Volatility (30-day)</h3>
            <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={data} margin={{ top: 5, right: 30, left: 0, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="date" />
                    <YAxis />
                    <Tooltip />
                    <Area
                        type="monotone"
                        dataKey="volatility"
                        stroke="#82ca9d"
                        fill="#82ca9d"
                        name="Volatility"
                    />
                </AreaChart>
            </ResponsiveContainer>
        </div>
    );
}

/**
 * EventsChart Component
 * Displays major events as markers on a timeline
 */
export function EventsChart({ category }) {
    const [events, setEvents] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadData = async () => {
            try {
                setLoading(true);
                const response = await apiService.getEvents(category);
                if (response.success) {
                    // Prepare data for bar chart showing event impacts
                    const impactData = response.data.events
                        .filter(e => e.pct_change_5d !== null)
                        .slice(0, 10) // Top 10 for clarity
                        .map(e => ({
                            event: e.event.substring(0, 20) + '...',
                            impact: e.pct_change_5d
                        }));
                    setEvents(impactData);
                }
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, [category]);

    if (loading) return <div>Loading events data...</div>;
    if (error) return <div>Error: {error}</div>;

    return (
        <div style={{ width: '100%', height: 300 }}>
            <h3>Event Impacts (5-day window)</h3>
            <ResponsiveContainer width="100%" height="100%">
                <BarChart data={events} margin={{ top: 5, right: 30, left: 0, bottom: 60 }}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis
                        dataKey="event"
                        angle={-45}
                        textAnchor="end"
                        height={100}
                    />
                    <YAxis />
                    <Tooltip />
                    <Bar dataKey="impact" fill="#8884d8" name="% Price Change" />
                </BarChart>
            </ResponsiveContainer>
        </div>
    );
}

/**
 * StatisticsPanel Component
 * Displays summary statistics
 */
export function StatisticsPanel() {
    const [stats, setStats] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadData = async () => {
            try {
                setLoading(true);
                const response = await apiService.getStatistics();
                if (response.success) {
                    setStats(response.data);
                }
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, []);

    if (loading) return <div>Loading statistics...</div>;
    if (error) return <div>Error: {error}</div>;
    if (!stats) return <div>No statistics available</div>;

    const { price_stats, return_stats, volatility_stats } = stats;

    return (
        <div style={{ padding: '20px', backgroundColor: '#f5f5f5', borderRadius: '8px' }}>
            <h3>Summary Statistics</h3>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '20px' }}>
                <div>
                    <h4>Price Statistics</h4>
                    <p>Mean: ${price_stats?.mean?.toFixed(2)}</p>
                    <p>Std Dev: ${price_stats?.std?.toFixed(2)}</p>
                    <p>Min: ${price_stats?.min?.toFixed(2)}</p>
                    <p>Max: ${price_stats?.max?.toFixed(2)}</p>
                </div>

                <div>
                    <h4>Return Statistics</h4>
                    <p>Mean: {(return_stats?.mean * 100)?.toFixed(4)}%</p>
                    <p>Std Dev: {(return_stats?.std * 100)?.toFixed(4)}%</p>
                    <p>Skewness: {return_stats?.skewness?.toFixed(4)}</p>
                    <p>Kurtosis: {return_stats?.kurtosis?.toFixed(4)}</p>
                </div>

                <div>
                    <h4>Volatility Statistics</h4>
                    <p>Mean: {(volatility_stats?.mean * 100)?.toFixed(4)}%</p>
                    <p>Min: {(volatility_stats?.min * 100)?.toFixed(4)}%</p>
                    <p>Max: {(volatility_stats?.max * 100)?.toFixed(4)}%</p>
                </div>
            </div>
        </div>
    );
}

export default {
    PriceChart,
    VolatilityChart,
    EventsChart,
    StatisticsPanel
};
