# Week 10 Challenge - Quick Start Guide

## 🚀 Quick Start (5 Minutes)

### 1. Clone/Navigate to Repository
```bash
cd brent-crude-change-point-analysis
git status  # Verify you're in the right directory
```

### 2. Set Up Environment
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Verify Data
```bash
# Check if BrentOilPrices.csv is in data/raw/
ls data/raw/BrentOilPrices.csv
```

### 4. Start First Task
```bash
# Create feature branch
git checkout -b feature/task-1-eda-preprocessing

# Launch Jupyter
jupyter lab

# Open notebooks/01_EDA.ipynb and start developing
```

---

## 📚 Complete Documentation Structure

All project documentation is organized as follows:

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **README.md** | Project overview & quick links | 5 min |
| **QUICK_START.md** | This file - get running fast | 5 min |
| **PROJECT_SETUP.md** | Professional architecture & setup | 15 min |
| **GIT_WORKFLOW.md** | Branch strategy & merge process | 10 min |
| **TASK_IMPLEMENTATION_GUIDE.md** | Task-by-task code examples | 20 min |

---

## 🎯 Task Execution Order

Execute tasks in this sequence:

1. **Task 1: EDA** (3-5 days)
   - File branch: `feature/task-1-eda-preprocessing`
   - Command: `git checkout -b feature/task-1-eda-preprocessing`
   - Main notebook: `notebooks/01_EDA.ipynb`

2. **Task 2: ARIMA/GARCH** (3-5 days)
   - File branch: `feature/task-2-statistical-modeling`
   - Main notebook: `notebooks/02_Statistical_Models.ipynb`

3. **Task 3: Change Point Detection** (3-5 days)
   - File branch: `feature/task-3-change-point-analysis`
   - Main notebook: `notebooks/03_Change_Point_Analysis.ipynb`

4. **Task 4: Event Integration** (2-3 days)
   - File branch: `feature/task-4-alternative-data-context`
   - Main notebook: `notebooks/04_Event_Impact_Analysis.ipynb`

5. **Task 5: Dashboard** (2-3 days)
   - File branch: `feature/task-5-dashboard-deployment`
   - Main file: `scripts/dashboard_app.py`

**Total Duration**: 13-21 days (approximately 2-3 weeks)

---

## 🔄 Git Workflow Template

For each task, use this workflow:

```bash
# Step 1: Create feature branch
git checkout -b feature/task-X-description

# Step 2: Develop (write code, create notebooks)
# Edit files in your branch

# Step 3: Test locally
pytest tests/
jupyter lab

# Step 4: Commit changes
git add .
git commit -m "feat(task-X): description of changes"

# Step 5: Merge to main
git checkout main
git merge feature/task-X-description

# Step 6: Push to remote
git push origin main

# Step 7: Clean up feature branch
git branch -d feature/task-X-description
```

Replace `X` with task number (1, 2, 3, 4, or 5).

---

## 💻 Common Commands Reference

### Git Commands
```bash
# View current branch
git branch

# List all branches (local + remote)
git branch -a

# See commit history
git log --oneline | head -10

# Check what changed
git diff main

# Stash work temporarily
git stash

# Apply stashed work
git stash pop
```

### Jupyter Commands
```bash
# Start Jupyter Lab
jupyter lab

# Start Jupyter Notebook
jupyter notebook

# List running instances
jupyter notebook list

# Stop server
# Press Ctrl+C in terminal
```

### Python Commands
```bash
# List installed packages
pip list

# Install single package
pip install package-name

# Run tests
pytest tests/

# Format code
black src/

# Check code style
flake8 src/
```

---

## 📊 Data Flow Overview

```
BrentOilPrices.csv (raw data)
    ↓
[Task 1: EDA & Preprocessing]
    ↓
prices_cleaned.csv, summary_statistics.csv
    ↓
[Task 2: ARIMA/GARCH Models]
    ↓
model_results.csv
    ↓
[Task 3: Change Point Detection]
    ↓
changepoint_results.csv
    ↓
[Task 4: Event Integration + events.csv]
    ↓
event_impacts.csv
    ↓
[Task 5: Dashboard]
    ↓
Interactive web application
```

---

## 🧪 Testing Your Work

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test File
```bash
pytest tests/test_data_loader.py -v
```

### Run with Coverage Report
```bash
pytest tests/ --cov=src --cov-report=html
```

### Test a Notebook
```bash
# Install nbval
pip install nbval

# Test notebook execution
pytest notebooks/01_EDA.ipynb --nbval
```

---

## 🐛 Debugging Tips

### Issue: Import Error
```python
# Add to top of notebook/script
import sys
sys.path.insert(0, '/path/to/brent-crude-change-point-analysis')
```

### Issue: Data Not Found
```bash
# Check file exists
ls -la data/raw/BrentOilPrices.csv

# Check working directory
pwd
```

### Issue: Package Not Found
```bash
# Reinstall requirements
pip install --upgrade -r requirements.txt

# Check specific package
pip show pandas
```

### Issue: Git Merge Conflict
```bash
# View conflicts
git status

# Edit files to resolve conflicts, then:
git add .
git commit -m "fix: resolve merge conflicts"
```

---

## 📋 Deliverables Checklist

### By Task 1 Complete
- [ ] `notebooks/01_EDA.ipynb` with 6+ visualizations
- [ ] `data/processed/prices_cleaned.csv` exported
- [ ] `data/processed/summary_statistics.csv` exported
- [ ] Changes merged to main branch

### By Task 2 Complete
- [ ] `notebooks/02_Statistical_Models.ipynb` created
- [ ] ARIMA and GARCH models implemented
- [ ] Model diagnostics and comparisons completed
- [ ] `data/processed/model_results.csv` exported

### By Task 3 Complete
- [ ] `notebooks/03_Change_Point_Analysis.ipynb` created
- [ ] Bayesian and classical change point detection implemented
- [ ] MCMC convergence validated
- [ ] `data/processed/changepoint_results.csv` exported

### By Task 4 Complete
- [ ] `notebooks/04_Event_Impact_Analysis.ipynb` created
- [ ] `data/events.csv` with 35+ events curated
- [ ] Event-price alignment completed
- [ ] `data/processed/event_impacts.csv` exported

### By Task 5 Complete
- [ ] `scripts/dashboard_app.py` (Streamlit) or `scripts/api_server.py` (FastAPI) created
- [ ] Dashboard runs without errors
- [ ] All visualizations functional
- [ ] README.md includes deployment instructions

---

## 🎓 Learning Resources

### Time Series Analysis
- [Statsmodels Documentation](https://www.statsmodels.org/)
- [ARIMA/GARCH Guide](https://otexts.com/fpp2/)
- [Change Point Detection](https://ruptures.readthedocs.io/)

### Bayesian Methods
- [PyMC Documentation](https://www.pymc.io/)
- [ArviZ Guide](https://arviz-devs.github.io/)
- [Bayesian Change Point Tutorial](https://github.com/pymc-devs/pymc-examples)

### Dashboards
- [Streamlit Docs](https://docs.streamlit.io/)
- [Plotly Charts](https://plotly.com/python/)
- [FastAPI Guide](https://fastapi.tiangolo.com/)

### Git & Version Control
- [Git Basics](https://git-scm.com/book/en/v2)
- [GitHub Flow](https://guides.github.com/introduction/flow/)
- [Conventional Commits](https://www.conventionalcommits.org/)

---

## 🆘 Getting Help

### Inside the Project
- Check `PROJECT_SETUP.md` for architecture questions
- Check `TASK_IMPLEMENTATION_GUIDE.md` for code examples
- Check `GIT_WORKFLOW.md` for Git questions

### External Resources
- **10 Academy Slack**: #all-week10
- **GitHub Issues**: Create issue in your repo
- **Documentation**: See links above
- **Office Hours**: Mon-Fri 08:00-15:00 UTC

---

## 📝 Important Notes

1. **Always commit to feature branches first**, never directly to main
2. **Test locally before merging** to main
3. **Keep commits atomic** (one logical change per commit)
4. **Write clear commit messages** following conventional commits
5. **Update documentation** as you progress
6. **Push frequently** to back up your work to GitHub

---

## 🎯 Success Criteria

Your project is successful when:

✅ All 5 tasks completed  
✅ All notebooks execute without errors  
✅ Code is clean and well-documented  
✅ Git history is clean with descriptive commits  
✅ Dashboard is interactive and functional  
✅ All deliverables are in data/processed/  
✅ README.md explains the project clearly  

---

**Version**: 1.0  
**Created**: July 11, 2026  
**Status**: Ready for Implementation

---

## 🔗 Quick Links

- [📖 Main README](README.md)
- [🏗️ Project Setup](PROJECT_SETUP.md)
- [🌿 Git Workflow](GIT_WORKFLOW.md)
- [📋 Task Guide](TASK_IMPLEMENTATION_GUIDE.md)
- [📊 Project Completion Summary](PROJECT_COMPLETION_SUMMARY.md)

**Next Step**: Open your terminal and run:
```bash
git checkout -b feature/task-1-eda-preprocessing
jupyter lab
```

Happy coding! 🚀
