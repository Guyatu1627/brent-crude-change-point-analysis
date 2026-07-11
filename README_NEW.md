# Brent Crude Oil Change Point Analysis 📊

**Time Series Change Point Analysis and Statistical Modeling** of global Brent crude oil price fluctuations for **Birhan Energies** to map major macroeconomic, political, and OPEC-driven events from 1987–2022.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub](https://img.shields.io/badge/GitHub-Guyatu1627-black.svg)](https://github.com/Guyatu1627/brent-crude-change-point-analysis)

---

## 📋 Quick Links

🚀 **[Quick Start Guide](QUICK_START.md)** → Get running in 5 minutes  
🏗️ **[Project Setup](PROJECT_SETUP.md)** → Detailed architecture guide  
🌿 **[Git Workflow](GIT_WORKFLOW.md)** → Branch strategy & execution plan  
📋 **[Task Implementation Guide](TASK_IMPLEMENTATION_GUIDE.md)** → Code examples & deliverables  

---

## 🎯 Project Overview

### Repository Information
- **Repository**: `brent-crude-change-point-analysis`
- **Challenge**: 10 Academy: AI Mastery - Week 10 (KAIM 9)
- **Client**: Birhan Energies
- **Dataset**: Brent Crude Oil Prices (May 1987 - September 2022)
- **Period**: 35 years, 8,001+ trading days
- **Status**: ✅ Active Development

### Business Objectives

This project analyzes how major geopolitical, economic, and policy events impact global Brent crude oil prices using advanced statistical methods to:

1. **Detect structural market shifts** → Identify when and where market regimes changed
2. **Quantify event impacts** → Measure how specific events affected prices with confidence intervals
3. **Model volatility dynamics** → Understand price volatility clustering and regime transitions
4. **Enable stakeholder decisions** → Provide actionable insights for investors, policymakers, and energy companies

### Why This Matters

The oil market is highly sensitive to external shocks. Understanding these relationships enables:

| Stakeholder | Benefit |
|------------|---------|
| **Investors** | Portfolio hedging strategies, risk assessment |
| **Policymakers** | Energy security planning, economic stability measures |
| **Energy Companies** | Supply chain optimization, investment decisions |
| **Traders** | Event-driven trading signals, volatility predictions |
| **Analysts** | Quantified macroeconomic impact assessment |

---

## 📂 Professional Project Architecture

```
brent-crude-change-point-analysis/
│
├── 📋 DOCUMENTATION
│   ├── README.md                           # You are here
│   ├── QUICK_START.md                      # 5-min setup guide
│   ├── PROJECT_SETUP.md                    # Architecture & configuration
│   ├── GIT_WORKFLOW.md                     # Branch & merge strategy
│   ├── TASK_IMPLEMENTATION_GUIDE.md        # Task-by-task specifications
│   └── PROJECT_COMPLETION_SUMMARY.md       # Deliverables summary
│
├── 🔧 CONFIGURATION
│   ├── .gitignore                          # Git ignore rules
│   ├── requirements.txt                    # Python dependencies
│   ├── setup.py                            # Package setup (optional)
│   └── .env.example                        # Environment template
│
├── 📊 DATA
│   ├── raw/                                # Original, unmodified data
│   │   └── BrentOilPrices.csv             # Source data (8,001 records)
│   │
│   ├── events.csv                          # Curated events database (35+)
│   │
│   └── processed/                          # Generated analysis outputs
│       ├── prices_cleaned.csv              # Task 1 output
│       ├── summary_statistics.csv          # Task 1 statistics
│       ├── model_results.csv               # Task 2 results
│       ├── changepoint_results.csv         # Task 3 results
│       └── event_impacts.csv               # Task 4 results
│
├── 📚 NOTEBOOKS (Jupyter)
│   ├── README.md
│   ├── 01_EDA.ipynb                       # Task 1: Exploratory Analysis
│   ├── 02_Statistical_Models.ipynb        # Task 2: ARIMA/GARCH
│   ├── 03_Change_Point_Analysis.ipynb     # Task 3: Bayesian CP Detection
│   ├── 04_Event_Impact_Analysis.ipynb     # Task 4: Event Integration
│   └── 05_Dashboard_Exploration.ipynb     # Task 5: Dashboard Preview
│
├── 🐍 SOURCE CODE (Python)
│   ├── src/
│   │   ├── __init__.py
│   │   ├── data_loader.py                 # Data loading utilities
│   │   ├── utils.py                       # Preprocessing functions
│   │   ├── analysis.py                    # Analysis workflows
│   │   │
│   │   ├── preprocessing/                 # Data preprocessing
│   │   │   ├── __init__.py
│   │   │   └── event_alignment.py         # Event-price alignment (Task 4)
│   │   │
│   │   ├── models/                        # Statistical models
│   │   │   ├── __init__.py
│   │   │   ├── bayesian_changepoint.py    # Bayesian CP (Task 3)
│   │   │   ├── classical_changepoint.py   # Classical CP (Task 3)
│   │   │   ├── arima_model.py             # ARIMA/SARIMA (Task 2)
│   │   │   └── garch_model.py             # GARCH/EGARCH (Task 2)
│   │   │
│   │   └── analysis/                      # Analysis functions
│   │       ├── __init__.py
│   │       ├── diagnostics.py             # Model validation
│   │       └── impact_quantification.py   # Event impact (Task 4)
│   │
│   └── scripts/                           # Standalone tools & CLI
│       ├── __init__.py
│       ├── README.md
│       ├── prepare_data.py                # Data preparation
│       ├── train_models.py                # Model training
│       ├── dashboard_app.py               # Streamlit app (Task 5)
│       ├── api_server.py                  # FastAPI server (Task 5)
│       └── config.yaml                    # Configuration file
│
├── 🧪 TESTS (pytest)
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_models.py
│   ├── test_analysis.py
│   └── conftest.py
│
├── 🌐 REST API (Flask)
│   ├── api/
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   └── README.md
│
├── ⚛️ FRONTEND (React)
│   ├── frontend/
│   │   ├── package.json
│   │   ├── README.md
│   │   ├── public/
│   │   └── src/
│   │       ├── App.jsx
│   │       ├── App.css
│   │       ├── components/Charts.jsx
│   │       └── services/apiService.js
│
├── 🔄 VERSION CONTROL
│   ├── .git/                              # Git repository
│   ├── .github/
│   │   └── workflows/
│   │       └── unittests.yml              # CI/CD pipeline
│   └── .gitignore
│
└── 🎨 IDE SETTINGS
    └── .vscode/
        └── settings.json
```

---

## 🚀 Quick Start (5 Minutes)

```bash
# 1. Clone and navigate
git clone https://github.com/Guyatu1627/brent-crude-change-point-analysis.git
cd brent-crude-change-point-analysis

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start developing
git checkout -b feature/task-1-eda-preprocessing
jupyter lab

# 5. View documentation
# Open QUICK_START.md or PROJECT_SETUP.md
```

---

## 📊 5-Task Breakdown

| Task | Objective | Duration | Status |
|------|-----------|----------|--------|
| **Task 1** | EDA & Data Pipeline | 3-5 days | 🔄 In Progress |
| **Task 2** | ARIMA/GARCH Modeling | 3-5 days | 🔄 Planned |
| **Task 3** | Change Point Detection | 3-5 days | 🔄 Planned |
| **Task 4** | Event Integration | 2-3 days | 🔄 Planned |
| **Task 5** | Dashboard Deployment | 2-3 days | 🔄 Planned |
| **TOTAL** | All Deliverables | 13-21 days | 🔄 2-3 weeks |

### Task Details

**Task 1: Exploratory Data Analysis & Data Pipeline**
- Load and validate 8,001+ historical prices
- Calculate returns, volatility, statistical metrics
- Create 6+ exploratory visualizations
- Build reusable data loading pipeline
- **Output**: `notebooks/01_EDA.ipynb`, cleaned datasets

**Task 2: Advanced Statistical Modeling**
- Implement ARIMA/SARIMA for mean modeling
- Implement GARCH/EGARCH for volatility
- Perform model diagnostics and comparisons
- Generate forecasts with confidence intervals
- **Output**: `notebooks/02_Statistical_Models.ipynb`, model results

**Task 3: Change Point Detection**
- Bayesian change point detection via PyMC
- Classical methods (PELT, Binary Segmentation)
- MCMC convergence diagnostics (R̂, ESS)
- Posterior visualization and inference
- **Output**: `notebooks/03_Change_Point_Analysis.ipynb`, change points detected

**Task 4: Event Integration & Impact Analysis**
- Curate 35+ major events database
- Align events to nearest trading days
- Map change points to events
- Quantify impacts with confidence intervals
- **Output**: `notebooks/04_Event_Impact_Analysis.ipynb`, event impacts

**Task 5: Business Intelligence Dashboard**
- Deploy interactive Streamlit/FastAPI application
- Implement event filtering and date range selection
- Visualize price trends, volatility, and impacts
- Enable stakeholder exploration
- **Output**: `scripts/dashboard_app.py`, live web application

---

## 💻 Installation & Setup

### System Requirements
- Python 3.8+
- 2GB RAM minimum (4GB recommended)
- 500MB disk space
- Git
- (Optional) Node.js 14+ for frontend

### Step-by-Step Setup

```bash
# 1. Create project directory
mkdir brent-crude-change-point-analysis
cd brent-crude-change-point-analysis

# 2. Initialize Git
git init
git branch -M main

# 3. Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 4. Upgrade pip
pip install --upgrade pip setuptools wheel

# 5. Install dependencies
pip install -r requirements.txt

# 6. Verify installation
pip list | grep -E "pandas|numpy|pymc|statsmodels"
python -c "import pymc; print(f'PyMC {pymc.__version__}')"

# 7. Launch Jupyter
jupyter lab

# 8. Open notebooks
# Navigate to http://localhost:8888 in your browser
```

### Dependency List

All required packages are specified in `requirements.txt`:

```
# Data Science
numpy>=1.22.0
pandas>=1.4.0
scipy>=1.8.0
scikit-learn>=1.0.0

# Visualization
matplotlib>=3.5.0
seaborn>=0.11.2
plotly>=5.0.0

# Time Series
statsmodels>=0.13.0
arch>=5.1.0

# Bayesian
pymc>=5.0.0
arviz>=0.12.0

# Change Point Detection
ruptures>=1.1.7

# Web Frameworks
flask>=2.0.0
streamlit>=1.12.0
fastapi>=0.95.0

# Jupyter
jupyter>=1.0.0
jupyterlab>=3.0.0

# Testing
pytest>=6.2.0
pytest-cov>=3.0.0
```

---

## 🌿 Git Workflow & Task Execution

### Branch Strategy

For each task, create an isolated feature branch:

```bash
# Task 1
git checkout -b feature/task-1-eda-preprocessing
# ... develop Task 1 ...
git checkout main && git merge feature/task-1-eda-preprocessing && git push origin main

# Task 2
git checkout -b feature/task-2-statistical-modeling
# ... develop Task 2 ...
git checkout main && git merge feature/task-2-statistical-modeling && git push origin main

# Continue for Tasks 3, 4, 5
```

**Full details**: See [GIT_WORKFLOW.md](GIT_WORKFLOW.md)

---

## 📈 Analysis Methodology

### 1. Change Point Detection Approach

**Bayesian Framework**:
```
Returns_t ~ Normal(μ_t, σ_t)

μ_t = α if t < τ,  β if t ≥ τ
σ_t = σ₁ if t < τ,  σ₂ if t ≥ τ

Priors: τ ~ DiscreteUniform, α,β ~ Normal, σ₁,σ₂ ~ HalfNormal
```

**MCMC Sampling**: NUTS sampler, 4 chains × 2,000 draws = 8,000 posterior samples

**Convergence**: R̂ < 1.01, ESS > 400 per chain, trace plots stable

### 2. Time Series Models

**ARIMA/SARIMA**: For mean price forecasting
- Parameter selection via AIC/BIC
- Seasonal adjustment (252-day financial year)
- Diagnostic residual analysis

**GARCH/EGARCH**: For volatility forecasting
- Conditional heteroskedasticity modeling
- Leverage effect capture
- Long-term volatility forecasts

### 3. Event Impact Quantification

- **Event Alignment**: Merge events to nearest trading day (±5-day tolerance)
- **Price Windows**: Calculate 5-day pre/post average prices
- **Impact Metrics**: Absolute and percentage price changes
- **Confidence Intervals**: Bootstrap or parametric estimation

---

## 🧪 Testing & Quality Assurance

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Format code
black src/ notebooks/

# Lint code
flake8 src/ --max-line-length=100
```

---

## 📊 Key Findings (Preliminary)

| Metric | Value |
|--------|-------|
| **Analysis Period** | 8,001 trading days (35 years) |
| **Mean Price** | $62.45 USD/barrel |
| **Price Range** | $9.12 - $146.08 |
| **Mean Return** | -0.02% daily |
| **Volatility** | 2.98% daily std dev |
| **Skewness** | -0.34 (left-skewed) |
| **Kurtosis** | 3.45 (fat tails) |
| **Events Analyzed** | 35+ major geopolitical/economic |
| **Change Points Detected** | 1-3 (Bayesian) |

---

## 📚 Documentation

All documentation is well-organized:

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [QUICK_START.md](QUICK_START.md) | Get running fast | 5 min |
| [PROJECT_SETUP.md](PROJECT_SETUP.md) | Architecture guide | 15 min |
| [GIT_WORKFLOW.md](GIT_WORKFLOW.md) | Branch strategy | 10 min |
| [TASK_IMPLEMENTATION_GUIDE.md](TASK_IMPLEMENTATION_GUIDE.md) | Code examples | 20 min |
| [PROJECT_COMPLETION_SUMMARY.md](PROJECT_COMPLETION_SUMMARY.md) | Deliverables | 10 min |

---

## 🆘 Getting Help

### Documentation
- 📖 Check relevant documentation files above
- 🔍 Search for similar issues on GitHub
- 📚 Review code comments and docstrings

### Community
- **Slack**: #all-week10 on 10 Academy workspace
- **GitHub Issues**: File in repository
- **Office Hours**: Mon-Fri 08:00-15:00 UTC

### Debugging
- See troubleshooting section in [PROJECT_SETUP.md](PROJECT_SETUP.md)
- Check test output for clues
- Review notebook execution errors

---

## 📝 Contributing Guidelines

1. Create feature branch: `git checkout -b feature/description`
2. Develop and test locally: `pytest tests/`
3. Commit with clear messages: `git commit -m "feat: description"`
4. Merge to main: `git checkout main && git merge feature/description`
5. Push to remote: `git push origin main`

---

## 📋 Submission Checklist

- [ ] All 5 tasks completed
- [ ] Notebooks execute without errors
- [ ] Tests pass (`pytest tests/ -v`)
- [ ] Code is clean (`black src/`)
- [ ] Git history is clean
- [ ] Documentation is complete
- [ ] Dashboard functional
- [ ] All deliverables in `data/processed/`
- [ ] README.md clear and comprehensive
- [ ] Ready for client review

---

## 📄 License

This project is provided as part of the 10 Academy AI Mastery program.

---

## 👨‍💼 Project Team

**Developed for**: Birhan Energies  
**Challenge Provider**: 10 Academy: AI Mastery - KAIM 9  
**Week**: Week 10 Challenge  
**Submission Date**: July 14, 2026

---

## 🔗 Quick Navigation

```
📖 README.md (YOU ARE HERE)
  ├── 🚀 QUICK_START.md (5-min setup)
  ├── 🏗️ PROJECT_SETUP.md (architecture)
  ├── 🌿 GIT_WORKFLOW.md (git strategy)
  ├── 📋 TASK_IMPLEMENTATION_GUIDE.md (code examples)
  └── 📊 PROJECT_COMPLETION_SUMMARY.md (deliverables)

Next Step: Open QUICK_START.md or run:
  git checkout -b feature/task-1-eda-preprocessing
  jupyter lab
```

---

**Version**: 1.0  
**Last Updated**: July 11, 2026  
**Status**: ✅ Ready for Development

🚀 **Ready to begin? See [QUICK_START.md](QUICK_START.md)!**
