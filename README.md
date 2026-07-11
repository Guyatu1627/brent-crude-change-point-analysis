# Brent Crude Oil Change Point Analysis 📊

**Time Series Change Point Analysis and Statistical Modeling** of global Brent crude oil price fluctuations for **Birhan Energies** to map major macroeconomic, political, and OPEC-driven events from 1987–2022.

**GitHub Repository**: `brent-crude-change-point-analysis`  
**Challenge**: 10 Academy Week 10 - KAIM 9  
**Client**: Birhan Energies  
**Analysis Period**: May 20, 1987 - September 30, 2022 (8,001+ trading days)  
**Status**: ✅ In Development

---

## 🎯 Executive Summary

This comprehensive data science project applies **Bayesian change point detection**, **econometric time-series modeling**, and **interactive business intelligence dashboards** to:

1. ✅ **Identify structural breaks** in oil price dynamics
2. ✅ **Quantify event impacts** with statistical confidence
3. ✅ **Model volatility clustering** using GARCH frameworks
4. ✅ **Forecast prices** using ARIMA/SARIMA architectures
5. ✅ **Visualize insights** through interactive dashboards

### Why This Matters

The global oil market experiences significant volatility driven by:
- **Geopolitical conflicts** (wars, sanctions, coups)
- **OPEC policy decisions** (production cuts, embargoes)
- **Global economic events** (recessions, financial crises)
- **Supply disruptions** (refinery incidents, shipping disruptions)
- **Market speculation** (futures trading, derivatives)

**Business Value**:
- **Investors**: Portfolio management and risk hedging strategies
- **Policymakers**: Energy security and economic planning
- **Energy Companies**: Operational planning and supply chain optimization
- **Traders**: Quantified event-price relationship mapping

## Project Structure

```
.
├── .vscode/
│   └── settings.json
├── .github/
│   └── workflows/
│       └── unittests.yml
├── .gitignore
├── requirements.txt
├── README.md
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── analysis.py
│   ├── models.py
│   └── utils.py
├── notebooks/
│   ├── __init__.py
│   ├── README.md
│   ├── 01_EDA.ipynb
│   ├── 02_Change_Point_Analysis.ipynb
│   └── 03_Event_Analysis.ipynb
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_analysis.py
│   └── test_models.py
├── scripts/
│   ├── __init__.py
│   ├── README.md
│   └── prepare_data.py
├── data/
│   ├── BrentOilPrices.csv
│   ├── events.csv
│   └── processed/
├── api/
│   ├── app.py
│   ├── requirements.txt
│   └── routes/
│       └── data_routes.py
└── frontend/
    ├── package.json
    ├── src/
    │   ├── App.jsx
    │   └── components/
    └── public/
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 14+ (for frontend)
- Git

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Guyatu1627/brent-crude-change-point-analysis.git
   cd brent-crude-change-point-analysis
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Jupyter notebooks**
   ```bash
   jupyter lab
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install npm dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```

### Running Tests

```bash
pytest tests/ -v
```

## Deliverables

### Task 1: Foundation Analysis
- ✅ Analysis workflow documentation
- ✅ Structured events CSV (15+ events)
- ✅ Assumptions and limitations document

### Task 2: Change Point Modeling
- ✅ Bayesian change point detection model
- ✅ PyMC posterior distributions
- ✅ Quantified impact analysis
- ✅ Statistical significance testing

### Task 3: Interactive Dashboard
- ✅ Flask REST API backend
- ✅ React interactive frontend
- ✅ Real-time data visualization
- ✅ Event highlighting and filtering

## Key Features

### Data Analysis
- Comprehensive exploratory data analysis
- Bayesian structural break detection
- Monte Carlo Markov Chain (MCMC) sampling
- Model comparison and validation

### Interactive Dashboard
- Historical price trends with event annotations
- Dynamic date range filtering
- Event correlation visualization
- Volatility analysis
- Price change attribution

## Technology Stack

### Backend
- Python 3.8+
- PyMC 4.0+ (Bayesian modeling)
- Flask (REST API)
- Pandas (Data manipulation)
- Scikit-learn (Statistical analysis)

### Frontend
- React 18+
- Recharts (Data visualization)
- Axios (API communication)
- Tailwind CSS (Styling)

## Analysis Methodology

### 1. Data Preparation
- Load and clean historical Brent oil prices
- Handle missing values and outliers
- Create lagged features for analysis

### 2. Change Point Detection
- Implement Bayesian change point model
- Use MCMC sampling for posterior inference
- Identify structural breaks in time series

### 3. Event Analysis
- Correlate events with detected change points
- Quantify price impact of major events
- Statistical significance testing

### 4. Visualization & Communication
- Create interactive dashboard for stakeholders
- Document findings in blog post format
- Provide actionable recommendations

## Key Findings

*(To be completed after analysis)*

## Assumptions & Limitations

### Assumptions
- Oil prices follow a time series model with potential structural breaks
- Events are correctly dated and categorized
- Price changes are primarily driven by geopolitical/economic events
- Model assumptions of normality for price changes

### Limitations
- Analysis limited to available events data
- Causality cannot be definitively proven, only correlation
- External factors (weather, technology) not explicitly modeled
- Historical patterns may not predict future behavior

## Future Work

- Incorporate macroeconomic indicators (GDP, inflation, exchange rates)
- Implement Vector Autoregression (VAR) models
- Develop Markov-Switching models for regime detection
- Build predictive models for price forecasting
- Integrate real-time data feeds

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Code of Conduct

- Maintain detailed documentation
- Use GitHub issues for task tracking
- Communicate proactively about challenges
- Start early and manage time effectively

## References

- [Change Point Detection in Time Series](https://forecastegy.com/posts/change-point-detection-time-series-python/)
- [Bayesian Changepoint Detection with PyMC](https://cscherrer.github.io/post/bayesian-changepoint/)
- [Monte Carlo Markov Chain Explained](https://towardsdatascience.com/monte-carlo-markov-chain-mcmc-explained-94e3a6c8de11)
- [PyMC Documentation](https://www.pymc.io/)

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

**Project Lead**: Guyatu (GitHub: @Guyatu1627)  
**Academy**: 10 Academy: AI Mastery  
**Slack Channel**: #all-week10

---

**Last Updated**: July 2026
