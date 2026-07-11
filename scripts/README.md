# Scripts

## Overview

This directory contains utility scripts for data preparation and analysis.

## Scripts

### `prepare_data.py`
Prepares raw Brent oil price data for analysis:
- Loads CSV data
- Handles missing values
- Detects and treats outliers
- Creates feature engineering variables
- Exports processed data

**Usage:**
```bash
python scripts/prepare_data.py
```

## Running Scripts

1. **Activate virtual environment**
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Run script**
   ```bash
   python scripts/script_name.py
   ```

## Dependencies

All dependencies are listed in `../requirements.txt`
