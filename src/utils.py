"""
Utility functions for analysis
"""

import numpy as np
import pandas as pd
from typing import Tuple, List
import logging

logger = logging.getLogger(__name__)


def detect_outliers(data: np.ndarray, threshold: float = 3.0) -> np.ndarray:
    """
    Detect outliers using z-score method
    
    Args:
        data: Input array
        threshold: Z-score threshold
        
    Returns:
        Boolean array indicating outliers
    """
    z_scores = np.abs((data - np.nanmean(data)) / np.nanstd(data))
    return z_scores > threshold


def normalize_data(data: np.ndarray) -> Tuple[np.ndarray, float, float]:
    """
    Normalize data to zero mean and unit variance
    
    Args:
        data: Input array
        
    Returns:
        Tuple of (normalized_data, mean, std)
    """
    mean = np.nanmean(data)
    std = np.nanstd(data)
    normalized = (data - mean) / std
    return normalized, mean, std


def smooth_data(data: np.ndarray, window_size: int = 7) -> np.ndarray:
    """
    Apply moving average smoothing
    
    Args:
        data: Input array
        window_size: Window size for moving average
        
    Returns:
        Smoothed array
    """
    return pd.Series(data).rolling(window=window_size, center=True).mean().values


def calculate_volatility(returns: np.ndarray, window_size: int = 30) -> np.ndarray:
    """
    Calculate rolling volatility
    
    Args:
        returns: Array of returns
        window_size: Window size for rolling calculation
        
    Returns:
        Array of volatility values
    """
    return pd.Series(returns).rolling(window=window_size).std().values


def find_change_points_simple(data: np.ndarray, threshold: float = 2.0) -> List[int]:
    """
    Simple change point detection using differences
    
    Args:
        data: Input array
        threshold: Threshold for detecting changes
        
    Returns:
        List of indices where changes occur
    """
    diff = np.abs(np.diff(data))
    change_points = np.where(diff > threshold * np.std(diff))[0]
    return change_points.tolist()


def align_dates_with_events(prices_df: pd.DataFrame, 
                           events_df: pd.DataFrame) -> pd.DataFrame:
    """
    Merge price data with event dates
    
    Args:
        prices_df: DataFrame with prices and dates
        events_df: DataFrame with event dates and descriptions
        
    Returns:
        Merged DataFrame
    """
    if events_df is None or len(events_df) == 0:
        return prices_df.copy()
    
    prices_df = prices_df.copy()
    events_df = events_df.copy()
    
    # Ensure date columns are datetime
    prices_df['Date'] = pd.to_datetime(prices_df['Date'])
    events_df['Date'] = pd.to_datetime(events_df['Date'])
    
    # Merge
    merged = pd.merge_asof(
        prices_df.sort_values('Date'),
        events_df.sort_values('Date'),
        on='Date',
        direction='nearest',
        tolerance=pd.Timedelta(days=5)
    )
    
    return merged


def get_price_change_around_event(prices_df: pd.DataFrame, 
                                 event_date: pd.Timestamp,
                                 days_before: int = 5,
                                 days_after: int = 5) -> dict:
    """
    Calculate price changes around an event
    
    Args:
        prices_df: DataFrame with price data
        event_date: Date of event
        days_before: Number of days before event
        days_after: Number of days after event
        
    Returns:
        Dictionary with price changes
    """
    start_date = event_date - pd.Timedelta(days=days_before)
    end_date = event_date + pd.Timedelta(days=days_after)
    
    window = prices_df[
        (prices_df['Date'] >= start_date) & 
        (prices_df['Date'] <= end_date)
    ].copy()
    
    if len(window) == 0:
        return None
    
    price_before = window[window['Date'] < event_date]['Price'].iloc[-1] if len(window[window['Date'] < event_date]) > 0 else None
    price_after = window[window['Date'] > event_date]['Price'].iloc[0] if len(window[window['Date'] > event_date]) > 0 else None
    
    result = {
        'event_date': event_date,
        'price_before': price_before,
        'price_after': price_after,
        'price_change': price_after - price_before if (price_before and price_after) else None,
        'pct_change': ((price_after - price_before) / price_before * 100) if (price_before and price_after) else None,
    }
    
    return result


def create_lagged_features(df: pd.DataFrame, 
                          lag_days: int = 7) -> pd.DataFrame:
    """
    Create lagged price features
    
    Args:
        df: DataFrame with price data
        lag_days: Number of lags to create
        
    Returns:
        DataFrame with lagged features
    """
    df = df.copy()
    
    for i in range(1, lag_days + 1):
        df[f'Price_lag_{i}'] = df['Price'].shift(i)
    
    return df.dropna()


def create_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create technical analysis indicators
    
    Args:
        df: DataFrame with price data
        
    Returns:
        DataFrame with indicators
    """
    df = df.copy()
    
    # Simple Moving Average
    df['SMA_7'] = df['Price'].rolling(window=7).mean()
    df['SMA_30'] = df['Price'].rolling(window=30).mean()
    
    # Exponential Moving Average
    df['EMA_12'] = df['Price'].ewm(span=12).mean()
    df['EMA_26'] = df['Price'].ewm(span=26).mean()
    
    # MACD
    df['MACD'] = df['EMA_12'] - df['EMA_26']
    
    # Bollinger Bands
    df['BB_MA'] = df['Price'].rolling(window=20).mean()
    df['BB_Std'] = df['Price'].rolling(window=20).std()
    df['BB_Upper'] = df['BB_MA'] + (df['BB_Std'] * 2)
    df['BB_Lower'] = df['BB_MA'] - (df['BB_Std'] * 2)
    
    # RSI
    delta = df['Price'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    
    return df
