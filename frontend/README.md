# Brent Oil Dashboard Frontend

React-based interactive dashboard for visualizing Brent oil price analysis results.

## Installation

```bash
npm install
```

## Development

```bash
npm start
```

The dashboard will open at `http://localhost:3000`

## Build for Production

```bash
npm build
```

## Features

- **Price Timeline**: View historical Brent oil prices with interactive controls
- **Volatility Analysis**: Rolling 30-day volatility visualization
- **Event Timeline**: Major geopolitical and economic events with price impacts
- **Statistics Panel**: Summary statistics for prices, returns, and volatility
- **Date Range Filtering**: Select custom date ranges for analysis
- **Event Filtering**: Filter events by category (Geopolitical, Supply, Economic, etc.)
- **Change Point Indicator**: Visualize detected structural breaks in prices

## Configuration

Set the Flask API URL via environment variable:

```bash
REACT_APP_API_URL=http://localhost:5000/api npm start
```

Default: `http://localhost:5000/api`

## Dependencies

- **react**: UI framework
- **react-dom**: DOM rendering
- **recharts**: Data visualization charts
- **axios**: HTTP client (optional, using fetch for now)
- **date-fns**: Date utilities

## Component Structure

- `App.jsx`: Main dashboard component
- `components/Charts.jsx`: Chart components
- `services/apiService.js`: API communication layer

## API Integration

The dashboard communicates with the Flask backend via REST API endpoints:

- `/api/prices` - Historical price data
- `/api/changepoints` - Structural break results
- `/api/events` - Event data and impacts
- `/api/statistics` - Summary statistics

See [API README](../api/README.md) for endpoint details.

## Deployment

### Docker

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

### Production Build

```bash
npm run build
# Serves optimized build from build/ directory
```

## Future Enhancements

- Real-time data updates via WebSocket
- Export functionality (PDF, CSV)
- Model comparison visualizations
- Advanced filtering and search
- Mobile app (React Native)
- Predictive analytics integration
