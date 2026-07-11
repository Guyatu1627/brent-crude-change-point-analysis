# Week 10 Challenge: Project Architecture & Setup Guide

## 📐 Professional Project Structure

This guide documents the recommended folder organization for the Brent Oil Analysis project, aligned with data science best practices and production-grade deployments.

### Directory Tree

```
brent-crude-change-point-analysis/
│
├── .git/                              # Git repository (initialized)
├── .github/
│   └── workflows/
│       └── unittests.yml              # CI/CD pipeline (GitHub Actions)
│
├── .gitignore                         # Prevent binary uploads
├── requirements.txt                   # Python dependencies
├── setup.py                           # Package setup (optional)
│
├── README.md                          # Project overview & documentation
├── GIT_WORKFLOW.md                    # Branch strategy & task execution
├── PROJECT_SETUP.md                   # This file
│
│
├── 📂 data/                           # Data directory (gitignored for raw)
│   ├── raw/                           # ← Place BrentOilPrices.csv HERE
│   │   └── BrentOilPrices.csv        # Original, unmodified source data
│   │
│   └── processed/                     # Generated outputs (gitignored)
│       ├── prices_cleaned.csv         # Cleaned prices with features
│       ├── events_aligned.csv         # Events mapped to prices
│       ├── summary_statistics.csv     # Statistical summaries
│       ├── model_results.csv          # Model outputs
│       ├── changepoint_results.csv    # Change point detections
│       └── event_impacts.csv          # Quantified event impacts
│
│
├── 📂 src/                            # Python source modules
│   ├── __init__.py
│   │
│   ├── data_loader.py                 # Load & validate raw data
│   ├── utils.py                       # Utility functions (alignment, features)
│   ├── analysis.py                    # Analysis workflows & pipelines
│   │
│   ├── preprocessing/                 # Data preprocessing modules
│   │   ├── __init__.py
│   │   └── event_alignment.py         # Task 4: Event mapping logic
│   │
│   ├── models/                        # Statistical & ML models
│   │   ├── __init__.py
│   │   ├── bayesian_changepoint.py    # Task 3: Bayesian change point (PyMC)
│   │   ├── classical_changepoint.py   # Task 3: PELT, Binary Segmentation
│   │   ├── arima_model.py             # Task 2: ARIMA/SARIMA
│   │   └── garch_model.py             # Task 2: GARCH/EGARCH
│   │
│   └── analysis/                      # Analysis functions
│       ├── __init__.py
│       ├── diagnostics.py             # Model diagnostics & validation
│       └── impact_quantification.py   # Task 4: Quantify event impacts
│
│
├── 📂 notebooks/                      # Jupyter notebooks (documentation)
│   ├── __init__.py
│   ├── README.md                      # Notebook guide
│   │
│   ├── 01_EDA.ipynb                   # Task 1: Exploratory data analysis
│   ├── 02_Statistical_Models.ipynb    # Task 2: ARIMA/GARCH models
│   ├── 03_Change_Point_Analysis.ipynb # Task 3: Change point detection
│   ├── 04_Event_Impact_Analysis.ipynb # Task 4: Event integration
│   └── 05_Dashboard_Exploration.ipynb # Task 5: Dashboard preview
│
│
├── 📂 tests/                          # Unit tests (pytest)
│   ├── __init__.py
│   ├── test_data_loader.py            # Test data loading logic
│   ├── test_models.py                 # Test model implementations
│   ├── test_analysis.py               # Test analysis functions
│   └── conftest.py                    # pytest configuration
│
│
├── 📂 scripts/                        # Standalone scripts & CLI tools
│   ├── __init__.py
│   ├── README.md                      # Scripts documentation
│   │
│   ├── prepare_data.py                # Data preparation script
│   ├── train_models.py                # Model training script
│   ├── dashboard_app.py               # Task 5: Streamlit dashboard
│   ├── api_server.py                  # Task 5: FastAPI server
│   │
│   └── config.yaml                    # Configuration file (paths, parameters)
│
│
└── 📂 api/                            # REST API (optional, if using Flask)
    ├── app.py                         # Flask application
    ├── requirements.txt               # API-specific dependencies
    └── README.md                      # API documentation
```

---

## 🔧 Setup Instructions

### 1. Install Python & Virtual Environment

```bash
# Check Python version (3.8+)
python --version

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install from requirements.txt
pip install -r requirements.txt

# Verify installation
pip list | grep -E "numpy|pandas|pymc|statsmodels|arch|ruptures"
```

### 3. Initialize Git Repository (Already Done)

```bash
# Verify remote is set
git remote -v

# Verify main branch
git branch -a

# View commit history
git log --oneline | head -5
```

### 4. Organize Data Files

```bash
# Move BrentOilPrices.csv to data/raw/ if not already there
# The file should be at: data/raw/BrentOilPrices.csv

# Verify file exists
ls -la data/raw/BrentOilPrices.csv
```

---

## 📋 Task-by-Task Folder Organization

### Task 1: EDA & Data Pipeline

**Primary Files**:
```
notebooks/01_EDA.ipynb           # Main notebook
src/data_loader.py               # Data loading utilities
src/utils.py                     # Preprocessing functions
data/raw/BrentOilPrices.csv      # Source data
data/processed/prices_cleaned.csv # Output
```

**Expected Outputs**:
- Cleaned dataset with no missing values
- Log-returns and volatility calculations
- 6+ exploratory visualizations
- Statistical summaries (mean, std, skewness, kurtosis)

---

### Task 2: ARIMA/GARCH Models

**Primary Files**:
```
notebooks/02_Statistical_Models.ipynb   # Main notebook
src/models/arima_model.py               # ARIMA/SARIMA classes
src/models/garch_model.py               # GARCH/EGARCH classes
src/analysis/diagnostics.py             # Model validation
data/processed/model_results.csv         # Output
```

**Expected Outputs**:
- Fitted ARIMA/SARIMA models with parameters
- Fitted GARCH/EGARCH models with forecasts
- Diagnostic plots (ACF, PACF, residuals)
- Performance metrics (MAE, RMSE, AIC, BIC)

---

### Task 3: Change Point Detection

**Primary Files**:
```
notebooks/03_Change_Point_Analysis.ipynb      # Main notebook
src/models/bayesian_changepoint.py            # Bayesian method
src/models/classical_changepoint.py           # Classical methods
data/processed/changepoint_results.csv        # Output
```

**Expected Outputs**:
- Multiple change point detections (Bayesian + Classical)
- Posterior distributions and credible intervals
- Convergence diagnostics (R̂, ESS)
- Visualization of detected breaks

---

### Task 4: Event Integration & Impact Analysis

**Primary Files**:
```
notebooks/04_Event_Impact_Analysis.ipynb   # Main notebook
src/preprocessing/event_alignment.py       # Event mapping logic
src/analysis/impact_quantification.py      # Impact calculation
data/events.csv                            # Events database
data/processed/event_impacts.csv           # Output
```

**Expected Outputs**:
- Curated events database (35+ events)
- Event-change point alignment
- Correlation matrices
- Impact quantification with confidence intervals

---

### Task 5: Dashboard Deployment

**Primary Files**:
```
scripts/dashboard_app.py         # Streamlit interface
scripts/api_server.py            # FastAPI backend (optional)
scripts/config.yaml              # Configuration
api/app.py                       # Flask API (optional)
notebooks/05_Dashboard_Exploration.ipynb
```

**Expected Outputs**:
- Interactive dashboard (accessible via browser)
- Real-time filters and controls
- Event impact visualizations
- Deployment documentation

---

## 🧪 Testing & Quality Assurance

### Run Unit Tests

```bash
# Install pytest if needed
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage report
pytest tests/ --cov=src --cov-report=html

# Run specific test file
pytest tests/test_data_loader.py -v
```

### Code Quality Checks

```bash
# Install linting tools
pip install black flake8 pylint

# Format code with Black
black src/ notebooks/

# Check style with flake8
flake8 src/ --max-line-length=100

# Run pylint
pylint src/
```

---

## 🚀 Development Workflow

### During Development

```bash
# 1. Create feature branch
git checkout -b feature/task-X-description

# 2. Make changes to files
# Edit notebooks, Python modules, etc.

# 3. Test locally
pytest tests/
python -m jupyter lab  # Run notebooks interactively

# 4. Stage changes
git add .

# 5. Commit with descriptive message
git commit -m "feat(task-X): description of changes"

# 6. Repeat steps 2-5 as needed
```

### When Task Complete

```bash
# 1. Run final tests
pytest tests/

# 2. Merge to main
git checkout main
git merge feature/task-X-description

# 3. Push to remote
git push origin main

# 4. Delete feature branch
git branch -d feature/task-X-description
```

---

## 📊 Configuration & Parameters

Create `scripts/config.yaml` for centralized configuration:

```yaml
# Data paths
data:
  raw_path: "data/raw/BrentOilPrices.csv"
  processed_path: "data/processed/"
  events_path: "data/events.csv"

# Analysis parameters
analysis:
  returns_type: "log"  # or "simple"
  rolling_window: 30
  outlier_threshold: 3.0

# Modeling parameters
models:
  arima:
    p: 1
    d: 1
    q: 1
    seasonal_order: [1, 1, 1, 252]
  
  garch:
    p: 1
    q: 1
    
  changepoint:
    method: "bayesian"  # or "pelt", "binseg"
    alpha: 0.5

# Dashboard parameters
dashboard:
  host: "0.0.0.0"
  port: 8501
  debug: true

# Random seed (reproducibility)
random_seed: 42
```

---

## 📚 Example: Loading and Using Modules

### In Python/Jupyter

```python
# Import from src modules
from src.data_loader import DataLoader
from src.models.arima_model import ARIMAModel
from src.preprocessing.event_alignment import align_events_to_prices
import yaml

# Load configuration
with open('scripts/config.yaml') as f:
    config = yaml.safe_load(f)

# Load data
loader = DataLoader(config['data']['raw_path'])
prices_df = loader.load_and_clean()

# Prepare data
prices_df = loader.calculate_returns(prices_df)
prices_df = loader.add_rolling_statistics(prices_df, window=30)

# Fit model
arima = ARIMAModel(config['models']['arima'])
arima.fit(prices_df['Log_Return'])
forecast = arima.forecast(steps=10)

# Align events
events_df = pd.read_csv(config['data']['events_path'])
aligned = align_events_to_prices(prices_df, events_df)
```

---

## 🔍 Debugging & Troubleshooting

### Common Issues

**Issue: ImportError when importing src modules**
```python
# Solution: Add project root to path
import sys
sys.path.insert(0, '/path/to/brent-crude-change-point-analysis')
```

**Issue: Data file not found**
```bash
# Check path
ls -la data/raw/BrentOilPrices.csv

# Verify in Python
import os
print(os.path.exists('data/raw/BrentOilPrices.csv'))
```

**Issue: Dependencies installation fails**
```bash
# Update pip, setuptools, wheel
pip install --upgrade pip setuptools wheel

# Install with verbose output
pip install -r requirements.txt -v
```

---

## 📝 Documentation Standards

### Docstring Format (Google Style)

```python
def align_events_to_prices(prices_df, events_df, tolerance_days=5):
    """Map events to nearest trading day in price series.
    
    Args:
        prices_df (pd.DataFrame): DataFrame with Date and Price columns.
        events_df (pd.DataFrame): DataFrame with event dates.
        tolerance_days (int): Maximum days to search for nearest trading day.
    
    Returns:
        pd.DataFrame: Merged DataFrame with event information aligned to prices.
    
    Raises:
        ValueError: If prices_df or events_df missing required columns.
    
    Example:
        >>> prices = pd.read_csv('data/prices.csv')
        >>> events = pd.read_csv('data/events.csv')
        >>> aligned = align_events_to_prices(prices, events)
    """
```

### Notebook Markdown Structure

```markdown
# Notebook Title

## Section 1: Introduction
Brief overview of what this section does.

### Subsection 1.1: Data Loading
- Bullet point 1
- Bullet point 2

## Section 2: Analysis
...
```

---

## ✅ Pre-Submission Checklist

- [ ] All notebooks execute without errors
- [ ] Unit tests pass (`pytest tests/ -v`)
- [ ] Code formatted (`black src/`)
- [ ] No linting errors (`flake8 src/`)
- [ ] Git commits are clean and descriptive
- [ ] README.md is comprehensive and up-to-date
- [ ] All tasks completed and merged to main
- [ ] Documentation is complete
- [ ] Reproducibility verified (random seeds set)

---

## 📞 Support & Resources

- **10 Academy Slack**: #all-week10
- **GitHub Issues**: File issues in your repository
- **Office Hours**: Mon-Fri 08:00-15:00 UTC
- **Documentation**: See README.md, GIT_WORKFLOW.md

---

**Version**: 1.0  
**Last Updated**: July 11, 2026  
**Status**: Ready for Implementation
