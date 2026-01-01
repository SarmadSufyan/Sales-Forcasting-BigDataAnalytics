# Sales Forecasting System 📈

A comprehensive sales forecasting solution using the Walmart Sales Dataset, implementing advanced time series analysis, machine learning models, and robust data processing techniques.

## 🎯 Overview

This project delivers an end-to-end sales forecasting pipeline that combines traditional time series analysis with modern machine learning approaches. The system is designed to handle real-world data challenges including missing values, infinite values, mixed data types, and seasonal patterns.

### Key Capabilities
- **Advanced Feature Engineering**: Time-based, lag, and rolling window features
- **Multiple ML Models**: Linear Regression and XGBoost with hyperparameter optimization
- **Robust Data Processing**: Handles missing values, outliers, and data type inconsistencies
- **Seasonal Analysis**: Comprehensive seasonal decomposition with visualization
- **Performance Evaluation**: Multiple metrics with time-aware validation
- **Professional Visualizations**: Publication-ready charts and analysis plots

## ✨ Features

### 🕒 Time-Based Feature Engineering
- **Temporal Features**: Year, Month, Week, Day of Week, Quarter
- **Seasonal Indicators**: Month/Quarter start/end flags
- **Holiday Detection**: Automatic holiday flag processing
- **Cyclical Encoding**: Proper handling of cyclical time features

### 📊 Advanced Statistical Features
- **Lag Features**: Multiple lag periods (1, 2, 3, 4 weeks)
- **Rolling Statistics**: 
  - Moving averages (3, 4, 8, 12, 16 weeks)
  - Rolling standard deviations
  - Year-over-year and quarter-over-quarter changes
- **Seasonal Decomposition**: Trend, seasonal, and residual components

### 🤖 Machine Learning Models
- **Linear Regression**: Baseline model with regularization
- **XGBoost**: Gradient boosting with optimized hyperparameters
- **Feature Scaling**: Robust StandardScaler with mixed data type support
- **Cross-Validation**: Time-aware train-test splits

### 📈 Comprehensive Analysis
- **Feature Importance**: Automated analysis of key predictive features
- **Model Comparison**: Side-by-side performance evaluation
- **Seasonal Patterns**: Visual decomposition of sales trends
- **Prediction Quality**: Actual vs predicted visualizations

## 🛠️ Requirements

### System Requirements
- **Python**: 3.7+ (recommended: 3.8+)
- **Memory**: Minimum 4GB RAM (8GB+ recommended for large datasets)
- **Storage**: ~500MB for datasets and generated visualizations

### Python Dependencies
```
pandas>=1.3.0          # Data manipulation and analysis
numpy>=1.21.0           # Numerical computing
scikit-learn>=1.0.0     # Machine learning algorithms
xgboost>=1.5.0          # Gradient boosting framework
statsmodels>=0.13.0     # Statistical modeling
matplotlib>=3.4.0       # Plotting and visualization
seaborn>=0.11.0         # Statistical data visualization
```

## 📦 Installation

### Option 1: Using pip
```bash
pip install pandas numpy scikit-learn xgboost statsmodels matplotlib seaborn
```

### Option 2: Using requirements.txt
```bash
pip install -r requirements.txt
```

### Option 3: Using conda
```bash
conda install pandas numpy scikit-learn matplotlib seaborn
conda install -c conda-forge xgboost statsmodels
```

## 📁 Dataset Structure

The Walmart Sales Forecast Dataset consists of multiple interconnected CSV files:

### Core Files
- **`train.csv`**: Historical weekly sales data
  - Store, Dept, Date, Weekly_Sales, IsHoliday
  - 421,570 records spanning 2010-2012
- **`features.csv`**: External factors affecting sales
  - Temperature, Fuel_Price, MarkDown1-5, CPI, Unemployment
  - Store-level and date-specific features
- **`stores.csv`**: Store metadata
  - Store type and size information
  - 45 unique stores across different formats

### Data Characteristics
- **Time Range**: February 2010 - October 2012
- **Frequency**: Weekly observations
- **Stores**: 45 unique locations
- **Departments**: 81 different departments
- **Missing Data**: Handled automatically by the system

## 🚀 Usage

### Quick Start
```bash
# Navigate to the Task-4 directory
cd Task-4

# Run the forecasting system
python sales_forecasting.py
```

### Expected Output
The system will execute the following pipeline:
1. **Data Loading**: Merge train.csv, features.csv, and stores.csv
2. **Feature Engineering**: Create 44+ features including time-based and statistical features
3. **Data Cleaning**: Handle missing values, infinite values, and outliers
4. **Seasonal Analysis**: Decompose sales patterns and generate visualizations
5. **Model Training**: Train Linear Regression and XGBoost models
6. **Evaluation**: Generate performance metrics and comparison charts
7. **Visualization**: Create publication-ready plots and analysis

### Sample Console Output
```
Starting Sales Forecasting Analysis...
Loading datasets...
Data loaded: 421570 rows and 16 columns
Creating time-based features...
Creating lag features and rolling averages...
Handling missing values and infinite values...
Performing seasonal decomposition...
Data size after cleaning: 261938 rows
Training models...
Linear Regression - Train RMSE: 12543.21, Test RMSE: 13102.45
XGBoost - Train RMSE: 8932.67, Test RMSE: 9876.54
Sales Forecasting Analysis Completed!
```

## 🏗️ Technical Implementation

### Data Processing Pipeline
```
Raw Data → Data Cleaning → Feature Engineering → Model Training → Evaluation
    ↓           ↓              ↓                  ↓             ↓
421K rows   Handle NaN    44 Features        2 Models      Visualizations
```

### Feature Engineering Details
- **Time Features**: 9 temporal indicators
- **Lag Features**: 4 historical sales lags
- **Rolling Statistics**: 10 moving averages and standard deviations
- **Seasonal Features**: 5 decomposition-based features
- **External Features**: Temperature, fuel price, markdowns, economic indicators

### Model Architecture
- **Preprocessing**: StandardScaler for numeric features, dummy encoding for categoricals
- **Validation**: Time-aware 80/20 train-test split
- **Hyperparameters**: Optimized XGBoost parameters (n_estimators=100, max_depth=7)
- **Evaluation Metrics**: RMSE, MAE, R², Feature Importance

## 📊 Output Files

The system generates comprehensive outputs in the `plots/` directory:

### Visualizations
- **`linear_regression_predictions.png`**: Linear model performance
- **`xgboost_predictions.png`**: XGBoost model performance  
- **`model_comparison.png`**: Side-by-side model comparison
- **`feature_importance.png`**: Top 20 most important features
- **`seasonal_decomposition/`**: Individual store-department seasonal analysis

### Analysis Results
- **Model Performance**: RMSE, MAE, and R² scores
- **Feature Rankings**: Importance scores for all 44 features
- **Seasonal Patterns**: Trend, seasonal, and residual components
- **Prediction Quality**: Visual comparison of actual vs predicted values

## 🔧 Troubleshooting

### Common Issues
1. **Memory Error**: Reduce dataset size or increase system RAM
2. **Missing Dependencies**: Install all required packages using pip/conda
3. **File Not Found**: Ensure CSV files are in the Task-4 directory
4. **Infinite Values**: Handled automatically by the robust data cleaning pipeline

### Performance Tips
- **Large Datasets**: The system handles 400K+ records efficiently
- **Memory Usage**: ~2-4GB RAM typical usage
- **Runtime**: 2-5 minutes on modern hardware
- **Disk Space**: ~50MB for all generated visualizations

## 🔮 Advanced Features

### Robust Data Handling
- **Missing Value Imputation**: Median-based filling with domain knowledge
- **Outlier Detection**: Percentile-based clipping (1st-99th percentile)
- **Infinite Value Handling**: Automatic detection and replacement
- **Mixed Data Types**: Safe handling of numeric and categorical features

### Statistical Rigor
- **Time Series Validation**: Prevents data leakage with temporal splits
- **Seasonal Decomposition**: STL decomposition with 52-week periodicity
- **Feature Selection**: Automatic filtering of non-predictive features
- **Cross-Validation**: Time-aware validation for reliable performance estimates

## 🚀 Future Enhancements

### Short-term Improvements
- [ ] **LightGBM Integration**: Additional gradient boosting model
- [ ] **Prophet Model**: Facebook's time series forecasting
- [ ] **Hyperparameter Tuning**: Grid search optimization
- [ ] **Ensemble Methods**: Model stacking and blending

### Long-term Roadmap
- [ ] **Real-time Predictions**: Streaming data pipeline
- [ ] **Interactive Dashboard**: Web-based visualization interface
- [ ] **A/B Testing Framework**: Model comparison infrastructure
- [ ] **AutoML Integration**: Automated model selection and tuning
- [ ] **Cloud Deployment**: Scalable production deployment

---

<<<<<<< HEAD
## 📄 License
This project is open source and available under the MIT License.

## 👥 Contributing
Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📞 Support
For questions or support, please create an issue in the repository or contact the development team.
=======
## 👥 Contributing
Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.


>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
