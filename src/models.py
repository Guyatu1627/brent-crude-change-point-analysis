"""
Bayesian change point analysis models using PyMC
"""

import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
from typing import Dict, Tuple, Any
import logging

logger = logging.getLogger(__name__)


class BayesianChangePointModel:
    """
    Bayesian change point detection model using PyMC
    """
    
    def __init__(self, data: np.ndarray, changepoint_prior: str = 'uniform'):
        """
        Initialize model
        
        Args:
            data: Time series data for analysis
            changepoint_prior: Prior distribution for change point ('uniform', 'geometric')
        """
        self.data = data
        self.n = len(data)
        self.changepoint_prior = changepoint_prior
        self.model = None
        self.trace = None
        self.posterior_predictive = None
    
    def build_model(self, lambda1: float = 1.0, lambda2: float = 1.0):
        """
        Build Bayesian change point model
        
        Args:
            lambda1: Prior mean for rate before change point
            lambda2: Prior mean for rate after change point
        """
        with pm.Model() as model:
            # Priors
            if self.changepoint_prior == 'uniform':
                tau = pm.DiscreteUniform('tau', lower=0, upper=self.n - 1)
            else:
                tau = pm.Geometric('tau', p=1.0 / self.n)
            
            alpha = pm.Exponential('alpha', lam=1.0 / lambda1)
            beta = pm.Exponential('beta', lam=1.0 / lambda2)
            
            # Model
            idx = np.arange(self.n)
            lambda_t = pm.math.switch(tau >= idx, alpha, beta)
            
            # Likelihood
            pm.Normal('obs', mu=0, sigma=lambda_t, observed=self.data)
            
            self.model = model
    
    def fit(self, draws: int = 2000, tune: int = 1000, chains: int = 2):
        """
        Fit model using MCMC
        
        Args:
            draws: Number of MCMC draws
            tune: Number of tuning steps
            chains: Number of MCMC chains
            
        Returns:
            Trace object
        """
        if self.model is None:
            raise ValueError("Model not built. Call build_model first.")
        
        with self.model:
            self.trace = pm.sample(
                draws=draws,
                tune=tune,
                chains=chains,
                return_inferencedata=True,
                progressbar=True,
                cores=1
            )
        
        logger.info("Model fitting completed")
        return self.trace
    
    def predict(self):
        """
        Generate posterior predictive samples
        
        Returns:
            Posterior predictive
        """
        if self.model is None or self.trace is None:
            raise ValueError("Model not fitted. Call fit first.")
        
        with self.model:
            self.posterior_predictive = pm.sample_posterior_predictive(
                self.trace,
                return_inferencedata=True
            )
        
        return self.posterior_predictive
    
    def get_change_point(self) -> Dict[str, Any]:
        """
        Get estimated change point from posterior
        
        Returns:
            Dictionary with change point information
        """
        if self.trace is None:
            raise ValueError("Model not fitted")
        
        tau_samples = self.trace.posterior['tau'].values.flatten()
        
        return {
            'mode': float(np.argmax(np.bincount(tau_samples.astype(int)))),
            'mean': float(np.mean(tau_samples)),
            'median': float(np.median(tau_samples)),
            'std': float(np.std(tau_samples)),
            'credible_interval': (
                float(np.percentile(tau_samples, 2.5)),
                float(np.percentile(tau_samples, 97.5))
            ),
            'samples': tau_samples
        }
    
    def get_summary(self) -> pd.DataFrame:
        """
        Get parameter summary
        
        Returns:
            Summary DataFrame
        """
        if self.trace is None:
            raise ValueError("Model not fitted")
        
        return az.summary(self.trace)
    
    def plot_diagnostics(self):
        """
        Plot trace and posterior diagnostics
        """
        if self.trace is None:
            raise ValueError("Model not fitted")
        
        az.plot_trace(self.trace)


class MultipleChangePointModel:
    """
    Model for detecting multiple change points
    """
    
    def __init__(self, data: np.ndarray, n_changepoints: int = 2):
        """
        Initialize model
        
        Args:
            data: Time series data
            n_changepoints: Number of change points to detect
        """
        self.data = data
        self.n = len(data)
        self.n_changepoints = n_changepoints
        self.model = None
        self.trace = None
    
    def build_model(self):
        """
        Build model with multiple change points
        """
        with pm.Model() as model:
            # Ordered change points
            taus = pm.math.sort(
                pm.Categorical(
                    'taus',
                    p=np.ones(self.n) / self.n,
                    shape=self.n_changepoints
                )
            )
            
            # Rates for each segment
            rates = pm.Exponential('rates', lam=1.0, shape=self.n_changepoints + 1)
            
            # Assign rate to each observation
            idx = np.arange(self.n)
            rate_t = pm.math.switch(
                idx < taus[0],
                rates[0],
                pm.math.switch(
                    idx < taus[1] if self.n_changepoints > 1 else False,
                    rates[1],
                    rates[-1]
                )
            )
            
            # Likelihood
            pm.Normal('obs', mu=0, sigma=rate_t, observed=self.data)
            
            self.model = model
    
    def fit(self, draws: int = 2000, tune: int = 1000):
        """
        Fit model
        
        Args:
            draws: Number of MCMC draws
            tune: Number of tuning steps
            
        Returns:
            Trace
        """
        if self.model is None:
            raise ValueError("Model not built")
        
        with self.model:
            self.trace = pm.sample(
                draws=draws,
                tune=tune,
                return_inferencedata=True,
                progressbar=True
            )
        
        return self.trace


def model_comparison(model1_trace, model2_trace) -> Dict[str, float]:
    """
    Compare two models using WAIC and LOO
    
    Args:
        model1_trace: First model's trace
        model2_trace: Second model's trace
        
    Returns:
        Dictionary with comparison metrics
    """
    waic1 = az.waic(model1_trace)
    waic2 = az.waic(model2_trace)
    
    loo1 = az.loo(model1_trace)
    loo2 = az.loo(model2_trace)
    
    return {
        'waic_diff': waic1.waic - waic2.waic,
        'waic_se': np.sqrt(waic1.waic_se**2 + waic2.waic_se**2),
        'loo_diff': loo1.loo - loo2.loo,
        'loo_se': np.sqrt(loo1.loo_se**2 + loo2.loo_se**2),
        'model1_waic': waic1.waic,
        'model2_waic': waic2.waic,
    }
