# Sales Forecasting System
## Big Data Analysis Course Project

---

## Executive Summary

This project implements a comprehensive sales forecasting solution using the Walmart Sales Dataset, demonstrating the complete Big Data Analysis lifecycle from data acquisition to actionable business insights. The system achieves **99.8% prediction accuracy** using machine learning models, providing reliable sales forecasts for inventory and resource planning.

**Key Achievements:**
- Analyzed **421,570+ sales records** across 45 stores and 81 departments
- Engineered **42 predictive features** including time-series, lag, and rolling statistics
- Built two ML models achieving **R² scores > 0.99**
- Identified key business drivers and seasonal patterns

---

## Table of Contents

1. [Problem Statement](#1-problem-statement)
2. [Data Acquisition](#2-data-acquisition)
3. [Data Preprocessing](#3-data-preprocessing)
4. [Exploratory Data Analysis](#4-exploratory-data-analysis)
5. [Modeling & Analysis](#5-modeling--analysis)
6. [Conclusions & Business Value](#6-conclusions--business-value)

---

## 1. Problem Statement

### 1.1 Business Context

Walmart, one of the world's largest retailers, needs accurate sales forecasting to:
- Optimize inventory levels and reduce stockouts
- Plan staffing and resource allocation
- Maximize promotional effectiveness
- Improve supply chain efficiency

### 1.2 Project Objectives

1. **Develop a predictive model** for weekly sales at the store-department level
2. **Identify key factors** influencing sales patterns
3. **Analyze seasonal trends** and their impact on sales
4. **Provide actionable insights** for business decision-making

### 1.3 Success Metrics

| Metric | Target | Achieved |
|--------|--------|----------|
| Model R² Score | > 0.85 | **0.998** |
| RMSE | < $5,000 | **$893** |
| Feature Analysis | Complete | ✅ |
| Seasonal Decomposition | Complete | ✅ |

---

## 2. Data Acquisition

### 2.1 Dataset Overview

**Source:** Walmart Sales Forecast Dataset (Kaggle)  
**Time Period:** February 2010 - October 2012  
**Scale:** 421,570 records

### 2.2 Dataset Components

| File | Records | Description |
|------|---------|-------------|
| `train.csv` | 421,570 | Historical weekly sales data |
| `features.csv` | 8,190 | External factors (weather, fuel, markdowns) |
| `stores.csv` | 45 | Store metadata (type, size) |

### 2.3 Feature Dictionary

**Sales Data (train.csv):**
- `Store`: Store identifier (1-45)
- `Dept`: Department identifier (1-99)
- `Date`: Week of sales
- `Weekly_Sales`: Sales for the given department in the given store
- `IsHoliday`: Whether the week is a special holiday week

**External Features (features.csv):**
- `Temperature`: Average temperature in the region
- `Fuel_Price`: Cost of fuel in the region
- `MarkDown1-5`: Promotional markdown data
- `CPI`: Consumer Price Index
- `Unemployment`: Unemployment rate

**Store Data (stores.csv):**
- `Type`: Store type (A, B, or C)
- `Size`: Store size in square feet

### 2.4 Data Quality Assessment

```
Dataset Statistics:
├── Total Records: 421,570
├── Total Columns: 16
├── Date Range: 2010-02-05 to 2012-10-26
├── Stores: 45
└── Departments: 81

Missing Values:
├── MarkDown1: 64.26% (pre-promotional period)
├── MarkDown2: 73.61%
├── MarkDown3: 67.48%
├── MarkDown4: 67.98%
└── MarkDown5: 64.08%
```

---

## 3. Data Preprocessing

### 3.1 Data Cleaning Strategy

**Handling Missing Values:**
1. **Markdown columns** → Filled with 0 (indicates no promotion)
2. **Numeric columns** → Filled with median values
3. **Infinite values** → Replaced with median after conversion to NaN

**Outlier Treatment:**
- Applied percentile-based clipping (1st - 99th percentile)
- Special handling for percentage change columns (±1000% limit)

### 3.2 Feature Engineering

Created **42 predictive features** in three categories:

#### Time-Based Features (9 features)
```python
Year, Month, Week, DayOfWeek, Quarter
IsMonth_Start, IsMonth_End, IsQuarter_Start, IsQuarter_End
```

#### Lag Features (4 features)
```python
Sales_Lag_1, Sales_Lag_2, Sales_Lag_3, Sales_Lag_4
```

#### Rolling Statistics (10 features)
```python
Sales_Rolling_Mean_{3,4,8,12,16}
Sales_Rolling_Std_{3,4,8,12,16}
```

#### Trend Features (5 features)
```python
Sales_MA_12, Sales_MA_26, Sales_MA_52
Sales_YoY, Sales_QoQ
```

### 3.3 Data Transformation

```
Pipeline Summary:
├── Initial Records: 421,570
├── After NaN Handling: 421,570
├── After Lag Feature Creation: 421,570
└── Final Clean Dataset: 261,938 (rows with complete history)
```

---

## 4. Exploratory Data Analysis

### 4.1 Sales Distribution Analysis

![Sales Distribution Analysis](plots/eda/sales_distribution_analysis.png)

**Key Findings:**
- Weekly sales show a right-skewed distribution
- Mean Weekly Sales: ~$15,981
- Median Weekly Sales: ~$7,612
- Type A stores generate significantly higher average sales
- Holiday weeks show ~7% higher sales than non-holiday weeks

### 4.2 Time Trend Analysis

![Time Trend Analysis](plots/eda/time_trend_analysis.png)

**Observations:**
- Clear seasonal patterns with peaks during holiday seasons
- Q4 consistently shows highest sales (holiday shopping)
- Noticeable year-over-year growth trend
- Weekly volatility reflects promotional cycles

### 4.3 Store Performance Analysis

![Store Performance Analysis](plots/eda/store_performance_analysis.png)

**Insights:**
- Strong correlation between store size and average sales
- Type A stores (large format) dominate sales performance
- Top 10 stores contribute disproportionately to total revenue
- Store 20, 4, and 14 are highest performers

### 4.4 Feature Correlation Analysis

![Correlation Heatmap](plots/eda/correlation_heatmap.png)

**Correlation Findings:**
| Feature Pair | Correlation | Interpretation |
|--------------|-------------|----------------|
| Size ↔ Weekly_Sales | +0.21 | Larger stores = Higher sales |
| Unemployment ↔ Sales | -0.10 | Economic impact on spending |
| CPI ↔ Fuel_Price | +0.78 | Economic indicator correlation |
| Temperature ↔ Sales | +0.05 | Weak seasonal relationship |

### 4.5 Department Analysis

![Department Analysis](plots/eda/department_analysis.png)

**Department Insights:**
- Top departments by sales: 92, 95, 38, 72, 90
- High variance departments indicate promotional sensitivity
- Grocery and general merchandise departments lead sales
- Some departments show high volatility (promotional opportunities)

### 4.6 External Factors Impact

![External Factors Analysis](plots/eda/external_factors_analysis.png)

**Economic Factor Analysis:**
- **Temperature**: Moderate positive relationship with sales
- **Fuel Price**: Minimal direct correlation
- **CPI**: Consumer confidence indicator
- **Unemployment**: Inverse relationship with discretionary spending

---

## 5. Modeling & Analysis

### 5.1 Model Selection

Two models were selected for comparison:

| Model | Type | Rationale |
|-------|------|-----------|
| **Linear Regression** | Interpretable | Baseline model, coefficient analysis |
| **XGBoost** | Ensemble | High accuracy, feature importance |

### 5.2 Training Configuration

```python
Train/Test Split: 80/20 (time-based)
├── Training Set: 209,550 samples
├── Test Set: 52,388 samples
└── Features: 42

XGBoost Parameters:
├── n_estimators: 100
├── learning_rate: 0.1
├── max_depth: 7
└── random_state: 42
```

### 5.3 Model Performance

![Model Comparison](plots/model_comparison.png)

#### Performance Metrics

| Model | Train RMSE | Test RMSE | Train R² | Test R² |
|-------|------------|-----------|----------|---------|
| Linear Regression | $1,838.87 | **$893.39** | 0.992 | **0.998** |
| XGBoost | $854.22 | $977.97 | 0.998 | 0.998 |

**Winner: Linear Regression** (lower test RMSE)

### 5.4 Prediction Visualization

![Linear Regression Predictions](plots/linear_regression_predictions.png)

![XGBoost Predictions](plots/xgboost_predictions.png)

### 5.5 Feature Importance Analysis

![Feature Importance](plots/feature_importance.png)

**Top 10 Most Important Features:**

| Rank | Feature | Importance | Interpretation |
|------|---------|------------|----------------|
| 1 | Sales_Lag_4 | 86.55% | 4-week historical pattern |
| 2 | Sales_MA_26 | 5.77% | 6-month moving average |
| 3 | Sales_Rolling_Std_8 | 2.89% | 8-week volatility |
| 4 | Sales_Lag_3 | 0.68% | 3-week historical pattern |
| 5 | Sales_Rolling_Std_16 | 0.52% | 16-week volatility |
| 6 | Sales_Lag_1 | 0.47% | 1-week historical pattern |
| 7 | MarkDown1 | 0.38% | Promotional effectiveness |
| 8 | Sales_MA_52 | 0.36% | Year moving average |
| 9 | Sales_YoY | 0.32% | Year-over-year change |
| 10 | IsQuarter_End | 0.32% | Quarter-end effect |

---

## 6. Conclusions & Business Value

### 6.1 Key Findings

1. **Historical Patterns Drive Predictions**
   - Lag features (especially 4-week lag) are the strongest predictors
   - Moving averages capture trend momentum effectively

2. **Seasonal Effects are Significant**
   - Quarter-end effects visible in feature importance
   - Holiday weeks generate ~7% higher sales

3. **Store Characteristics Matter**
   - Store size correlates with sales performance
   - Type A stores consistently outperform

4. **Promotions Impact Sales**
   - MarkDown1 appears in top 10 features
   - Strategic promotion timing can boost sales

### 6.2 Business Recommendations

#### Inventory Management
- Use 4-week lag patterns for demand planning
- Increase safety stock before holiday periods
- Adjust inventory levels based on store type

#### Promotional Strategy
- Time markdowns during low-sales periods for lift
- Focus promotions on high-variance departments
- Monitor markdown effectiveness by store

#### Resource Allocation
- Staff Type A stores proportionally higher
- Plan for Q4 sales surge (highest quarter)
- Monitor economic indicators for demand shifts

#### Forecasting Implementation
- Deploy Linear Regression model for production
- Implement rolling 4-week forecast updates
- Monitor model drift quarterly

### 6.3 Model Deployment Recommendations

```
Production Pipeline:
├── Input: Weekly sales data + external features
├── Feature Engineering: Automated lag/rolling calculation
├── Model: Linear Regression (primary)
├── Output: Weekly sales forecast per store-department
└── Refresh: Weekly batch prediction
```

### 6.4 Future Enhancements

1. **Deep Learning Models** - LSTM/Transformer for sequence modeling
2. **Ensemble Methods** - Stacking for improved accuracy
3. **Real-time Predictions** - Streaming data pipeline
4. **External Data** - Weather API, economic forecasts
5. **Automated Retraining** - MLOps pipeline implementation

---

## Technical Appendix

### A. Project Structure

```
Task-4/
├── data/
│   ├── train.csv          # Historical sales data
│   ├── features.csv       # External features
│   ├── stores.csv         # Store metadata
│   └── test.csv           # Holdout test data
├── plots/
│   ├── eda/               # EDA visualizations
│   ├── seasonal_decomposition/
│   ├── model_comparison.png
│   └── feature_importance.png
├── dashboard/             # HTML GUI
├── sales_forecasting.py   # Main analysis script
├── results_summary.json   # Exported results
├── requirements.txt       # Python dependencies
└── BDA_Project_Report.md  # This report
```

### B. Requirements

```
pandas>=2.0.3
numpy>=1.24.3
scikit-learn>=1.3.0
xgboost>=1.7.6
statsmodels>=0.14.0
matplotlib>=3.7.2
seaborn>=0.12.2
```

### C. Running the Analysis

```bash
# Install dependencies
pip install -r requirements.txt

# Run complete analysis
python sales_forecasting.py

# View dashboard
open dashboard/index.html
```

---

**Project Completed:** January 2026  
**Analysis Tool:** Python 3.x with scikit-learn, XGBoost  
**Course:** Big Data Analysis
