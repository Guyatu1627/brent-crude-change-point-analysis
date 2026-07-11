import numpy as np
import pandas as pd
import ruptures as rpt
import logging

logger = logging.getLogger(__name__)

class ChangePointDetector:
    """Class to perform classical offline change point detection using ruptures."""
    
    def __init__(self, data: np.ndarray):
        """
        Initialize with time series data (e.g. Prices or Returns).
        """
        self.data = np.array(data)
        self.algo = None
        self.change_points = []

    def detect_pelt(self, model="l2", pen=10):
        """
        Detect change points using the PELT algorithm.
        model: cost function (e.g. "l1", "l2", "rbf")
        pen: penalty value
        """
        try:
            self.algo = rpt.Pelt(model=model).fit(self.data)
            self.change_points = self.algo.predict(pen=pen)
            logger.info(f"PELT detection successful. Found {len(self.change_points)} change points.")
            return self.change_points
        except Exception as e:
            logger.error(f"Error in PELT detection: {e}")
            raise
            
    def detect_binseg(self, model="l2", n_bkps=5):
        """
        Detect change points using Binary Segmentation.
        model: cost function
        n_bkps: number of breakpoints to find
        """
        try:
            self.algo = rpt.Binseg(model=model).fit(self.data)
            self.change_points = self.algo.predict(n_bkps=n_bkps)
            logger.info(f"Binary Segmentation detection successful. Found {len(self.change_points)} change points.")
            return self.change_points
        except Exception as e:
            logger.error(f"Error in Binary Segmentation: {e}")
            raise

if __name__ == "__main__":
    print("Change Point Detector module loaded.")
