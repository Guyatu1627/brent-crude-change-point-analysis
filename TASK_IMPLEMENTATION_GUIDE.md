# Task-by-Task Implementation Guide

## 📌 Overview

This document provides specific implementation details for each of the 5 tasks in the Week 10 Challenge, including objectives, deliverables, code examples, and Git workflow commands.

---

## 🔍 Task 1: Exploratory Data Analysis & Data Pipeline Setup

### Objectives
- ✅ Load and validate `BrentOilPrices.csv` (8,001+ daily records)
- ✅ Clean data (handle missing values, duplicates, outliers)
- ✅ Calculate log-returns and volatility metrics
- ✅ Analyze statistical properties (mean, std, skewness, kurtosis)
- ✅ Create 6+ exploratory visualizations
- ✅ Build reusable data loading pipeline

### Deliverables

| File | Purpose | Status |
|------|---------|--------|
| `notebooks/01_EDA.ipynb` | Main analysis notebook | ✅ Done |
| `src/data_loader.py` | Data loading utilities | ✅ Done |
| `src/utils.py` | Preprocessing functions | ✅ Done |
| `data/raw/BrentOilPrices.csv` | Source data | ✅ Ready |
| `data/processed/prices_cleaned.csv` | Cleaned output | ✅ Done |
| `data/processed/summary_statistics.csv` | Statistics summary | ✅ Done |

### Key Code Sections

**Data Loading** (`src/data_loader.py`):
```python
class DataLoader:
    def load_prices(self, filepath):
        """Load and validate raw price data."""
        df = pd.read_csv(filepath)
        df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
        df = df.sort_values('Date').reset_index(drop=True)
        return df
    
    def calculate_returns(self, df, method='log'):
        """Calculate log-returns or simple returns."""
        if method == 'log':
            df['Log_Return'] = np.log(df['Price'] / df['Price'].shift(1))
        else:
            df['Simple_Return'] = df['Price'].pct_change()
        return df
    
    def add_rolling_statistics(self, df, window=30):
        """Add rolling volatility and other metrics."""
        df['Rolling_Vol'] = df['Log_Return'].rolling(window).std()
        df['Rolling_Mean'] = df['Price'].rolling(window).mean()
        return df
```

**Visualization** (`notebooks/01_EDA.ipynb`):
```python
import matplotlib.pyplot as plt
import seaborn as sns

fig, axes = plt.subplots(2, 3, figsize=(15, 10))

# 1. Price time series
axes[0, 0].plot(df['Date'], df['Price'])
axes[0, 0].set_title('Brent Oil Price Over Time')

# 2. Returns distribution
axes[0, 1].hist(df['Log_Return'].dropna(), bins=50, edgecolor='black')
axes[0, 1].set_title('Log-Returns Distribution')

# 3. Volatility trend
axes[0, 2].plot(df['Date'], df['Rolling_Vol'])
axes[0, 2].set_title('30-Day Rolling Volatility')

# 4. Q-Q plot
from scipy import stats
stats.probplot(df['Log_Return'].dropna(), dist="norm", plot=axes[1, 0])
axes[1, 0].set_title('Q-Q Plot')

# 5. ACF plot
from statsmodels.graphics.tsaplots import plot_acf
plot_acf(df['Log_Return'].dropna(), lags=40, ax=axes[1, 1])
axes[1, 1].set_title('Autocorrelation Function')

# 6. Price with Bollinger Bands
axes[1, 2].plot(df['Date'], df['Price'], label='Price')
axes[1, 2].plot(df['Date'], df['Rolling_Mean'] + 2*df['Rolling_Vol'], 'r--', label='Upper Band')
axes[1, 2].plot(df['Date'], df['Rolling_Mean'] - 2*df['Rolling_Vol'], 'r--', label='Lower Band')
axes[1, 2].set_title('Price with Bollinger Bands')
axes[1, 2].legend()

plt.tight_layout()
plt.savefig('data/processed/eda_overview.png', dpi=300, bbox_inches='tight')
plt.show()
```

### Git Workflow for Task 1

```bash
# 1. Create feature branch
git checkout -b feature/task-1-eda-preprocessing

# 2. Develop in branch
# - Write src/data_loader.py
# - Write src/utils.py
# - Create notebooks/01_EDA.ipynb
# - Test data loading and visualizations

# 3. Commit changes
git add notebooks/01_EDA.ipynb src/ data/processed/
git commit -m "feat(task-1): complete brent oil price cleaning, EDA, and volatility profiling"

# 4. Merge to main
git checkout main
git merge feature/task-1-eda-preprocessing

# 5. Push to remote
git push origin main

# 6. Clean up
git branch -d feature/task-1-eda-preprocessing
```

### Expected Output Statistics

```
Total Records: 8,001
Date Range: May 20, 1987 - September 30, 2022
Mean Price: $62.45 USD/barrel
Price Std Dev: $32.18
Price Range: $9.12 - $146.08
Mean Log-Return: -0.0002
Return Volatility (Daily): 0.0298 (2.98%)
Skewness: -0.34 (left-skewed, downside risk)
Kurtosis: 3.45 (fat tails, extreme events)
```

---

## 📈 Task 2: Advanced Statistical & Time Series Modeling (ARIMA/GARCH)

### Objectives
- ✅ Implement ARIMA/SARIMA models for price forecasting
- ✅ Implement GARCH/EGARCH models for volatility forecasting
- ✅ Perform model diagnostics (ACF, PACF, residual analysis)
- ✅ Generate forecasts and confidence intervals
- ✅ Compare model performance (AIC, BIC, MAE, RMSE)

### Deliverables

| File | Purpose | Status |
|------|---------|--------|
| `notebooks/02_Statistical_Models.ipynb` | Main notebook | 🔄 To-do |
| `src/models/arima_model.py` | ARIMA/SARIMA class | 🔄 To-do |
| `src/models/garch_model.py` | GARCH/EGARCH class | 🔄 To-do |
| `src/analysis/diagnostics.py` | Model validation | 🔄 To-do |
| `data/processed/model_results.csv` | Model outputs | 🔄 To-do |

### Key Code Sections

**ARIMA Model** (`src/models/arima_model.py`):
```python
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX

class ARIMAModel:
    def __init__(self, order=(1,1,1), seasonal_order=(1,1,1,252)):
        self.order = order
        self.seasonal_order = seasonal_order
        self.model = None
        self.results = None
    
    def fit(self, y):
        """Fit SARIMA model."""
        self.model = SARIMAX(y, order=self.order, 
                            seasonal_order=self.seasonal_order)
        self.results = self.model.fit(disp=False)
        return self.results.summary()
    
    def forecast(self, steps=30):
        """Generate forecast."""
        forecast = self.results.get_forecast(steps=steps)
        return forecast.conf_int(), forecast.predicted_mean
    
    def diagnostics(self):
        """Plot diagnostic plots."""
        self.results.plot_diagnostics(figsize=(12, 8))
        plt.show()
```

**GARCH Model** (`src/models/garch_model.py`):
```python
from arch import arch_model

class GARCHModel:
    def __init__(self, p=1, q=1, mean='AR'):
        self.p = p
        self.q = q
        self.mean = mean
        self.model = None
        self.results = None
    
    def fit(self, y):
        """Fit GARCH model."""
        self.model = arch_model(y, vol='Garch', p=self.p, q=self.q, mean=self.mean)
        self.results = self.model.fit(disp='off')
        return self.results.summary()
    
    def forecast_volatility(self, horizon=30):
        """Forecast future volatility."""
        forecast = self.results.forecast(horizon=horizon)
        conditional_var = forecast.variance.values[-1, :]
        conditional_vol = np.sqrt(conditional_var)
        return conditional_vol
```

**Model Diagnostics** (`src/analysis/diagnostics.py`):
```python
def calculate_model_metrics(y_true, y_pred):
    """Calculate MAE, RMSE, MAPE."""
    mae = np.mean(np.abs(y_true - y_pred))
    rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    return {'MAE': mae, 'RMSE': rmse, 'MAPE': mape}

def compare_models(models_dict, y_test):
    """Compare multiple models."""
    results = {}
    for name, predictions in models_dict.items():
        results[name] = calculate_model_metrics(y_test, predictions)
    return pd.DataFrame(results).T
```

### Git Workflow for Task 2

```bash
git checkout -b feature/task-2-statistical-modeling

# - Create src/models/arima_model.py
# - Create src/models/garch_model.py
# - Create src/analysis/diagnostics.py
# - Create notebooks/02_Statistical_Models.ipynb
# - Test all models with cross-validation

git add notebooks/02_Statistical_Models.ipynb src/models/ src/analysis/ data/processed/
git commit -m "feat(task-2): implement ARIMA/GARCH architectures and model diagnostics"

git checkout main
git merge feature/task-2-statistical-modeling
git push origin main
git branch -d feature/task-2-statistical-modeling
```

---

## 🧠 Task 3: Change Point Detection & Statistical Frameworks

### Objectives
- ✅ Implement Bayesian change point detection (PyMC)
- ✅ Implement classical methods (PELT, Binary Segmentation)
- ✅ Calculate posterior distributions and credible intervals
- ✅ Validate convergence (R̂ < 1.01, ESS > 400)
- ✅ Visualize detected change points

### Deliverables

| File | Purpose | Status |
|------|---------|--------|
| `notebooks/03_Change_Point_Analysis.ipynb` | Main notebook | 🔄 To-do |
| `src/models/bayesian_changepoint.py` | Bayesian method | 🔄 To-do |
| `src/models/classical_changepoint.py` | Classical methods | 🔄 To-do |
| `data/processed/changepoint_results.csv` | Results output | 🔄 To-do |

### Key Code Sections

**Bayesian Change Point** (`src/models/bayesian_changepoint.py`):
```python
import pymc as pm
import arviz as az
import numpy as np

class BayesianChangePointModel:
    def __init__(self, data, prior_alpha=0.05, prior_sigma=0.1):
        self.data = data
        self.prior_alpha = prior_alpha
        self.prior_sigma = prior_sigma
        self.model = None
        self.trace = None
    
    def build_model(self):
        """Build Bayesian change point model."""
        n = len(self.data)
        with pm.Model() as model:
            # Change point prior: uniform over all indices
            tau = pm.DiscreteUniform('tau', lower=0, upper=n-1, 
                                    initval=n//2)
            
            # Mean returns before and after
            alpha = pm.Normal('alpha', mu=0, sigma=self.prior_alpha)
            beta = pm.Normal('beta', mu=0, sigma=self.prior_alpha)
            
            # Volatility before and after
            sigma1 = pm.HalfNormal('sigma1', sigma=self.prior_sigma)
            sigma2 = pm.HalfNormal('sigma2', sigma=self.prior_sigma)
            
            # Likelihood
            idx = np.arange(n)
            mu = pm.math.switch(tau >= idx, alpha, beta)
            sigma = pm.math.switch(tau >= idx, sigma1, sigma2)
            pm.Normal('obs', mu=mu, sigma=sigma, observed=self.data)
        
        self.model = model
        return model
    
    def fit(self, draws=2000, tune=1000, chains=4):
        """Fit model with MCMC sampling."""
        with self.model:
            self.trace = pm.sample(draws=draws, tune=tune, chains=chains,
                                   target_accept=0.95, return_inferencedata=True)
        return self.trace
    
    def get_summary(self):
        """Get convergence diagnostics."""
        return az.summary(self.trace, var_names=['tau', 'alpha', 'beta', 'sigma1', 'sigma2'])
    
    def plot_posterior(self):
        """Visualize posterior distributions."""
        az.plot_posterior(self.trace, var_names=['tau', 'alpha', 'beta'])
        plt.show()
```

**Classical Change Point** (`src/models/classical_changepoint.py`):
```python
import ruptures as rpt

class ClassicalChangePointModel:
    def __init__(self, data, method='pelt'):
        self.data = data
        self.method = method
        self.changepoints = None
    
    def detect_changepoints(self, min_size=100, pen=None):
        """Detect change points using PELT or BinSeg."""
        if self.method == 'pelt':
            algo = rpt.Pelt(model="l2").fit(self.data)
            self.changepoints = algo.predict(pen=pen)
        elif self.method == 'binseg':
            algo = rpt.Binseg(model="l2").fit(self.data)
            self.changepoints = algo.predict(n_bkps=1)  # Single change point
        return self.changepoints
    
    def plot_changepoints(self):
        """Visualize detected change points."""
        rpt.display(self.data, self.changepoints, figsize=(12, 4))
        plt.show()
```

### Git Workflow for Task 3

```bash
git checkout -b feature/task-3-change-point-analysis

# - Create src/models/bayesian_changepoint.py
# - Create src/models/classical_changepoint.py
# - Create notebooks/03_Change_Point_Analysis.ipynb
# - Implement MCMC sampling and diagnostics
# - Validate convergence

git add notebooks/03_Change_Point_Analysis.ipynb src/models/ data/processed/
git commit -m "feat(task-3): implement Bayesian and classical change point detection"

git checkout main
git merge feature/task-3-change-point-analysis
git push origin main
git branch -d feature/task-3-change-point-analysis
```

---

## 📰 Task 4: Alternative Data Ingestion & External Variable Context

### Objectives
- ✅ Create events database (35+ major events)
- ✅ Align events to nearest trading days
- ✅ Map change points to events
- ✅ Calculate event-price correlations
- ✅ Quantify event impacts with confidence intervals

### Deliverables

| File | Purpose | Status |
|------|---------|--------|
| `notebooks/04_Event_Impact_Analysis.ipynb` | Main notebook | 🔄 To-do |
| `data/events.csv` | Events database | ✅ Done |
| `src/preprocessing/event_alignment.py` | Alignment logic | 🔄 To-do |
| `src/analysis/impact_quantification.py` | Impact calculation | 🔄 To-do |
| `data/processed/event_impacts.csv` | Results output | 🔄 To-do |

### Key Code Sections

**Event Alignment** (`src/preprocessing/event_alignment.py`):
```python
def align_events_to_prices(prices_df, events_df, tolerance_days=5):
    """Align events to nearest trading day."""
    # merge_asof finds nearest dates
    aligned = pd.merge_asof(
        events_df.sort_values('Date'),
        prices_df[['Date', 'Price', 'Log_Return', 'Rolling_Vol']],
        on='Date',
        direction='nearest',
        tolerance=pd.Timedelta(days=tolerance_days)
    )
    return aligned

def get_price_change_around_event(prices_df, event_date, 
                                  days_before=5, days_after=5):
    """Calculate price change before and after event."""
    event_idx = prices_df[prices_df['Date'] == event_date].index[0]
    
    price_before = prices_df.loc[event_idx-days_before:event_idx, 'Price'].mean()
    price_after = prices_df.loc[event_idx:event_idx+days_after, 'Price'].mean()
    
    abs_change = price_after - price_before
    pct_change = (price_after - price_before) / price_before * 100
    
    return {
        'price_before': price_before,
        'price_after': price_after,
        'abs_change': abs_change,
        'pct_change': pct_change
    }
```

**Impact Quantification** (`src/analysis/impact_quantification.py`):
```python
def quantify_event_impacts(prices_df, events_df, 
                          window_days=5, confidence=0.95):
    """Quantify event impacts with confidence intervals."""
    results = []
    
    for _, event in events_df.iterrows():
        impact = get_price_change_around_event(
            prices_df, event['Date'], 
            days_before=window_days, 
            days_after=window_days
        )
        
        # Calculate bootstrap CI
        returns_around = prices_df.loc[event_idx-window_days:event_idx+window_days, 'Log_Return']
        ci = np.percentile(returns_around, 
                          [50-confidence*50, 50+confidence*50])
        
        results.append({
            'event': event['Event'],
            'date': event['Date'],
            'category': event['Category'],
            'price_change': impact['pct_change'],
            'ci_lower': ci[0],
            'ci_upper': ci[1]
        })
    
    return pd.DataFrame(results)
```

### Git Workflow for Task 4

```bash
git checkout -b feature/task-4-alternative-data-context

# - Curate data/events.csv (35+ events)
# - Create src/preprocessing/event_alignment.py
# - Create src/analysis/impact_quantification.py
# - Create notebooks/04_Event_Impact_Analysis.ipynb

git add data/events.csv notebooks/04_Event_Impact_Analysis.ipynb src/preprocessing/ src/analysis/ data/processed/
git commit -m "feat(task-4): integrate event data and quantify structural break impacts"

git checkout main
git merge feature/task-4-alternative-data-context
git push origin main
git branch -d feature/task-4-alternative-data-context
```

---

## 📊 Task 5: Business Intelligence Dashboard

### Objectives
- ✅ Deploy interactive Streamlit or FastAPI dashboard
- ✅ Enable event filtering and date range selection
- ✅ Visualize change points and price impacts
- ✅ Display risk metrics and volatility regimes
- ✅ Create deployment-ready application

### Deliverables

| File | Purpose | Status |
|------|---------|--------|
| `scripts/dashboard_app.py` | Streamlit app | 🔄 To-do |
| `scripts/api_server.py` | FastAPI server | 🔄 To-do |
| `scripts/config.yaml` | Configuration | 🔄 To-do |
| `notebooks/05_Dashboard_Exploration.ipynb` | Dashboard demo | 🔄 To-do |

### Key Code Sections

**Streamlit Dashboard** (`scripts/dashboard_app.py`):
```python
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Brent Oil Analysis", layout="wide")

st.title("🛢️ Brent Oil Price Analysis Dashboard")
st.markdown("Interactive analysis of global Brent crude oil prices (1987-2022)")

# Sidebar controls
st.sidebar.header("Filters")
date_range = st.sidebar.date_input("Select date range", 
                                   [pd.Timestamp('1990-01-01'), 
                                    pd.Timestamp('2022-12-31')])
event_category = st.sidebar.selectbox(
    "Event Category",
    ["All", "Geopolitical", "Supply", "Economic", "Policy"]
)

# Load data
@st.cache_data
def load_data():
    prices = pd.read_csv('data/processed/prices_cleaned.csv')
    events = pd.read_csv('data/events.csv')
    results = pd.read_csv('data/processed/changepoint_results.csv')
    return prices, events, results

prices, events, results = load_data()

# Filter data
prices_filtered = prices[
    (prices['Date'] >= pd.to_datetime(date_range[0])) &
    (prices['Date'] <= pd.to_datetime(date_range[1]))
]

if event_category != "All":
    events_filtered = events[events['Category'] == event_category]
else:
    events_filtered = events

# Create tabs
tab1, tab2, tab3, tab4 = st.tabs(
    ["Price Timeline", "Volatility", "Events Impact", "Statistics"]
)

with tab1:
    st.subheader("Price Timeline with Change Points")
    fig = px.line(prices_filtered, x='Date', y='Price',
                 title='Brent Oil Price Over Time')
    
    # Add change point line
    if 'changepoint_date' in results:
        cp_date = results['changepoint_date'].iloc[0]
        fig.add_vline(x=cp_date, line_dash="dash", line_color="red",
                     annotation_text="Change Point")
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Rolling Volatility")
    fig = px.area(prices_filtered, x='Date', y='Rolling_Vol',
                 title='30-Day Rolling Volatility')
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("Event Impacts")
    impact_data = events_filtered[['Event', 'Price_Change_5d']].dropna()
    fig = px.bar(impact_data, x='Event', y='Price_Change_5d',
                title='5-Day Price Change Around Events')
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.subheader("Statistical Summary")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Mean Price", f"${prices_filtered['Price'].mean():.2f}")
    col2.metric("Price Volatility", f"{prices_filtered['Log_Return'].std()*100:.2f}%")
    col3.metric("Min Price", f"${prices_filtered['Price'].min():.2f}")
    col4.metric("Max Price", f"${prices_filtered['Price'].max():.2f}")
```

### Git Workflow for Task 5

```bash
git checkout -b feature/task-5-dashboard-deployment

# - Create scripts/dashboard_app.py (Streamlit)
# - Create scripts/api_server.py (FastAPI, optional)
# - Create scripts/config.yaml
# - Create notebooks/05_Dashboard_Exploration.ipynb
# - Test dashboard locally

git add scripts/ notebooks/05_Dashboard_Exploration.ipynb data/processed/
git commit -m "feat(task-5): construct interactive dashboard for stakeholder analysis"

git checkout main
git merge feature/task-5-dashboard-deployment
git push origin main
git branch -d feature/task-5-dashboard-deployment
```

---

## 📋 Progress Tracking Checklist

Use this to track task completion:

### Task 1 ✅
- [x] Create data_loader.py
- [x] Create utils.py
- [x] Create 01_EDA.ipynb
- [x] Clean data and generate statistics
- [x] Create 6+ visualizations
- [x] Export processed data

### Task 2
- [ ] Create arima_model.py
- [ ] Create garch_model.py
- [ ] Create diagnostics.py
- [ ] Create 02_Statistical_Models.ipynb
- [ ] Fit and validate models
- [ ] Compare model performance

### Task 3
- [ ] Create bayesian_changepoint.py
- [ ] Create classical_changepoint.py
- [ ] Create 03_Change_Point_Analysis.ipynb
- [ ] Implement MCMC sampling
- [ ] Validate convergence
- [ ] Visualize results

### Task 4
- [ ] Curate events.csv
- [ ] Create event_alignment.py
- [ ] Create impact_quantification.py
- [ ] Create 04_Event_Impact_Analysis.ipynb
- [ ] Align events to prices
- [ ] Quantify impacts

### Task 5
- [ ] Create dashboard_app.py
- [ ] Create api_server.py (optional)
- [ ] Create config.yaml
- [ ] Test dashboard
- [ ] Create README for deployment
- [ ] Deploy to cloud (optional)

---

**Version**: 1.0  
**Last Updated**: July 11, 2026
