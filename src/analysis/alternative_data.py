import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

class AlternativeDataMerger:
    """Class to merge oil price data with alternative datasets like macroeconomic events."""
    
    def __init__(self, price_df: pd.DataFrame, events_df: pd.DataFrame):
        """
        Initialize with price data and events data.
        """
        self.price_df = price_df.copy()
        self.events_df = events_df.copy()
        
    def merge_events(self) -> pd.DataFrame:
        """Merge events into price data by finding closest dates."""
        try:
            if 'Date' not in self.price_df.columns or 'Date' not in self.events_df.columns:
                raise ValueError("Both dataframes must contain a 'Date' column.")
            
            # Ensure datetime type
            self.price_df['Date'] = pd.to_datetime(self.price_df['Date'])
            self.events_df['Date'] = pd.to_datetime(self.events_df['Date'])
            
            # Sort by date
            self.price_df = self.price_df.sort_values('Date')
            self.events_df = self.events_df.sort_values('Date')
            
            # Merge_asof finds the nearest date backwards or forwards
            merged_df = pd.merge_asof(self.price_df, self.events_df, on='Date', direction='backward')
            logger.info("Successfully merged alternative event data.")
            return merged_df
        except Exception as e:
            logger.error(f"Error merging alternative data: {e}")
            raise

if __name__ == "__main__":
    print("Alternative Data Merger module loaded.")
