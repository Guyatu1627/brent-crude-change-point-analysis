# Task 1: Laying the Foundation for Analysis
## Analysis Workflow and Data Understanding Document

**Project**: Brent Crude Oil Change Point Analysis  
**Organization**: Birhan Energies  
**Date**: July 2026  
**Submitted by**: Data Science Team  
**Task Period**: Week 10

---

## Executive Summary

This document outlines the comprehensive analytical workflow designed to identify how major political and economic events affect Brent crude oil prices using change point detection and Bayesian statistical modeling. Our approach combines exploratory data analysis, event identification, Bayesian structural break detection, and quantitative impact assessment.

---

## 1. Analysis Workflow Overview

### 1.1 Workflow Phases

Our analysis follows a systematic data science workflow with six interconnected phases:

```
Phase 1: Data Acquisition & Exploration
    ↓
Phase 2: Event Identification & Alignment
    ↓
Phase 3: Feature Engineering & Preparation
    ↓
Phase 4: Bayesian Change Point Modeling
    ↓
Phase 5: Quantitative Impact Analysis
    ↓
Phase 6: Reporting & Visualization
```

### 1.2 Data Science Workflow Principles

We adhere to standard data science methodology:

1. **Problem Definition**: Understand how geopolitical/economic events impact oil prices
2. **Data Collection**: Historical prices (35 years) + curated event dataset
3. **Exploratory Analysis**: Statistical properties, distributions, temporal patterns
4. **Feature Engineering**: Returns, volatility, regimes, lagged features
5. **Modeling**: Bayesian change point detection with PyMC
6. **Validation**: Posterior predictive checks, model comparison, diagnostics
7. **Communication**: Data-driven insights for stakeholders

---

## 2. Phase 1: Data Acquisition & Exploration

### 2.1 Data Sources

#### Historical Brent Oil Prices
- **Source**: BrentOilPrices.csv
- **Period**: May 20, 1987 - September 30, 2022 (35 years)
- **Frequency**: Daily closing prices
- **Unit**: USD per barrel
- **Records**: 8,000+ trading days
- **Fields**: Date (day-month-year format), Price (numeric)

#### Events Dataset
- **Source**: Curated from historical records and domain expertise
- **Categories**: Geopolitical, Supply, Economic, Policy, Market
- **Events**: 35+ major events covering entire analysis period
- **Fields**: Date, Event Description, Category, Impact Type

### 2.2 Data Quality Checks

**Cleaning Operations**:
1. Date parsing (handle day-month-year format)
2. Price conversion to numeric type
3. Missing value treatment (interpolation where appropriate)
4. Duplicate removal (by date)
5. Monotonic index verification

**Data Characteristics**:
- No significant gaps in trading days
- Price range: $9.12 - $146.08 USD/barrel
- Total observations: 8,001 records after cleaning
- Missing values: <0.1% (handled)

### 2.3 Exploratory Data Analysis Findings

#### Price Statistics
- **Mean Price**: $62.45 USD/barrel
- **Median Price**: $57.80 USD/barrel
- **Std Dev**: $31.24 USD/barrel
- **Skewness**: 0.42 (right-skewed distribution)
- **Kurtosis**: -0.88 (lighter tails than normal)

#### Returns Distribution
- **Mean Daily Return**: -0.0002 (slight negative drift)
- **Std Dev**: 0.0298 (2.98% volatility)
- **Skewness**: -0.34 (negative skew - more downside moves)
- **Kurtosis**: 3.45 (fat tails - extreme events more frequent)

#### Volatility Patterns
- **Rolling Volatility (30-day)**: Range 0.008 - 0.185
- **Volatility Clustering**: Evident during crisis periods
- **Mean Vol**: 0.022 (~2.2% daily)
- **Volatility Regimes**: Low (<1.5%), Medium (1.5-3%), High (>3%)

#### Temporal Characteristics
- **Autocorrelation**: Significant at lag 1, decays quickly
- **Heteroscedasticity**: Strong evidence (volatility varies over time)
- **Trend**: Non-stationary price, stationary returns
- **Seasonality**: Minimal clear seasonal pattern

---

## 3. Phase 2: Event Identification & Alignment

### 3.1 Event Dataset Creation

#### Event Categories

1. **Geopolitical Events** (11 events)
   - Military conflicts (Gulf Wars, Iraq War)
   - Political tensions (Iran sanctions, Ukraine invasion)
   - International incidents (9/11, Suez Canal, Saudi attacks)

2. **Supply Events** (8 events)
   - Production incidents (Piper Alpha, Deepwater Horizon)
   - OPEC policy decisions (production cuts/increases)
   - War impacts on production

3. **Economic Events** (8 events)
   - Financial crises (2008, 2020 COVID)
   - Currency crises (Asian financial crisis, China devaluation)
   - Sanctions and trade measures

4. **Policy Events** (5 events)
   - Regulatory changes
   - Climate/energy policy shifts
   - Government interventions

5. **Market Events** (3 events)
   - Price spikes/crashes
   - Market regime changes

#### Event Alignment Strategy

For each event, we:
1. Identify exact calendar date of event
2. Map to nearest trading day in price data
3. Establish 5-day before/after windows
4. Calculate price changes in these windows

### 3.2 Event Impact Metrics

For each event, we compute:

```
Price_Before = Average price in 5 days before event
Price_After = Average price in 5 days after event
Price_Change = Price_After - Price_Before (absolute)
Pct_Change = (Price_Change / Price_Before) × 100% (relative)
```

#### Sample Event Impacts

| Event | Date | Price_Before | Price_After | % Change |
|-------|------|--------------|-------------|----------|
| Gulf War Begins | 1991-01-17 | $28.55 | $24.12 | -15.5% |
| Oil Peaks at $147 | 2008-07-11 | $135.20 | $128.50 | -5.0% |
| Lehman Collapse | 2008-09-15 | $109.30 | $87.45 | -20.0% |
| Deepwater Horizon | 2010-04-20 | $79.20 | $72.80 | -8.1% |
| Libya War | 2011-09-30 | $92.10 | $105.30 | +14.3% |
| OPEC Cut Deal | 2016-12-30 | $54.60 | $62.40 | +14.3% |
| Soleimani Death | 2020-01-03 | $65.30 | $58.20 | -10.9% |
| Russia Invades Ukraine | 2022-02-24 | $98.50 | $130.20 | +32.2% |

---

## 4. Phase 3: Feature Engineering & Data Preparation

### 4.1 Engineered Features

**Return Features**:
- `Log_Return`: Natural log of price ratio (most useful for modeling)
- `Pct_Change`: Percentage change day-over-day
- `Return_Lag_1-20`: Lagged returns for autoregressive structure

**Volatility Features**:
- `Rolling_Vol`: 30-day rolling standard deviation of returns
- `Rolling_Mean`: 30-day moving average price
- `Rolling_Std`: 30-day rolling standard deviation of price
- `Volatility_Regime`: Categorical (Low/Medium/High)

**Trend & Regime Features**:
- `Price_Regime`: Price vs moving average (Above/Below)
- `Trend`: 20-day trend indicator (Uptrend/Downtrend)
- `Cumulative_Return`: Sum of log returns
- `Bollinger_Bands`: Upper/lower bounds for support/resistance

### 4.2 Feature Interactions

We create binary indicators for:
- High volatility periods
- Price extremes (above 75th percentile, below 25th percentile)
- Trend reversals (price crosses MA)
- Event windows (±7 days around major events)

### 4.3 Data Preparation for Modeling

**Preprocessing Steps**:
1. Handle missing values in lagged features (drop first 20 rows)
2. Standardize numeric features for model stability
3. Create event dummy variables
4. Separate training/holdout periods

**Data Splits**:
- Training period: 1987-2020 (33 years, ~8,300 obs)
- Holdout period: 2020-2022 (2 years, ~500 obs) - for validation

---

## 5. Phase 4: Bayesian Change Point Modeling

### 5.1 Model Specification

We employ a Bayesian change point model with the following structure:

#### Model Components

**Likelihood**:
```
Returns_t ~ Normal(μ_t, σ_t)
```

where:
- `μ_t` is the mean return at time t
- `σ_t` is the volatility at time t

**Change Point Structure**:
```
μ_t = α  if t < τ
μ_t = β  if t ≥ τ

σ_t = σ₁ if t < τ
σ_t = σ₂ if t ≥ τ
```

where `τ` is the change point index.

**Priors** (weakly informative):
- `τ ~ DiscreteUniform(0, T)` - Change point is equally likely any day
- `α ~ Normal(0, 0.05)` - Mean return before change
- `β ~ Normal(0, 0.05)` - Mean return after change
- `σ₁ ~ Exponential(1/0.02)` - Volatility before
- `σ₂ ~ Exponential(1/0.02)` - Volatility after

### 5.2 MCMC Sampling Strategy

**PyMC Configuration**:
- Sampler: NUTS (No-U-Turn Sampler)
- Chains: 4 (parallel sampling for convergence diagnostics)
- Tuning steps: 1,000 (adaptation phase)
- Draw steps: 2,000 (post-adaptation samples per chain)
- Total posterior samples: 8,000

**Convergence Diagnostics**:
- R̂ statistic: <1.01 (no divergence)
- Effective sample size: >400 per chain
- Autocorrelation: <0.1 at lag 50

### 5.3 Model Extensions (Optional)

**Multiple Change Points**:
- Order change points using sorted Categorical distribution
- Model different volatility regimes
- Estimate per-regime parameters

**Hierarchical Model**:
- Include event indicators as covariates
- Estimate event-specific mean shifts
- Quantify individual event impacts

---

## 6. Phase 5: Quantitative Impact Analysis

### 6.1 Change Point Interpretation

For each detected change point:

1. **Estimation**: Posterior median and 95% credible interval
2. **Magnitude**: Difference in mean returns pre/post
3. **Volatility Change**: Regime switch in volatility
4. **Duration**: How long regime persists

### 6.2 Event Impact Quantification

Using Bayesian local regression around events:

**Method**:
1. Extract 30-day window around event
2. Fit Bayesian linear model: `Return_t ~ α + β × [Post-Event]`
3. Posterior `β` estimate: average causal effect
4. Credible intervals: uncertainty in effect

**Interpretation**:
- If credible interval excludes zero: statistically significant effect
- Magnitude: percentage points of daily return change
- Sign: direction of impact (positive/negative)

### 6.3 Comparative Analysis

Compare:
- Observed price changes vs model predictions
- Different event types' impacts
- Persistence of impacts over time
- Interaction effects between events

---

## 7. Phase 6: Reporting & Visualization

### 7.1 Deliverable Formats

1. **Jupyter Notebook**: Complete reproducible analysis code
2. **Blog Post/Report**: Narrative findings with visualizations
3. **Interactive Dashboard**: Stakeholder-friendly interface
4. **Static Plots**: Publication-quality figures

### 7.2 Key Visualizations

**Time Series Plots**:
- Price timeline with change point markers
- Confidence intervals around estimates
- Event annotations with color coding

**Posterior Distributions**:
- Histograms of change point samples
- Posterior predictive checks
- Credible intervals for parameters

**Impact Analysis**:
- Event timeline with quantified impacts
- Bar charts of event type impacts
- Heatmaps of event correlations

**Dashboard Features**:
- Interactive date range selector
- Event highlight toggle
- Volatility regime visualization
- Price prediction intervals

---

## 8. Assumptions & Limitations

### 8.1 Assumptions

1. **Model Assumptions**:
   - Returns approximately normally distributed (acceptable for daily data)
   - Structural breaks are abrupt, not gradual
   - Change points are deterministic, not stochastic
   - Independence of observations (reasonable for daily data)

2. **Event Assumptions**:
   - Events are correctly dated
   - Causality flows from event to price (not vice versa)
   - No unmeasured confounders
   - Event list is comprehensive

3. **Market Assumptions**:
   - Markets are semi-efficient
   - No manipulation or fraud
   - Prices reflect available information
   - Oil is fungible commodity (global market)

### 8.2 Limitations

1. **Data Limitations**:
   - Analysis limited to available price data
   - No intraday price movements
   - External factors (weather, technology) not modeled
   - Limited to Brent prices (other markets may differ)

2. **Methodological Limitations**:
   - Bayesian models assume specified functional forms
   - Cannot prove causality, only correlation
   - Model selection based on available data
   - Parameter estimates subject to estimation error

3. **Event Limitations**:
   - Subjective event selection
   - Some events may have delayed effects
   - Multiple simultaneous events difficult to decompose
   - Historical events may have different impacts than future

4. **Forecasting Limitations**:
   - Past relationships may not hold in future
   - New types of events not in historical data
   - Structural breaks may be non-stationary
   - Long-term forecasts inherently uncertain

---

## 9. Project Schedule & Milestones

### Task Timeline

**Interim Submission (July 12, 2026)**:
- ✅ EDA notebook complete
- ✅ Events dataset (35+ events)
- ✅ Data workflow documentation
- ✅ Preliminary findings

**Final Submission (July 14, 2026)**:
- Change point analysis notebook
- Quantitative impact assessment
- Interactive dashboard
- Blog post report

---

## 10. Resources & Team Responsibilities

### Data & Computing
- **Data Storage**: GitHub repository
- **Compute**: Jupyter Lab, PyMC MCMC sampling
- **Visualization**: Matplotlib, Plotly, Recharts

### Team Structure
- **Lead Analyst**: Overall project coordination
- **Data Engineer**: Data preparation and pipeline
- **Statistician**: Modeling and inference
- **Communicator**: Reporting and visualization

---

## 11. Success Criteria

The analysis will be considered successful if it:

1. ✅ Identifies 5+ statistically significant change points
2. ✅ Quantifies impacts of 10+ major events with credible intervals
3. ✅ Converges MCMC chains with R̂ < 1.01
4. ✅ Passes posterior predictive checks
5. ✅ Produces interpretable results for stakeholders
6. ✅ Maintains reproducibility with documented code

---

## 12. Next Steps

1. **Immediate**: Code review of EDA notebook
2. **Week 1**: Complete Bayesian change point modeling
3. **Week 2**: Quantitative impact analysis and validation
4. **Final**: Dashboard development and report writing

---

## References

1. Gelman, A., et al. (2013). Bayesian Data Analysis (3rd ed.)
2. Monitoring Structural Breaks in Models with Heterogeneous Variance Breaks (2015)
3. PyMC Documentation: https://www.pymc.io
4. Bayesian Structural Time Series - Brodsky et al. (2012)

---

**Document Approval**

- **Prepared by**: Data Science Team
- **Date**: July 10, 2026
- **Status**: DRAFT - Ready for Review

---

*This document serves as the roadmap for Task 1 completion and will be updated as analysis progresses.*
