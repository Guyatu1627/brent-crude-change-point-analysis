import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.tsa.arima.model import ARIMA
from arch import arch_model
from sklearn.metrics import mean_squared_error, mean_absolute_error
import logging

logger = logging.getLogger(__name__)

class TimeSeriesModeler:
    """Class to handle ARIMA and GARCH modeling for Brent oil prices."""
    
    def __init__(self, data: pd.Series):
        """
        Initialize with a pandas Series of time series data (e.g. Prices or Returns).
        """
        self.data = data
        self.arima_model = None
        self.arima_results = None
        self.garch_model = None
        self.garch_results = None
        
    def fit_arima(self, order=(1, 1, 1)):
        """Fit an ARIMA model."""
        try:
            self.arima_model = ARIMA(self.data, order=order)
            self.arima_results = self.arima_model.fit()
            logger.info(f"ARIMA{order} fitted successfully.")
            return self.arima_results
        except Exception as e:
            logger.error(f"Error fitting ARIMA: {e}")
            raise
            
    def fit_garch(self, p=1, q=1, vol='GARCH'):
        """Fit a GARCH/EGARCH model."""
        try:
            # Arch model typically expects returns, usually scaled by 100 for stability
            self.garch_model = arch_model(self.data * 100, vol=vol, p=p, q=q, rescale=False)
            self.garch_results = self.garch_model.fit(disp='off')
            logger.info(f"{vol}({p},{q}) fitted successfully.")
            return self.garch_results
        except Exception as e:
            logger.error(f"Error fitting GARCH: {e}")
            raise
            
    def evaluate_arima(self, test_data: pd.Series):
        """Evaluate ARIMA model using MAE and RMSE."""
        if self.arima_results is None:
            raise ValueError("ARIMA model is not fitted yet.")
        
        predictions = self.arima_results.forecast(steps=len(test_data))
        mae = mean_absolute_error(test_data, predictions)
        rmse = np.sqrt(mean_squared_error(test_data, predictions))
        
        return {'MAE': mae, 'RMSE': rmse}

if __name__ == "__main__":
    # Test script execution
    print("Time Series Modeler module loaded.")
