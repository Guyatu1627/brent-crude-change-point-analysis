# Flask Backend API Setup

To run the Flask backend:

## Installation

```bash
cd api
pip install -r requirements.txt
```

## Running the Server

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Health Check
- `GET /api/health` - Check API status

### Price Data
- `GET /api/prices?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD` - Get price data with optional date filtering
- `GET /api/time-window?days=365&end_date=YYYY-MM-DD` - Get data for specific time window

### Change Points
- `GET /api/changepoints` - Get detected structural breaks and change point information

### Events
- `GET /api/events?category=Geopolitical` - Get events with optional category filter
- `GET /api/events/categories` - Get unique event categories
- `GET /api/event-impact?event_id=0` - Get impact analysis for specific event

### Statistics
- `GET /api/statistics` - Get summary statistics and distributions

## Example Requests

```bash
# Get health status
curl http://localhost:5000/api/health

# Get all price data
curl http://localhost:5000/api/prices

# Get data for last 90 days
curl "http://localhost:5000/api/time-window?days=90"

# Get geopolitical events
curl "http://localhost:5000/api/events?category=Geopolitical"

# Get change point results
curl http://localhost:5000/api/changepoints
```

## CORS Configuration

The API has CORS enabled to allow requests from the React frontend running on different ports.

## Response Format

All endpoints return JSON in the format:
```json
{
  "success": true/false,
  "data": {...},
  "error": "error message if applicable"
}
```
