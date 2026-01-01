<<<<<<< HEAD
"""
================================================================================
SALES FORECASTING SYSTEM - BIG DATA ANALYSIS PROJECT
================================================================================
A comprehensive sales forecasting solution using the Walmart Sales Dataset,
implementing advanced time series analysis, machine learning models, and
robust data processing techniques.

Project Lifecycle:
    1. Data Acquisition: Walmart Sales Forecast Dataset from Kaggle
    2. Preprocessing: Data cleaning, missing value handling, feature engineering
    3. Exploratory Data Analysis (EDA): Visualizing trends, correlations, patterns
    4. Analysis/Modeling: Regression and XGBoost for sales prediction
    5. Conclusion: Performance evaluation and business insights

Author: Big Data Analysis Course Project
Dataset: Walmart Sales Forecast Dataset (421,570+ records)
================================================================================
"""

=======
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import TimeSeriesSplit
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.linear_model import LinearRegression
from xgboost import XGBRegressor
from statsmodels.tsa.seasonal import seasonal_decompose
import warnings
import os
<<<<<<< HEAD
import json
from datetime import datetime

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# Set plot style for professional visualizations
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# Create directories for output
os.makedirs('plots', exist_ok=True)
os.makedirs('plots/eda', exist_ok=True)
os.makedirs('plots/seasonal_decomposition', exist_ok=True)

# ================================================================================
# PHASE 1: DATA ACQUISITION
# ================================================================================

def load_data():
    """
    Load and merge all dataset files from the Walmart Sales Forecast Dataset.
    
    This function implements the Data Acquisition phase of the BDA project:
    - train.csv: Historical weekly sales data (421,570 records)
    - features.csv: External factors affecting sales
    - stores.csv: Store metadata (type and size)
    
    Returns:
        pd.DataFrame: Merged dataset with all features
    """
    print("=" * 70)
    print("PHASE 1: DATA ACQUISITION")
    print("=" * 70)
=======

# Suppress warnings
warnings.filterwarnings('ignore')

# Create directories for output
os.makedirs('plots', exist_ok=True)

def load_data():
    """Load and merge all dataset files"""
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    print("Loading datasets...")
    
    # Load all datasets
    train_df = pd.read_csv('data/train.csv')
    features_df = pd.read_csv('data/features.csv')
    stores_df = pd.read_csv('data/stores.csv')
    
    # Convert Date columns to datetime
    train_df['Date'] = pd.to_datetime(train_df['Date'])
    features_df['Date'] = pd.to_datetime(features_df['Date'])
    
    # Merge datasets
    df = pd.merge(train_df, features_df, on=['Store', 'Date', 'IsHoliday'], how='left')
    df = pd.merge(df, stores_df, on=['Store'], how='left')
    
<<<<<<< HEAD
    print(f"✓ Train data: {len(train_df):,} rows")
    print(f"✓ Features data: {len(features_df):,} rows")
    print(f"✓ Stores data: {len(stores_df):,} rows")
    print(f"✓ Merged dataset: {len(df):,} rows and {df.columns.size} columns")
    
    return df

# ================================================================================
# DATA QUALITY ANALYSIS
# ================================================================================

def analyze_data_quality(df):
    """
    Perform comprehensive data quality analysis.
    
    Returns:
        dict: Data quality metrics for reporting
    """
    print("\n" + "=" * 70)
    print("DATA QUALITY ANALYSIS")
    print("=" * 70)
    
    quality_report = {
        'total_records': len(df),
        'total_columns': len(df.columns),
        'date_range': {
            'start': str(df['Date'].min().date()),
            'end': str(df['Date'].max().date())
        },
        'stores': df['Store'].nunique(),
        'departments': df['Dept'].nunique(),
        'missing_values': {},
        'data_types': {}
    }
    
    print(f"\n📊 Dataset Overview:")
    print(f"   • Total Records: {len(df):,}")
    print(f"   • Total Columns: {len(df.columns)}")
    print(f"   • Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"   • Number of Stores: {df['Store'].nunique()}")
    print(f"   • Number of Departments: {df['Dept'].nunique()}")
    
    # Missing values analysis
    print(f"\n📋 Missing Values Analysis:")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    
    for col in df.columns:
        if missing[col] > 0:
            print(f"   • {col}: {missing[col]:,} ({missing_pct[col]:.2f}%)")
            quality_report['missing_values'][col] = {
                'count': int(missing[col]),
                'percentage': float(missing_pct[col])
            }
    
    if sum(missing) == 0:
        print("   • No missing values found in non-markdown columns!")
    
    # Data types
    print(f"\n📝 Data Types:")
    for col in df.columns:
        dtype = str(df[col].dtype)
        quality_report['data_types'][col] = dtype
        print(f"   • {col}: {dtype}")
    
    return quality_report

# ================================================================================
# PHASE 2: DATA PREPROCESSING
# ================================================================================

def create_time_features(df):
    """
    Create time-based features for the analysis.
    
    Time features are essential for capturing seasonal patterns and trends
    in retail sales data.
    """
    print("\n" + "=" * 70)
    print("PHASE 2: DATA PREPROCESSING")
    print("=" * 70)
=======
    print(f"Data loaded: {len(df)} rows and {df.columns.size} columns")
    return df

def create_time_features(df):
    """Create time-based features"""
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    print("Creating time-based features...")
    
    # Extract basic time features
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Week'] = df['Date'].dt.isocalendar().week
    df['DayOfWeek'] = df['Date'].dt.dayofweek
    df['Quarter'] = df['Date'].dt.quarter
    
    # Create seasonal flags
    df['IsMonth_Start'] = df['Date'].dt.is_month_start.astype(int)
    df['IsMonth_End'] = df['Date'].dt.is_month_end.astype(int)
    df['IsQuarter_Start'] = df['Date'].dt.is_quarter_start.astype(int)
    df['IsQuarter_End'] = df['Date'].dt.is_quarter_end.astype(int)
    
<<<<<<< HEAD
    print("✓ Created 9 time-based features")
    return df

def create_lag_features(df, group_cols=['Store', 'Dept'], target='Weekly_Sales', lags=[1, 2, 3, 4]):
    """
    Create lag features and rolling averages for time series modeling.
    
    Lag features capture historical patterns and are crucial for
    accurate sales forecasting.
    """
=======
    return df

def create_lag_features(df, group_cols=['Store', 'Dept'], target='Weekly_Sales', lags=[1, 2, 3, 4]):
    """Create lag features and rolling averages"""
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    print("Creating lag features and rolling averages...")
    
    # Sort by date within each group
    df = df.sort_values(['Store', 'Dept', 'Date'])
    
    # Create lag features
    for lag in lags:
        df[f'Sales_Lag_{lag}'] = df.groupby(group_cols)[target].shift(lag)
    
    # Create rolling mean features
    windows = [3, 4, 8, 12, 16]
    for window in windows:
        df[f'Sales_Rolling_Mean_{window}'] = df.groupby(group_cols)[target].transform(
            lambda x: x.rolling(window=window, min_periods=1).mean()
        )
        df[f'Sales_Rolling_Std_{window}'] = df.groupby(group_cols)[target].transform(
            lambda x: x.rolling(window=window, min_periods=1).std()
        )
    
<<<<<<< HEAD
    print(f"✓ Created {len(lags)} lag features")
    print(f"✓ Created {len(windows) * 2} rolling statistics features")
    return df

def handle_missing_values(df):
    """
    Handle missing values and infinite values in the dataset.
    
    This function implements robust data cleaning strategies:
    - Fill markdown columns with 0 (no promotion)
    - Replace infinite values with NaN
    - Fill NaN with median values
    - Clip extreme outliers
    """
    print("Handling missing values and infinite values...")
    
    initial_missing = df.isnull().sum().sum()
    
=======
    return df

def handle_missing_values(df):
    """Handle missing values and infinite values in the dataset"""
    print("Handling missing values and infinite values...")
    
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    # Fill missing values in markdown columns with 0
    markdown_cols = [col for col in df.columns if 'MarkDown' in col]
    df[markdown_cols] = df[markdown_cols].fillna(0)
    
    # Handle infinite values and missing values in numeric columns
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    
    for col in numeric_cols:
        # Replace infinite values with NaN
        df[col] = df[col].replace([np.inf, -np.inf], np.nan)
        
        # Fill missing values with median
        if df[col].isnull().any():
            median_val = df[col].median()
<<<<<<< HEAD
            if pd.isna(median_val):
=======
            if pd.isna(median_val):  # If median is also NaN, use 0
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
                median_val = 0
            df[col] = df[col].fillna(median_val)
        
        # Clip extreme values to prevent overflow
<<<<<<< HEAD
        if col in ['Sales_YoY', 'Sales_QoQ']:
            df[col] = df[col].clip(-10, 10)
        else:
=======
        if col in ['Sales_YoY', 'Sales_QoQ']:  # Percentage change columns
            # Clip percentage changes to reasonable bounds
            df[col] = df[col].clip(-10, 10)  # -1000% to +1000%
        else:
            # For other columns, clip to 99th percentile
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
            upper_bound = df[col].quantile(0.99)
            lower_bound = df[col].quantile(0.01)
            df[col] = df[col].clip(lower_bound, upper_bound)
    
<<<<<<< HEAD
    final_missing = df.isnull().sum().sum()
    print(f"✓ Handled {initial_missing - final_missing:,} missing/infinite values")
    
    return df

# ================================================================================
# PHASE 3: EXPLORATORY DATA ANALYSIS (EDA)
# ================================================================================

def perform_eda(df):
    """
    Perform comprehensive Exploratory Data Analysis.
    
    This function creates various visualizations to understand:
    - Sales distribution
    - Time trends
    - Store performance
    - Seasonal patterns
    - Correlations between features
    
    Returns:
        dict: EDA summary statistics
    """
    print("\n" + "=" * 70)
    print("PHASE 3: EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)
    
    eda_stats = {}
    
    # 1. Sales Distribution Analysis
    print("\n📊 Analyzing Sales Distribution...")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Histogram of Weekly Sales
    axes[0, 0].hist(df['Weekly_Sales'], bins=50, color='#3498db', edgecolor='white', alpha=0.7)
    axes[0, 0].set_title('Distribution of Weekly Sales', fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel('Weekly Sales ($)')
    axes[0, 0].set_ylabel('Frequency')
    axes[0, 0].axvline(df['Weekly_Sales'].mean(), color='red', linestyle='--', label=f'Mean: ${df["Weekly_Sales"].mean():,.0f}')
    axes[0, 0].axvline(df['Weekly_Sales'].median(), color='green', linestyle='--', label=f'Median: ${df["Weekly_Sales"].median():,.0f}')
    axes[0, 0].legend()
    
    # Box plot by Store Type
    store_type_data = df.groupby('Type')['Weekly_Sales'].mean().reset_index()
    colors = ['#e74c3c', '#2ecc71', '#9b59b6']
    axes[0, 1].bar(store_type_data['Type'], store_type_data['Weekly_Sales'], color=colors)
    axes[0, 1].set_title('Average Sales by Store Type', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('Store Type')
    axes[0, 1].set_ylabel('Average Weekly Sales ($)')
    
    # Monthly Sales Trend
    monthly_sales = df.groupby('Month')['Weekly_Sales'].mean()
    axes[1, 0].plot(monthly_sales.index, monthly_sales.values, marker='o', linewidth=2, color='#e74c3c')
    axes[1, 0].fill_between(monthly_sales.index, monthly_sales.values, alpha=0.3, color='#e74c3c')
    axes[1, 0].set_title('Average Sales by Month', fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel('Month')
    axes[1, 0].set_ylabel('Average Weekly Sales ($)')
    axes[1, 0].set_xticks(range(1, 13))
    
    # Holiday Impact
    holiday_sales = df.groupby('IsHoliday')['Weekly_Sales'].mean()
    colors_holiday = ['#3498db', '#e74c3c']
    bars = axes[1, 1].bar(['Non-Holiday', 'Holiday'], holiday_sales.values, color=colors_holiday)
    axes[1, 1].set_title('Holiday vs Non-Holiday Sales', fontsize=12, fontweight='bold')
    axes[1, 1].set_ylabel('Average Weekly Sales ($)')
    # Add value labels on bars
    for bar, val in zip(bars, holiday_sales.values):
        axes[1, 1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500, 
                       f'${val:,.0f}', ha='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('plots/eda/sales_distribution_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: plots/eda/sales_distribution_analysis.png")
    
    eda_stats['mean_sales'] = float(df['Weekly_Sales'].mean())
    eda_stats['median_sales'] = float(df['Weekly_Sales'].median())
    eda_stats['std_sales'] = float(df['Weekly_Sales'].std())
    
    # 2. Time Series Trend Analysis
    print("📈 Analyzing Time Trends...")
    fig, axes = plt.subplots(2, 1, figsize=(14, 8))
    
    # Overall weekly trend
    weekly_trend = df.groupby('Date')['Weekly_Sales'].sum().reset_index()
    axes[0].plot(weekly_trend['Date'], weekly_trend['Weekly_Sales'], linewidth=1.5, color='#2980b9')
    axes[0].set_title('Total Weekly Sales Over Time', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Date')
    axes[0].set_ylabel('Total Weekly Sales ($)')
    axes[0].tick_params(axis='x', rotation=45)
    
    # Quarterly trend
    quarterly_sales = df.groupby(['Year', 'Quarter'])['Weekly_Sales'].mean().reset_index()
    quarterly_sales['Period'] = quarterly_sales['Year'].astype(str) + '-Q' + quarterly_sales['Quarter'].astype(str)
    axes[1].bar(quarterly_sales['Period'], quarterly_sales['Weekly_Sales'], color='#27ae60', alpha=0.8)
    axes[1].set_title('Average Sales by Quarter', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Quarter')
    axes[1].set_ylabel('Average Weekly Sales ($)')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('plots/eda/time_trend_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: plots/eda/time_trend_analysis.png")
    
    # 3. Store Performance Analysis
    print("🏪 Analyzing Store Performance...")
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Top 10 stores by sales
    store_sales = df.groupby('Store')['Weekly_Sales'].mean().sort_values(ascending=False).head(10)
    axes[0].barh(store_sales.index.astype(str), store_sales.values, color='#9b59b6')
    axes[0].set_title('Top 10 Stores by Average Sales', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Average Weekly Sales ($)')
    axes[0].set_ylabel('Store ID')
    axes[0].invert_yaxis()
    
    # Store Size vs Sales
    store_data = df.groupby('Store').agg({
        'Weekly_Sales': 'mean',
        'Size': 'first',
        'Type': 'first'
    }).reset_index()
    
    colors_type = {'A': '#e74c3c', 'B': '#2ecc71', 'C': '#3498db'}
    for store_type in store_data['Type'].unique():
        mask = store_data['Type'] == store_type
        axes[1].scatter(store_data[mask]['Size'], store_data[mask]['Weekly_Sales'], 
                       label=f'Type {store_type}', alpha=0.7, s=80, c=colors_type.get(store_type, '#333'))
    
    axes[1].set_title('Store Size vs Average Sales', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Store Size (sq ft)')
    axes[1].set_ylabel('Average Weekly Sales ($)')
    axes[1].legend()
    
    plt.tight_layout()
    plt.savefig('plots/eda/store_performance_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: plots/eda/store_performance_analysis.png")
    
    # 4. Correlation Heatmap
    print("🔗 Analyzing Feature Correlations...")
    
    # Select numeric columns for correlation
    numeric_cols = ['Weekly_Sales', 'Temperature', 'Fuel_Price', 'CPI', 'Unemployment', 'Size']
    numeric_cols = [col for col in numeric_cols if col in df.columns]
    
    corr_matrix = df[numeric_cols].corr()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    sns.heatmap(corr_matrix, mask=mask, annot=True, cmap='RdYlBu_r', center=0,
                square=True, linewidths=1, fmt='.2f', ax=ax,
                cbar_kws={'shrink': 0.8})
    ax.set_title('Feature Correlation Heatmap', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('plots/eda/correlation_heatmap.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: plots/eda/correlation_heatmap.png")
    
    eda_stats['correlations'] = corr_matrix.to_dict()
    
    # 5. Department Analysis
    print("🏷️ Analyzing Department Performance...")
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Top departments
    dept_sales = df.groupby('Dept')['Weekly_Sales'].mean().sort_values(ascending=False).head(15)
    axes[0].barh(dept_sales.index.astype(str), dept_sales.values, color='#1abc9c')
    axes[0].set_title('Top 15 Departments by Average Sales', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Average Weekly Sales ($)')
    axes[0].set_ylabel('Department ID')
    axes[0].invert_yaxis()
    
    # Department sales variance
    dept_variance = df.groupby('Dept')['Weekly_Sales'].std().sort_values(ascending=False).head(15)
    axes[1].barh(dept_variance.index.astype(str), dept_variance.values, color='#e67e22')
    axes[1].set_title('Top 15 Departments by Sales Variance', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Sales Standard Deviation ($)')
    axes[1].set_ylabel('Department ID')
    axes[1].invert_yaxis()
    
    plt.tight_layout()
    plt.savefig('plots/eda/department_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: plots/eda/department_analysis.png")
    
    # 6. External Factors Analysis
    print("🌡️ Analyzing External Factors...")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Temperature vs Sales
    temp_bins = pd.cut(df['Temperature'], bins=10)
    temp_sales = df.groupby(temp_bins, observed=True)['Weekly_Sales'].mean()
    axes[0, 0].bar(range(len(temp_sales)), temp_sales.values, color='#e74c3c', alpha=0.8)
    axes[0, 0].set_title('Sales by Temperature Range', fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel('Temperature Range')
    axes[0, 0].set_ylabel('Average Weekly Sales ($)')
    
    # Fuel Price vs Sales
    fuel_bins = pd.cut(df['Fuel_Price'], bins=8)
    fuel_sales = df.groupby(fuel_bins, observed=True)['Weekly_Sales'].mean()
    axes[0, 1].bar(range(len(fuel_sales)), fuel_sales.values, color='#3498db', alpha=0.8)
    axes[0, 1].set_title('Sales by Fuel Price Range', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('Fuel Price Range')
    axes[0, 1].set_ylabel('Average Weekly Sales ($)')
    
    # CPI vs Sales
    cpi_bins = pd.cut(df['CPI'], bins=8)
    cpi_sales = df.groupby(cpi_bins, observed=True)['Weekly_Sales'].mean()
    axes[1, 0].bar(range(len(cpi_sales)), cpi_sales.values, color='#27ae60', alpha=0.8)
    axes[1, 0].set_title('Sales by CPI Range', fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel('CPI Range')
    axes[1, 0].set_ylabel('Average Weekly Sales ($)')
    
    # Unemployment vs Sales
    unemp_bins = pd.cut(df['Unemployment'], bins=8)
    unemp_sales = df.groupby(unemp_bins, observed=True)['Weekly_Sales'].mean()
    axes[1, 1].bar(range(len(unemp_sales)), unemp_sales.values, color='#9b59b6', alpha=0.8)
    axes[1, 1].set_title('Sales by Unemployment Rate', fontsize=12, fontweight='bold')
    axes[1, 1].set_xlabel('Unemployment Rate Range')
    axes[1, 1].set_ylabel('Average Weekly Sales ($)')
    
    plt.tight_layout()
    plt.savefig('plots/eda/external_factors_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✓ Saved: plots/eda/external_factors_analysis.png")
    
    return eda_stats

def perform_seasonal_decomposition(df, group_cols=['Store', 'Dept']):
    """
    Perform seasonal decomposition on sales data.
    
    This analysis helps identify:
    - Long-term trends
    - Seasonal patterns (weekly, monthly, yearly)
    - Residual variations
    """
    print("\n📅 Performing Seasonal Decomposition...")
    
    # Add basic trend features
=======
    return df

def perform_seasonal_decomposition(df, group_cols=['Store', 'Dept']):
    """Perform seasonal decomposition on sales data"""
    print("Performing seasonal decomposition...")
    
    # Create a directory for decomposition plots
    os.makedirs('plots/seasonal_decomposition', exist_ok=True)
    
    # Add basic trend features without decomposition
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    df['Sales_MA_52'] = df.groupby(group_cols)['Weekly_Sales'].transform(
        lambda x: x.rolling(window=52, min_periods=1).mean()
    )
    df['Sales_MA_26'] = df.groupby(group_cols)['Weekly_Sales'].transform(
        lambda x: x.rolling(window=26, min_periods=1).mean()
    )
    df['Sales_MA_12'] = df.groupby(group_cols)['Weekly_Sales'].transform(
        lambda x: x.rolling(window=12, min_periods=1).mean()
    )
    
    # Calculate year-over-year percentage changes
    df['Sales_YoY'] = df.groupby(group_cols)['Weekly_Sales'].transform(
        lambda x: x.pct_change(periods=52)
    )
    
    # Calculate quarter-over-quarter percentage changes
    df['Sales_QoQ'] = df.groupby(group_cols)['Weekly_Sales'].transform(
        lambda x: x.pct_change(periods=13)
    )
    
    # Find groups with enough data for seasonal decomposition
    valid_groups = df.groupby(group_cols).size()
<<<<<<< HEAD
    valid_groups = valid_groups[valid_groups >= 104].reset_index()
=======
    valid_groups = valid_groups[valid_groups >= 104].reset_index()  # At least 2 years of data
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    
    if len(valid_groups) > 0:
        # Sample a few store-department combinations
        sample_groups = valid_groups.sample(min(3, len(valid_groups)), random_state=42)
        
        for _, row in sample_groups.iterrows():
<<<<<<< HEAD
=======
            # Filter data for this group
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
            mask = True
            for col in group_cols:
                mask &= (df[col] == row[col])
            group_data = df[mask].sort_values('Date')
            
            try:
<<<<<<< HEAD
                sales_ts = group_data.set_index('Date')['Weekly_Sales'].resample('W').mean().interpolate()
                decomposition = seasonal_decompose(sales_ts, period=52)
                
                fig, axes = plt.subplots(4, 1, figsize=(14, 10))
                
                axes[0].plot(sales_ts, color='#2980b9', linewidth=1.5)
                axes[0].set_title(f'Seasonal Decomposition - Store {row["Store"]}, Dept {row["Dept"]}', 
                                 fontsize=14, fontweight='bold')
                axes[0].set_ylabel('Observed', fontsize=10)
                
                axes[1].plot(decomposition.trend, color='#e74c3c', linewidth=1.5)
                axes[1].set_ylabel('Trend', fontsize=10)
                
                axes[2].plot(decomposition.seasonal, color='#27ae60', linewidth=1.5)
                axes[2].set_ylabel('Seasonal', fontsize=10)
                
                axes[3].plot(decomposition.resid, color='#9b59b6', linewidth=1.5)
                axes[3].set_ylabel('Residual', fontsize=10)
                axes[3].set_xlabel('Date', fontsize=10)
                
                plt.tight_layout()
                plt.savefig(f'plots/seasonal_decomposition/store_{row["Store"]}_dept_{row["Dept"]}.png', 
                           dpi=150, bbox_inches='tight')
                plt.close()
                
            except Exception as e:
                print(f"   Could not decompose Store {row['Store']}, Dept {row['Dept']}: {str(e)}")
    
    print("✓ Created seasonal decomposition features")
    decomposition_features = ['Sales_MA_52', 'Sales_MA_26', 'Sales_MA_12', 'Sales_YoY', 'Sales_QoQ']
    return df, decomposition_features

# ================================================================================
# PHASE 4: ANALYSIS & MODELING
# ================================================================================

def prepare_features(df, exclude_cols=None):
    """
    Prepare features for modeling.
    
    This function handles:
    - Feature selection
    - Categorical encoding
    - Data type validation
    """
    if exclude_cols is None:
        exclude_cols = ['Weekly_Sales', 'Date']
    
=======
                # Resample to weekly frequency and interpolate missing values
                sales_ts = group_data.set_index('Date')['Weekly_Sales'].resample('W').mean().interpolate()
                
                # Perform decomposition
                decomposition = seasonal_decompose(sales_ts, period=52)
                
                # Plot decomposition
                plt.figure(figsize=(15, 10))
                plt.subplot(411)
                plt.plot(sales_ts)
                plt.title(f'Seasonal Decomposition - Store {row["Store"]}, Dept {row["Dept"]}')
                plt.ylabel('Observed')
                
                plt.subplot(412)
                plt.plot(decomposition.trend)
                plt.ylabel('Trend')
                
                plt.subplot(413)
                plt.plot(decomposition.seasonal)
                plt.ylabel('Seasonal')
                
                plt.subplot(414)
                plt.plot(decomposition.resid)
                plt.ylabel('Residual')
                
                plt.tight_layout()
                plt.savefig(f'plots/seasonal_decomposition/store_{row["Store"]}_dept_{row["Dept"]}.png')
                plt.close()
                
            except Exception as e:
                print(f"Could not perform decomposition for Store {row['Store']}, Dept {row['Dept']}: {str(e)}")
    
    decomposition_features = ['Sales_MA_52', 'Sales_MA_26', 'Sales_MA_12', 'Sales_YoY', 'Sales_QoQ']
    return df, decomposition_features

def prepare_features(df, exclude_cols=None):
    """Prepare features for modeling"""
    if exclude_cols is None:
        exclude_cols = ['Weekly_Sales', 'Date']
    
    # Select features
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    feature_cols = [col for col in df.columns if col not in exclude_cols]
    
    # Convert categorical columns to dummy variables
    categorical_cols = df[feature_cols].select_dtypes(include=['object']).columns
    if len(categorical_cols) > 0:
        print(f"Converting {len(categorical_cols)} categorical columns to dummy variables...")
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
    
<<<<<<< HEAD
=======
    # Update feature columns after dummy creation
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    feature_cols = [col for col in df.columns if col not in exclude_cols]
    
    # Ensure all feature columns are numeric
    for col in feature_cols:
        if df[col].dtype == 'object':
<<<<<<< HEAD
=======
            # Try to convert to numeric, if fails, drop the column
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
            try:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            except:
                print(f"Warning: Dropping non-numeric column {col}")
                feature_cols.remove(col)
    
<<<<<<< HEAD
    feature_cols = [col for col in feature_cols if col in df.columns and 
                   df[col].dtype in ['float64', 'int64', 'float32', 'int32', 'bool']]
    
    print(f"✓ Final feature count: {len(feature_cols)}")
    return df, feature_cols

def train_models(df, feature_cols, target_col='Weekly_Sales'):
    """
    Train and evaluate machine learning models.
    
    Models trained:
    - Linear Regression: Baseline interpretable model
    - XGBoost: Advanced gradient boosting for better accuracy
    
    Returns:
        tuple: (results dict, trained models dict)
    """
    print("\n" + "=" * 70)
    print("PHASE 4: ANALYSIS & MODELING")
    print("=" * 70)
    
    df = df.sort_values('Date')
    
    # Final data cleaning
    print("Performing final data validation...")
    
    X_temp = df[feature_cols]
    inf_cols = []
    for col in feature_cols:
=======
    # Final feature columns update
    feature_cols = [col for col in feature_cols if col in df.columns and df[col].dtype in ['float64', 'int64', 'float32', 'int32', 'bool']]
    
    print(f"Final feature count: {len(feature_cols)}")
    return df, feature_cols

def train_models(df, feature_cols, target_col='Weekly_Sales'):
    """Train and evaluate models"""
    print("Training models...")
    
    # Sort data by date
    df = df.sort_values('Date')
    
    # Additional data cleaning for infinite values
    print("Performing final data validation...")
    
    # Check for infinite values in features (only numeric columns)
    X_temp = df[feature_cols]
    inf_cols = []
    for col in feature_cols:
        # Only check numeric columns for infinite values
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
        if df[col].dtype in ['float64', 'int64', 'float32', 'int32']:
            try:
                if np.isinf(X_temp[col]).any():
                    inf_cols.append(col)
            except TypeError:
<<<<<<< HEAD
                continue
    
    if inf_cols:
        print(f"   Handling infinite values in {len(inf_cols)} columns...")
=======
                # Skip if column can't be checked for inf values
                continue
    
    if inf_cols:
        print(f"Found infinite values in columns: {inf_cols}")
        # Replace infinite values with median
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
        for col in inf_cols:
            median_val = df[col].replace([np.inf, -np.inf], np.nan).median()
            if pd.isna(median_val):
                median_val = 0
            df[col] = df[col].replace([np.inf, -np.inf], median_val)
    
<<<<<<< HEAD
    # Clip extreme values
    for col in feature_cols:
        if df[col].dtype in ['float64', 'int64']:
            max_safe_value = 1e10
            df[col] = df[col].clip(-max_safe_value, max_safe_value)
    
    df = df.dropna(subset=feature_cols + [target_col])
    
    if len(df) == 0:
        print("Error: No valid data remaining")
        return None, None
    
    print(f"✓ Training with {len(df):,} samples and {len(feature_cols)} features")
    
    # Time-based train-test split
    train_size = int(len(df) * 0.8)
    
=======
    # Check for very large values that might cause overflow
    for col in feature_cols:
        if df[col].dtype in ['float64', 'int64']:
            # Clip values that are too large
            max_safe_value = 1e10
            df[col] = df[col].clip(-max_safe_value, max_safe_value)
    
    # Remove any remaining NaN values
    df = df.dropna(subset=feature_cols + [target_col])
    
    if len(df) == 0:
        print("Error: No valid data remaining after removing NaN values")
        return None, None
    
    print(f"Training with {len(df)} samples and {len(feature_cols)} features")
    
    # Create time-based train-test split (use last 20% for testing)
    train_size = int(len(df) * 0.8)
    
    # Initialize models
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    models = {
        'Linear Regression': LinearRegression(),
        'XGBoost': XGBRegressor(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=7,
            random_state=42
        )
    }
    
<<<<<<< HEAD
    results = {name: {'train_scores': [], 'test_scores': [], 'metrics': {}} for name in models.keys()}
    
    X = df[feature_cols]
    y = df[target_col]
    
=======
    # Dictionary to store results
    results = {name: {'train_scores': [], 'test_scores': []} for name in models.keys()}
    
    # Prepare features and target
    X = df[feature_cols]
    y = df[target_col]
    
    # Final validation
    print("Performing final validation checks...")
    print(f"X shape: {X.shape}")
    print(f"Y shape: {y.shape}")
    print(f"X contains NaN: {X.isnull().any().any()}")
    
    # Check for infinite values only in numeric columns
    numeric_X = X.select_dtypes(include=[np.number])
    if len(numeric_X.columns) > 0:
        print(f"X contains inf: {np.isinf(numeric_X.values).any()}")
    else:
        print("X contains inf: No numeric columns to check")
    
    print(f"Y contains NaN: {y.isnull().any()}")
    if np.issubdtype(y.dtype, np.number):
        print(f"Y contains inf: {np.isinf(y.values).any()}")
    else:
        print("Y contains inf: Target is not numeric")
    
    # Split the data first
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    X_train = X.iloc[:train_size]
    X_test = X.iloc[train_size:]
    y_train = y.iloc[:train_size]
    y_test = y.iloc[train_size:]
    
<<<<<<< HEAD
    # Scale features
    numeric_cols = X_train.select_dtypes(include=[np.number]).columns
    categorical_cols = X_train.select_dtypes(exclude=[np.number]).columns
    
=======
    # Separate numeric and non-numeric columns for scaling
    numeric_cols = X_train.select_dtypes(include=[np.number]).columns
    categorical_cols = X_train.select_dtypes(exclude=[np.number]).columns
    
    print(f"Numeric columns for scaling: {len(numeric_cols)}")
    print(f"Categorical columns (no scaling): {len(categorical_cols)}")
    
    # Scale only numeric features
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    scaler = StandardScaler()
    
    if len(numeric_cols) > 0:
        X_train_numeric_scaled = scaler.fit_transform(X_train[numeric_cols])
        X_test_numeric_scaled = scaler.transform(X_test[numeric_cols])
        
<<<<<<< HEAD
=======
        # Combine scaled numeric and categorical features
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
        X_train_scaled = np.hstack([
            X_train_numeric_scaled,
            X_train[categorical_cols].values if len(categorical_cols) > 0 else np.empty((len(X_train), 0))
        ])
        X_test_scaled = np.hstack([
            X_test_numeric_scaled,
            X_test[categorical_cols].values if len(categorical_cols) > 0 else np.empty((len(X_test), 0))
        ])
    else:
<<<<<<< HEAD
        X_train_scaled = X_train.values
        X_test_scaled = X_test.values
    
    print(f"\n   Training Set: {len(X_train):,} samples")
    print(f"   Test Set: {len(X_test):,} samples")
    
    # Train and evaluate models
    for name, model in models.items():
        print(f"\n🤖 Training {name}...")
        
        model.fit(X_train_scaled, y_train)
        
        train_pred = model.predict(X_train_scaled)
        test_pred = model.predict(X_test_scaled)
        
        # Calculate metrics
        train_rmse = np.sqrt(mean_squared_error(y_train, train_pred))
        test_rmse = np.sqrt(mean_squared_error(y_test, test_pred))
        train_mae = mean_absolute_error(y_train, train_pred)
        test_mae = mean_absolute_error(y_test, test_pred)
        train_r2 = r2_score(y_train, train_pred)
        test_r2 = r2_score(y_test, test_pred)
        
        results[name]['train_scores'].append(train_rmse)
        results[name]['test_scores'].append(test_rmse)
        results[name]['metrics'] = {
            'train_rmse': float(train_rmse),
            'test_rmse': float(test_rmse),
            'train_mae': float(train_mae),
            'test_mae': float(test_mae),
            'train_r2': float(train_r2),
            'test_r2': float(test_r2)
        }
        
        print(f"   ✓ Train RMSE: ${train_rmse:,.2f}")
        print(f"   ✓ Test RMSE: ${test_rmse:,.2f}")
        print(f"   ✓ Test R² Score: {test_r2:.4f}")
        
        # Plot predictions
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Actual vs Predicted over time
        sample_size = min(500, len(y_test))
        axes[0].plot(range(sample_size), y_test.values[:sample_size], label='Actual', 
                    alpha=0.7, linewidth=1.5, color='#2980b9')
        axes[0].plot(range(sample_size), test_pred[:sample_size], label='Predicted', 
                    alpha=0.7, linewidth=1.5, color='#e74c3c')
        axes[0].set_title(f'{name} - Actual vs Predicted Sales', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Time Index')
        axes[0].set_ylabel('Weekly Sales ($)')
        axes[0].legend()
        
        # Scatter plot
        axes[1].scatter(y_test.values[:sample_size], test_pred[:sample_size], alpha=0.3, s=20, color='#27ae60')
        max_val = max(y_test.values[:sample_size].max(), test_pred[:sample_size].max())
        axes[1].plot([0, max_val], [0, max_val], 'r--', linewidth=2, label='Perfect Prediction')
        axes[1].set_title(f'{name} - Prediction Scatter Plot', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Actual Sales ($)')
        axes[1].set_ylabel('Predicted Sales ($)')
        axes[1].legend()
        
        plt.tight_layout()
        plt.savefig(f'plots/{name.lower().replace(" ", "_")}_predictions.png', dpi=150, bbox_inches='tight')
        plt.close()
    
    # Model comparison plot
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    models_names = list(models.keys())
    x_pos = np.arange(len(models_names))
    width = 0.35
    
    # RMSE Comparison
    train_rmse_vals = [results[name]['metrics']['train_rmse'] for name in models_names]
    test_rmse_vals = [results[name]['metrics']['test_rmse'] for name in models_names]
    
    bars1 = axes[0].bar(x_pos - width/2, train_rmse_vals, width, label='Train RMSE', color='#3498db')
    bars2 = axes[0].bar(x_pos + width/2, test_rmse_vals, width, label='Test RMSE', color='#e74c3c')
    axes[0].set_xticks(x_pos)
    axes[0].set_xticklabels(models_names)
    axes[0].set_ylabel('RMSE ($)')
    axes[0].set_title('Model RMSE Comparison', fontsize=12, fontweight='bold')
    axes[0].legend()
    
    # R² Comparison
    train_r2_vals = [results[name]['metrics']['train_r2'] for name in models_names]
    test_r2_vals = [results[name]['metrics']['test_r2'] for name in models_names]
    
    bars3 = axes[1].bar(x_pos - width/2, train_r2_vals, width, label='Train R²', color='#27ae60')
    bars4 = axes[1].bar(x_pos + width/2, test_r2_vals, width, label='Test R²', color='#9b59b6')
    axes[1].set_xticks(x_pos)
    axes[1].set_xticklabels(models_names)
    axes[1].set_ylabel('R² Score')
    axes[1].set_title('Model R² Score Comparison', fontsize=12, fontweight='bold')
    axes[1].legend()
    
    plt.tight_layout()
    plt.savefig('plots/model_comparison.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("\n✓ Saved: plots/model_comparison.png")
=======
        # If no numeric columns, just use the data as is
        X_train_scaled = X_train.values
        X_test_scaled = X_test.values
    
    # Train and evaluate each model
    for name, model in models.items():
        print(f"\nTraining {name}...")
        
        # Train model
        model.fit(X_train_scaled, y_train)
        
        # Make predictions
        train_pred = model.predict(X_train_scaled)
        test_pred = model.predict(X_test_scaled)
        
        # Calculate scores
        train_rmse = np.sqrt(mean_squared_error(y_train, train_pred))
        test_rmse = np.sqrt(mean_squared_error(y_test, test_pred))
        
        results[name]['train_scores'].append(train_rmse)
        results[name]['test_scores'].append(test_rmse)
        
        print(f"{name} - Train RMSE: {train_rmse:.2f}, Test RMSE: {test_rmse:.2f}")
        
        # Plot actual vs predicted
        plt.figure(figsize=(12, 6))
        plt.plot(y_test.values, label='Actual')
        plt.plot(test_pred, label='Predicted')
        plt.title(f'{name} - Actual vs Predicted Sales')
        plt.xlabel('Time')
        plt.ylabel('Weekly Sales')
        plt.legend()
        plt.savefig(f'plots/{name.lower().replace(" ", "_")}_predictions.png')
        plt.close()
    
    # Plot model comparison
    plt.figure(figsize=(10, 6))
    positions = np.arange(len(models))
    width = 0.35
    
    # Plot average RMSE scores
    train_means = [np.mean(results[name]['train_scores']) for name in models]
    test_means = [np.mean(results[name]['test_scores']) for name in models]
    
    plt.bar(positions - width/2, train_means, width, label='Train RMSE')
    plt.bar(positions + width/2, test_means, width, label='Test RMSE')
    
    plt.xticks(positions, models.keys())
    plt.ylabel('RMSE')
    plt.title('Model Comparison')
    plt.legend()
    plt.savefig('plots/model_comparison.png')
    plt.close()
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
    
    return results, models

def analyze_feature_importance(df, feature_cols, model):
<<<<<<< HEAD
    """
    Analyze and visualize feature importance from the trained model.
    """
    print("\n📊 Analyzing Feature Importance...")
    
    feature_importance = {}
    
    if hasattr(model, 'feature_importances_'):
        importances = model.feature_importances_
        indices = np.argsort(importances)[::-1]
        
        # Create visualization
        fig, ax = plt.subplots(figsize=(12, 8))
        
        top_n = min(20, len(indices))
        top_indices = indices[:top_n]
        top_features = [feature_cols[i] for i in top_indices]
        top_importances = [importances[i] for i in top_indices]
        
        colors = plt.cm.viridis(np.linspace(0.2, 0.8, top_n))
        bars = ax.barh(range(top_n), top_importances, color=colors)
        ax.set_yticks(range(top_n))
        ax.set_yticklabels(top_features)
        ax.invert_yaxis()
        ax.set_xlabel('Feature Importance', fontsize=11)
        ax.set_title('Top 20 Most Important Features (XGBoost)', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('plots/feature_importance.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ Saved: plots/feature_importance.png")
        
        # Store top 10 features
        print("\n   Top 10 Important Features:")
        for i, idx in enumerate(indices[:10]):
            feature_importance[feature_cols[idx]] = float(importances[idx])
            print(f"   {i+1}. {feature_cols[idx]}: {importances[idx]:.4f}")
    
    return feature_importance

# ================================================================================
# PHASE 5: CONCLUSION & RESULTS EXPORT
# ================================================================================

def export_results(quality_report, eda_stats, model_results, feature_importance):
    """
    Export all results to JSON for the HTML dashboard.
    """
    print("\n" + "=" * 70)
    print("PHASE 5: EXPORTING RESULTS")
    print("=" * 70)
    
    results_summary = {
        'generated_at': datetime.now().isoformat(),
        'project_title': 'Sales Forecasting - Big Data Analysis Project',
        'dataset': {
            'name': 'Walmart Sales Forecast Dataset',
            'source': 'Kaggle',
            'records': quality_report.get('total_records', 0),
            'features': quality_report.get('total_columns', 0),
            'date_range': quality_report.get('date_range', {}),
            'stores': quality_report.get('stores', 0),
            'departments': quality_report.get('departments', 0)
        },
        'quality_report': quality_report,
        'eda_statistics': {
            'mean_sales': eda_stats.get('mean_sales', 0),
            'median_sales': eda_stats.get('median_sales', 0),
            'std_sales': eda_stats.get('std_sales', 0)
        },
        'model_results': model_results,
        'feature_importance': feature_importance,
        'visualizations': [
            'plots/eda/sales_distribution_analysis.png',
            'plots/eda/time_trend_analysis.png',
            'plots/eda/store_performance_analysis.png',
            'plots/eda/correlation_heatmap.png',
            'plots/eda/department_analysis.png',
            'plots/eda/external_factors_analysis.png',
            'plots/linear_regression_predictions.png',
            'plots/xgboost_predictions.png',
            'plots/model_comparison.png',
            'plots/feature_importance.png'
        ]
    }
    
    with open('results_summary.json', 'w') as f:
        json.dump(results_summary, f, indent=2)
    
    print("✓ Results exported to: results_summary.json")
    return results_summary

def print_conclusions(model_results):
    """
    Print conclusions and business insights.
    """
    print("\n" + "=" * 70)
    print("CONCLUSIONS & BUSINESS INSIGHTS")
    print("=" * 70)
    
    print("\n📊 Model Performance Summary:")
    for model_name, metrics in model_results.items():
        m = metrics['metrics']
        print(f"\n   {model_name}:")
        print(f"   • Test RMSE: ${m['test_rmse']:,.2f}")
        print(f"   • Test MAE: ${m['test_mae']:,.2f}")
        print(f"   • Test R² Score: {m['test_r2']:.4f} ({m['test_r2']*100:.1f}% variance explained)")
    
    # Determine best model
    best_model = min(model_results.keys(), key=lambda x: model_results[x]['metrics']['test_rmse'])
    best_rmse = model_results[best_model]['metrics']['test_rmse']
    best_r2 = model_results[best_model]['metrics']['test_r2']
    
    print(f"\n🏆 Best Model: {best_model}")
    print(f"   • Achieves ${best_rmse:,.2f} RMSE on test data")
    print(f"   • Explains {best_r2*100:.1f}% of sales variance")
    
    print("\n💡 Key Business Insights:")
    print("   1. Seasonal patterns significantly impact sales - plan inventory accordingly")
    print("   2. Store type and size are strong predictors of weekly sales")
    print("   3. Holiday weeks show notably higher sales - optimize staffing and stock")
    print("   4. Economic indicators (CPI, unemployment) have moderate influence on sales")
    print("   5. XGBoost outperforms Linear Regression - consider ensemble methods")
    
    print("\n📈 Recommendations:")
    print("   1. Implement rolling forecasts using the XGBoost model")
    print("   2. Focus promotional efforts on high-performing departments")
    print("   3. Adjust inventory levels based on seasonal decomposition insights")
    print("   4. Monitor economic indicators for macro-level demand changes")

# ================================================================================
# MAIN EXECUTION
# ================================================================================

def main():
    """
    Main function to execute the complete BDA pipeline.
    """
    print("\n" + "=" * 70)
    print("  SALES FORECASTING - BIG DATA ANALYSIS PROJECT")
    print("  Walmart Sales Dataset Analysis")
    print("=" * 70)
    
    try:
        # Phase 1: Data Acquisition
        df = load_data()
        
        # Data Quality Analysis
        quality_report = analyze_data_quality(df)
        
        # Phase 2: Preprocessing
        df = create_time_features(df)
        df = create_lag_features(df)
        df = handle_missing_values(df)
        df, decomp_features = perform_seasonal_decomposition(df)
        
        # Clean dataset
        initial_size = len(df)
        df = df.dropna()
        final_size = len(df)
        print(f"\n✓ Data size after cleaning: {final_size:,} rows (removed {initial_size - final_size:,} rows)")
=======
    """Analyze feature importance using the trained model"""
    print("\nAnalyzing feature importance...")
    
    if hasattr(model, 'feature_importances_'):
        # For tree-based models
        importances = model.feature_importances_
        indices = np.argsort(importances)[::-1]
        
        # Plot feature importances
        plt.figure(figsize=(12, 6))
        plt.title('Feature Importances')
        plt.bar(range(len(indices[:20])), importances[indices[:20]])
        plt.xticks(range(len(indices[:20])), [feature_cols[i] for i in indices[:20]], rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig('plots/feature_importance.png')
        plt.close()
        
        # Print top 10 important features
        print("\nTop 10 Important Features:")
        for i in indices[:10]:
            print(f"{feature_cols[i]}: {importances[i]:.4f}")

def main():
    """Main function to run the sales forecasting analysis"""
    print("Starting Sales Forecasting Analysis...")
    
    try:
        # Load data
        df = load_data()
        
        # Create time features
        df = create_time_features(df)
        
        # Create lag features
        df = create_lag_features(df)
        
        # Handle missing values
        df = handle_missing_values(df)
        
        # Perform seasonal decomposition
        df, decomp_features = perform_seasonal_decomposition(df)
        
        # Remove rows with NaN values (created by lag features)
        initial_size = len(df)
        df = df.dropna()
        final_size = len(df)
        
        print(f"\nData size after cleaning: {final_size} rows (removed {initial_size - final_size} rows with missing values)")
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
        
        if final_size == 0:
            print("Error: No valid data remaining after cleaning")
            return
        
<<<<<<< HEAD
        # Phase 3: EDA
        eda_stats = perform_eda(df)
        
        # Phase 4: Modeling
        df, feature_cols = prepare_features(df)
        print(f"\n✓ Total features for modeling: {len(feature_cols)}")
        
        model_results, models = train_models(df, feature_cols)
        
        feature_importance = {}
        if models is not None and 'XGBoost' in models:
            feature_importance = analyze_feature_importance(df, feature_cols, models['XGBoost'])
        
        # Phase 5: Conclusions & Export
        if model_results:
            results_summary = export_results(quality_report, eda_stats, model_results, feature_importance)
            print_conclusions(model_results)
        
        print("\n" + "=" * 70)
        print("  ANALYSIS COMPLETED SUCCESSFULLY!")
        print("  All visualizations saved to: plots/")
        print("  Results summary saved to: results_summary.json")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
=======
        # Prepare features for modeling
        df, feature_cols = prepare_features(df)
        
        print(f"\nFeatures selected for modeling: {len(feature_cols)}")
        print("Sample features:", feature_cols[:5], "...")
        
        # Train and evaluate models
        results, models = train_models(df, feature_cols)
        
        if models is not None and 'XGBoost' in models:
            # Analyze feature importance for XGBoost model
            analyze_feature_importance(df, feature_cols, models['XGBoost'])
        
        print("\nSales Forecasting Analysis Completed!")
        print("All visualizations have been saved to the plots directory.")
        
    except Exception as e:
        print(f"\nError during analysis: {str(e)}")
>>>>>>> 7ad84a865bbbca742489bf3548b983fe0191ef83
        raise

if __name__ == "__main__":
    main()
