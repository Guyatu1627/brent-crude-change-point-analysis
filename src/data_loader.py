"""
Data loading and processing utilities for Brent oil price analysis
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Dict, Any
import logging

logger = logging.getLogger(__name__)


class DataLoader:
    """Load and process Brent oil price data"""
    
    def __init__(self, data_path: str = "data"):
        """
        Initialize data loader
        
        Args:
            data_path: Path to data directory
        """
        self.data_path = Path(data_path)
        self.prices_df = None
        self.events_df = None
    
    def load_prices(self, filename: str = "BrentOilPrices.csv") -> pd.DataFrame:
        """
        Load Brent oil prices from CSV
        
        Args:
            filename: Name of CSV file
            
        Returns:
            DataFrame with price data
        """
        filepath = self.data_path / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"Price data file not found: {filepath}")
        
        try:
            self.prices_df = pd.read_csv(filepath)
            logger.info(f"Loaded {len(self.prices_df)} price records")
            return self.prices_df
        except Exception as e:
            logger.error(f"Error loading price data: {e}")
            raise
    
    def load_events(self, filename: str = "events.csv") -> pd.DataFrame:
        """
        Load events data
        
        Args:
            filename: Name of events CSV file
            
        Returns:
            DataFrame with event data
        """
        filepath = self.data_path / filename
        
        if not filepath.exists():
            logger.warning(f"Events file not found: {filepath}")
            return None
        
        try:
            self.events_df = pd.read_csv(filepath)
            logger.info(f"Loaded {len(self.events_df)} events")
            return self.events_df
        except Exception as e:
            logger.error(f"Error loading events data: {e}")
            raise
    
    def preprocess_prices(self, df: pd.DataFrame = None) -> pd.DataFrame:
        """
        Preprocess price data
        
        Args:
            df: DataFrame to process (uses self.prices_df if None)
            
        Returns:
            Processed DataFrame
        """
        if df is None:
            df = self.prices_df.copy()
        else:
            df = df.copy()
        
        if df is None:
            raise ValueError("No price data loaded")
        
        # Parse date column
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'], format='%d-%b-%y', errors='coerce')
        
        # Convert price to numeric
        if 'Price' in df.columns:
            df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
        
        # Handle missing values
        df = df.dropna(subset=['Date', 'Price'])
        df = df.sort_values('Date').reset_index(drop=True)
        
        logger.info(f"Preprocessed data shape: {df.shape}")
        return df
    
    def calculate_returns(self, df: pd.DataFrame = None, 
                         return_type: str = 'log') -> pd.DataFrame:
        """
        Calculate price returns
        
        Args:
            df: DataFrame with price data
            return_type: 'simple' or 'log'
            
        Returns:
            DataFrame with returns column added
        """
        if df is None:
            df = self.prices_df.copy()
        else:
            df = df.copy()
        
        if 'Price' not in df.columns:
            raise ValueError("Price column not found")
        
        if return_type == 'log':
            df['Returns'] = np.log(df['Price'] / df['Price'].shift(1))
        else:
            df['Returns'] = df['Price'].pct_change()
        
        return df
    
    def get_summary_stats(self, df: pd.DataFrame = None) -> Dict[str, Any]:
        """
        Calculate summary statistics
        
        Args:
            df: DataFrame with price data
            
        Returns:
            Dictionary with statistics
        """
        if df is None:
            df = self.prices_df
        
        if df is None:
            raise ValueError("No price data loaded")
        
        price_col = 'Price' if 'Price' in df.columns else df.columns[1]
        
        stats = {
            'count': len(df),
            'start_date': df['Date'].min() if 'Date' in df.columns else None,
            'end_date': df['Date'].max() if 'Date' in df.columns else None,
            'mean_price': df[price_col].mean(),
            'median_price': df[price_col].median(),
            'std_price': df[price_col].std(),
            'min_price': df[price_col].min(),
            'max_price': df[price_col].max(),
        }
        
        return stats


def load_and_prepare_data(data_path: str = "data") -> Tuple[pd.DataFrame, Dict]:
    """
    Convenience function to load and prepare all data
    
    Args:
        data_path: Path to data directory
        
    Returns:
        Tuple of (prices_df, stats_dict)
    """
    loader = DataLoader(data_path)
    prices = loader.load_prices()
    prices = loader.preprocess_prices(prices)
    prices = loader.calculate_returns(prices)
    stats = loader.get_summary_stats(prices)
    
    return prices, stats
