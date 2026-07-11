"""
Data preparation script for Brent oil price analysis
"""

import pandas as pd
import numpy as np
from pathlib import Path
import sys
import logging

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_loader import DataLoader
from src.utils import detect_outliers, normalize_data

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main data preparation pipeline"""
    
    logger.info("Starting data preparation pipeline")
    
    # Initialize data loader
    loader = DataLoader(data_path="data")
    
    # Load prices
    logger.info("Loading price data...")
    prices_df = loader.load_prices("BrentOilPrices.csv")
    logger.info(f"Loaded {len(prices_df)} records")
    
    # Preprocess
    logger.info("Preprocessing price data...")
    prices_df = loader.preprocess_prices(prices_df)
    logger.info(f"After preprocessing: {len(prices_df)} records")
    
    # Calculate returns
    logger.info("Calculating returns...")
    prices_df = loader.calculate_returns(prices_df, return_type='log')
    
    # Detect outliers
    logger.info("Detecting outliers...")
    outliers = detect_outliers(prices_df['Returns'].dropna().values, threshold=3.0)
    n_outliers = np.sum(outliers)
    logger.info(f"Found {n_outliers} outliers")
    
    # Get summary stats
    logger.info("Computing summary statistics...")
    stats = loader.get_summary_stats(prices_df)
    
    logger.info("Summary Statistics:")
    for key, value in stats.items():
        logger.info(f"  {key}: {value}")
    
    # Save processed data
    logger.info("Saving processed data...")
    output_dir = Path("data/processed")
    output_dir.mkdir(exist_ok=True)
    
    prices_df.to_csv(output_dir / "prices_processed.csv", index=False)
    logger.info(f"Saved to {output_dir / 'prices_processed.csv'}")
    
    # Save stats
    stats_df = pd.DataFrame([stats])
    stats_df.to_csv(output_dir / "summary_stats.csv", index=False)
    logger.info(f"Saved statistics to {output_dir / 'summary_stats.csv'}")
    
    logger.info("Data preparation completed successfully")


if __name__ == "__main__":
    main()
