"""
Flask REST API for Brent Oil Price Change Point Analysis
Serves data, change points, events, and model results to frontend
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import numpy as np
from pathlib import Path
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Data paths
DATA_PATH = Path("../data")
PROCESSED_PATH = DATA_PATH / "processed"

# Load data at startup
try:
    df_prices = pd.read_csv(PROCESSED_PATH / "prices_processed.csv")
    df_prices['Date'] = pd.to_datetime(df_prices['Date'])
    
    df_events = pd.read_csv(DATA_PATH / "events.csv")
    df_events['Date'] = pd.to_datetime(df_events['Date'])
    
    # Load change point results if available
    try:
        results_df = pd.read_csv(PROCESSED_PATH / "changepoint_results.csv")
        cp_results = results_df.set_index('Parameter')['Value'].to_dict()
    except:
        cp_results = {}
    
    print("✓ Data loaded successfully")
except Exception as e:
    print(f"Warning: Could not load all data: {e}")


# ==================== API ENDPOINTS ====================

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'Brent Oil Analysis API'})


@app.route('/api/prices', methods=['GET'])
def get_prices():
    """Get historical price data with optional filtering"""
    try:
        # Query parameters
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        df = df_prices.copy()
        
        # Filter by date range
        if start_date:
            df = df[df['Date'] >= pd.to_datetime(start_date)]
        if end_date:
            df = df[df['Date'] <= pd.to_datetime(end_date)]
        
        # Convert to response format
        data = {
            'dates': df['Date'].astype(str).tolist(),
            'prices': df['Price'].tolist(),
            'returns': df['Log_Return'].tolist(),
            'volatility': df['Rolling_Vol'].tolist(),
            'count': len(df)
        }
        
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/changepoints', methods=['GET'])
def get_changepoints():
    """Get detected change points and structural break information"""
    try:
        if not cp_results:
            return jsonify({'success': False, 'error': 'No change point results available'}), 404
        
        data = {
            'change_point_index': int(cp_results.get('tau_median', 0)),
            'mean_before': float(cp_results.get('alpha_mean', 0)),
            'mean_after': float(cp_results.get('beta_mean', 0)),
            'volatility_before': float(cp_results.get('sigma1_mean', 0)),
            'volatility_after': float(cp_results.get('sigma2_mean', 0)),
            'status': 'detected' if cp_results else 'not_computed'
        }
        
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/events', methods=['GET'])
def get_events():
    """Get event data with optional category filtering"""
    try:
        category = request.args.get('category')
        
        df = df_events.copy()
        
        # Filter by category
        if category:
            df = df[df['Category'] == category]
        
        # Convert to response format
        events_list = []
        for _, row in df.iterrows():
            events_list.append({
                'date': row['Date'].strftime('%Y-%m-%d'),
                'event': row['Event'],
                'category': row['Category'],
                'impact_type': row['Impact_Type'],
                'description': row.get('Description', ''),
                'price_change_5d': float(row['Price_Change_5d']) if pd.notna(row['Price_Change_5d']) else None,
                'pct_change_5d': float(row['Pct_Change_5d']) if pd.notna(row['Pct_Change_5d']) else None
            })
        
        return jsonify({
            'success': True,
            'data': {
                'events': events_list,
                'count': len(events_list),
                'categories': df['Category'].unique().tolist()
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/events/categories', methods=['GET'])
def get_event_categories():
    """Get unique event categories"""
    try:
        categories = df_events['Category'].unique().tolist()
        return jsonify({
            'success': True,
            'data': {'categories': categories}
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get summary statistics"""
    try:
        data = {
            'total_records': len(df_prices),
            'total_events': len(df_events),
            'date_range': {
                'start': df_prices['Date'].min().strftime('%Y-%m-%d'),
                'end': df_prices['Date'].max().strftime('%Y-%m-%d')
            },
            'price_stats': {
                'mean': float(df_prices['Price'].mean()),
                'std': float(df_prices['Price'].std()),
                'min': float(df_prices['Price'].min()),
                'max': float(df_prices['Price'].max()),
                'median': float(df_prices['Price'].median())
            },
            'return_stats': {
                'mean': float(df_prices['Log_Return'].mean()),
                'std': float(df_prices['Log_Return'].std()),
                'min': float(df_prices['Log_Return'].min()),
                'max': float(df_prices['Log_Return'].max()),
                'skewness': float(df_prices['Log_Return'].skew()),
                'kurtosis': float(df_prices['Log_Return'].kurtosis())
            },
            'volatility_stats': {
                'mean': float(df_prices['Rolling_Vol'].mean()),
                'min': float(df_prices['Rolling_Vol'].min()),
                'max': float(df_prices['Rolling_Vol'].max())
            }
        }
        
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/event-impact', methods=['GET'])
def get_event_impact():
    """Get impact analysis for specific event"""
    try:
        event_id = request.args.get('event_id', type=int)
        
        if event_id is None or event_id >= len(df_events):
            return jsonify({'success': False, 'error': 'Invalid event_id'}), 400
        
        event = df_events.iloc[event_id]
        
        data = {
            'event': event['Event'],
            'date': event['Date'].strftime('%Y-%m-%d'),
            'category': event['Category'],
            'impact_type': event['Impact_Type'],
            'price_before': float(event['Price_Before_5d']) if pd.notna(event['Price_Before_5d']) else None,
            'price_after': float(event['Price_After_5d']) if pd.notna(event['Price_After_5d']) else None,
            'price_change': float(event['Price_Change_5d']) if pd.notna(event['Price_Change_5d']) else None,
            'pct_change': float(event['Pct_Change_5d']) if pd.notna(event['Pct_Change_5d']) else None
        }
        
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/time-window', methods=['GET'])
def get_time_window():
    """Get data for specific time window"""
    try:
        days = request.args.get('days', default=365, type=int)
        end_date = request.args.get('end_date')
        
        if end_date:
            end = pd.to_datetime(end_date)
        else:
            end = df_prices['Date'].max()
        
        start = end - pd.Timedelta(days=days)
        
        df = df_prices[(df_prices['Date'] >= start) & (df_prices['Date'] <= end)].copy()
        
        data = {
            'dates': df['Date'].astype(str).tolist(),
            'prices': df['Price'].tolist(),
            'returns': df['Log_Return'].tolist(),
            'window_days': days,
            'records': len(df)
        }
        
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """500 error handler"""
    return jsonify({'success': False, 'error': 'Internal server error'}), 500


# ==================== MAIN ====================

if __name__ == '__main__':
    print("Starting Brent Oil Analysis API...")
    print("Available endpoints:")
    print("  GET  /api/health - Health check")
    print("  GET  /api/prices - Historical prices")
    print("  GET  /api/changepoints - Change point results")
    print("  GET  /api/events - Event data")
    print("  GET  /api/events/categories - Event categories")
    print("  GET  /api/statistics - Summary statistics")
    print("  GET  /api/event-impact - Event impact details")
    print("  GET  /api/time-window - Data for time window")
    print("\nServer running at http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
