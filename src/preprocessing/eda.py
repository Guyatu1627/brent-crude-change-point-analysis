import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import os
import sys

# Add src to path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))
from src.data_loader import DataLoader

def main():
    # Load and process data
    loader = DataLoader(os.path.join(os.path.dirname(__file__), '../../data'))
    prices_df = loader.load_prices('raw/BrentOilPrices.csv')
    prices_df = loader.preprocess_prices(prices_df)
    prices_df = loader.calculate_returns(prices_df, return_type='log')
    
    # Save processed data
    processed_path = os.path.join(os.path.dirname(__file__), '../../data/processed/brent_prices_processed.csv')
    prices_df.to_csv(processed_path, index=False)
    
    # Plot historical prices
    plt.figure(figsize=(12, 6))
    plt.plot(prices_df['Date'], prices_df['Price'], color='blue', alpha=0.7)
    plt.title('Brent Crude Oil Historical Prices (1987-2022)')
    plt.xlabel('Date')
    plt.ylabel('Price (USD/Barrel)')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(__file__), '../../data/processed/historical_prices.png'))
    plt.close()
    
    # Plot log returns (volatility)
    plt.figure(figsize=(12, 6))
    plt.plot(prices_df['Date'], prices_df['Returns'], color='red', alpha=0.5)
    plt.title('Brent Crude Oil Log Returns (Volatility)')
    plt.xlabel('Date')
    plt.ylabel('Log Return')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(__file__), '../../data/processed/log_returns.png'))
    plt.close()

if __name__ == "__main__":
    main()
