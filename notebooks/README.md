# Notebooks

## Overview

This directory contains Jupyter notebooks for the Brent Oil Price Change Point Analysis project.

## Notebooks

### 1. `01_EDA.ipynb` - Exploratory Data Analysis
- Load and inspect Brent oil price data
- Compute summary statistics
- Visualize price trends over time
- Identify potential outliers and anomalies
- Analyze price volatility patterns

### 2. `02_Change_Point_Analysis.ipynb` - Bayesian Change Point Detection
- Implement Bayesian change point model using PyMC
- Perform MCMC sampling
- Analyze posterior distributions
- Identify structural breaks in the time series
- Visualize detected change points

### 3. `03_Event_Analysis.ipynb` - Event Impact Analysis
- Load and process events data
- Correlate events with detected change points
- Quantify impact of major events
- Perform statistical significance testing
- Generate insights and recommendations

## Running Notebooks

1. **Start Jupyter Lab**
   ```bash
   jupyter lab
   ```

2. **Navigate to notebook**
   ```
   Click on the notebook in the file browser
   ```

3. **Run cells**
   ```
   Shift + Enter to run cell
   Ctrl + Shift + Enter to run all cells
   ```

## Data Files

- `../data/BrentOilPrices.csv` - Historical Brent oil prices
- `../data/events.csv` - Major events affecting oil prices

## Dependencies

All dependencies are listed in `../requirements.txt`

## Best Practices

- Use markdown cells to document analysis steps
- Include visualizations with clear titles and labels
- Add comments explaining key analyses
- Version control notebooks in Git
- Restart kernel before final run to ensure reproducibility
