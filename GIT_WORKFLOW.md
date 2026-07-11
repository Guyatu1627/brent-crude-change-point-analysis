# Git Workflow: Branch & Merge Strategy

## Overview

This document outlines the systematic **branch-and-merge** Git workflow for completing all tasks in the Week 10 Challenge. Each task is developed in an isolated feature branch, then merged into `main` when complete.

---

## Initial Setup (Already Completed ✓)

```bash
# Repository initialized with professional structure
git init brent-crude-change-point-analysis
cd brent-crude-change-point-analysis

# Created production directories
mkdir -p data/raw data/processed notebooks src/preprocessing src/analysis src/models tests scripts

# Moved raw data
mv /path/to/BrentOilPrices.csv data/raw/

# Created environment files
touch requirements.txt README.md .gitignore

# Initial commit on main
git add .
git commit -m "chore: initialize project layout for Birhan Energies oil analysis"
git branch -M main

# Link remote repository
git remote add origin https://github.com/Guyatu1627/brent-crude-change-point-analysis.git
git push -u origin main
```

---

## 🔍 Task 1: Exploratory Data Analysis & Data Pipeline Setup

**Objective**: Clean `BrentOilPrices.csv`, visualize historic price volatility, analyze log-returns distributions, build initial baseline workflow.

**Deliverables**:
- Cleaned dataset with no missing values
- Log-returns and volatility calculations
- Distribution analysis and visualizations
- Data pipeline utilities (data_loader.py)

### Git Workflow

```bash
# 1. Create feature branch for Task 1
git checkout -b feature/task-1-eda-preprocessing

# 2. Develop EDA notebook and data loading logic
# - notebooks/01_EDA.ipynb
# - src/data_loader.py
# - src/utils.py for preprocessing utilities
# Create exploratory plots, statistical summaries

# 3. Commit changes with descriptive message
git add .
git commit -m "feat: complete brent oil price cleaning, historical EDA, and volatility profiling"

# 4. Merge into main locally
git checkout main
git merge feature/task-1-eda-preprocessing

# 5. Push to remote origin
git push origin main

# 6. Clean up feature branch
git branch -d feature/task-1-eda-preprocessing
```

**Key Files Created**:
```
notebooks/01_EDA.ipynb
src/data_loader.py
data/processed/prices_cleaned.csv
data/processed/summary_statistics.csv
```

---

## 📈 Task 2: Advanced Statistical & Time Series Modeling (ARIMA/GARCH)

**Objective**: Implement econometric time-series models to understand market shocks, volatility clustering, and mean reversion patterns.

**Deliverables**:
- ARIMA/SARIMA models for price forecasting
- GARCH/EGARCH models for volatility clustering
- Model diagnostics and performance metrics (MAE, RMSE)
- Comparative analysis across model variants

### Git Workflow

```bash
# 1. Create feature branch for Task 2
git checkout -b feature/task-2-statistical-modeling

# 2. Develop statistical models
# - notebooks/02_Statistical_Models.ipynb (NEW)
# - src/models.py (extend with ARIMA/GARCH classes)
# - src/analysis.py (for model diagnostics)
# Train models, generate forecasts, compute metrics

# 3. Commit changes
git add .
git commit -m "feat: implement baseline ARIMA and GARCH architectures to model volatility clustering"

# 4. Merge into main
git checkout main
git merge feature/task-2-statistical-modeling

# 5. Push to remote
git push origin main

# 6. Clean up feature branch
git branch -d feature/task-2-statistical-modeling
```

**Key Files Created**:
```
notebooks/02_Statistical_Models.ipynb
src/models/arima_model.py
src/models/garch_model.py
data/processed/model_results.csv
```

---

## 🧠 Task 3: Change Point Detection & Statistical Frameworks

**Objective**: Detect structural breaks using Bayesian Change Point Detection (PyMC) or classical methods (PELT, Binary Segmentation).

**Deliverables**:
- Multiple change point detection algorithms
- Posterior distributions and credible intervals
- Convergence diagnostics (R̂, ESS)
- Visualization of detected change points

### Git Workflow

```bash
# 1. Create feature branch for Task 3
git checkout -b feature/task-3-change-point-analysis

# 2. Develop change point detection models
# - notebooks/03_Change_Point_Analysis.ipynb (NEW)
# - src/models/bayesian_changepoint.py (Bayesian via PyMC)
# - src/models/classical_changepoint.py (PELT, Binary Segmentation)
# Implement algorithms, compute posteriors, create visualizations

# 3. Commit changes
git add .
git commit -m "feat: implement change point analysis and detect major structural market breaks"

# 4. Merge into main
git checkout main
git merge feature/task-3-change-point-analysis

# 5. Push to remote
git push origin main

# 6. Clean up feature branch
git branch -d feature/task-3-change-point-analysis
```

**Key Files Created**:
```
notebooks/03_Change_Point_Analysis.ipynb
src/models/bayesian_changepoint.py
src/models/classical_changepoint.py
data/processed/changepoint_results.csv
```

---

## 📰 Task 4: Alternative Data Ingestion & External Variable Context

**Objective**: Map detected change points to political events, sanctions, conflicts, and economic indicators. Quantify macroeconomic impact.

**Deliverables**:
- Event database (geopolitical, OPEC, economic)
- Event-change point alignment analysis
- Multivariate correlation tests
- Impact quantification with confidence intervals

### Git Workflow

```bash
# 1. Create feature branch for Task 4
git checkout -b feature/task-4-alternative-data-context

# 2. Develop event data integration
# - data/events.csv (curated events database)
# - notebooks/04_Event_Impact_Analysis.ipynb (NEW)
# - src/preprocessing/event_alignment.py
# Create event timeline, merge with change points, run correlation tests

# 3. Commit changes
git add .
git commit -m "feat: integrate structural timelines aligning change points with macro/political events"

# 4. Merge into main
git checkout main
git merge feature/task-4-alternative-data-context

# 5. Push to remote
git push origin main

# 6. Clean up feature branch
git branch -d feature/task-4-alternative-data-context
```

**Key Files Created**:
```
data/events.csv
notebooks/04_Event_Impact_Analysis.ipynb
src/preprocessing/event_alignment.py
data/processed/event_impacts.csv
```

---

## 📊 Task 5: Business Intelligence Dashboard

**Objective**: Deploy interactive analytics dashboard for stakeholders to explore detected shifts, view price risks, and select event windows.

**Deliverables**:
- Interactive Streamlit or FastAPI application
- Dashboard filters and event selection interface
- Real-time visualizations and risk metrics
- Deployment-ready application

### Git Workflow

```bash
# 1. Create feature branch for Task 5
git checkout -b feature/task-5-dashboard-deployment

# 2. Develop dashboard application
# - scripts/dashboard_app.py (Streamlit application)
# OR
# - scripts/api_server.py (FastAPI application)
# Create interactive interface, connect to analysis results, add filters

# 3. Commit changes
git add .
git commit -m "feat: construct interactive streamlit dashboard for stakeholder analysis"

# 4. Merge into main
git checkout main
git merge feature/task-5-dashboard-deployment

# 5. Push to remote
git push origin main

# 6. Clean up feature branch
git branch -d feature/task-5-dashboard-deployment
```

**Key Files Created**:
```
scripts/dashboard_app.py
scripts/api_server.py
scripts/config.yaml
requirements.txt (updated with dashboard dependencies)
```

---

## 📋 Recommended Commit Message Format

Follow conventional commits for clear history:

```
type(scope): subject

body (optional)
footer (optional)
```

### Types:
- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation only
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples:
```bash
git commit -m "feat(eda): implement price volatility analysis"
git commit -m "fix(models): correct GARCH likelihood estimation"
git commit -m "docs(api): add endpoint documentation"
git commit -m "refactor(utils): optimize data alignment function"
```

---

## 🔄 Pull Request & Code Review (Production Setup)

When deployed to a team environment:

```bash
# After merging to main locally, create PR on GitHub
git push origin feature/task-X-branch-name

# On GitHub:
# 1. Go to Pull Requests
# 2. Click "New Pull Request"
# 3. Set base: main, compare: feature/task-X-branch-name
# 4. Add detailed description
# 5. Request reviewers
# 6. Wait for approval
# 7. Merge via GitHub UI
# 8. Delete branch

# Back locally:
git checkout main
git pull origin main
```

---

## 📊 Project Status Tracking

Keep this updated as you progress:

- [ ] Task 1: EDA & Data Pipeline
  - [ ] Data cleaning and loading
  - [ ] Statistical analysis (returns, volatility)
  - [ ] Visualization (6+ plots)
  - [ ] Feature engineering

- [ ] Task 2: ARIMA/GARCH Models
  - [ ] ARIMA/SARIMA implementation
  - [ ] GARCH/EGARCH implementation
  - [ ] Model diagnostics
  - [ ] Comparative analysis

- [ ] Task 3: Change Point Detection
  - [ ] Bayesian change point detection (PyMC)
  - [ ] Classical methods (PELT, Binary Segmentation)
  - [ ] Convergence diagnostics
  - [ ] Visualization

- [ ] Task 4: Event Integration
  - [ ] Event database creation
  - [ ] Event-change point alignment
  - [ ] Correlation analysis
  - [ ] Impact quantification

- [ ] Task 5: Dashboard Deployment
  - [ ] Streamlit/FastAPI application
  - [ ] Interactive visualizations
  - [ ] Filters and controls
  - [ ] Deployment and documentation

---

## 🛠️ Useful Git Commands Reference

```bash
# Check status
git status

# View branch list
git branch -a

# View commit history
git log --oneline

# View changes in current branch
git diff main

# Stash changes temporarily
git stash

# Apply stashed changes
git stash pop

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Squash multiple commits
git rebase -i HEAD~3

# View remote branches
git branch -r

# Update main from remote
git checkout main
git pull origin main
```

---

## 📝 Additional Resources

- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow Guide](https://guides.github.com/introduction/flow/)
- [Git Documentation](https://git-scm.com/doc)
- [10 Academy Guidelines](https://academy.10xers.africa/)

---

**Last Updated**: July 11, 2026  
**Status**: Ready for Task Execution
