# UPI Time Series Analysis & Forecasting

This project focuses on analyzing and forecasting UPI (Unified Payments Interface) transaction data using time series techniques in Python.

---

## Project Overview

The objective of this project is to study the behavior of UPI transactions over time and apply different forecasting models to predict future values.

The analysis includes:
- Identifying trends in the data
- Transforming the data to achieve stationarity
- Applying multiple forecasting models
- Comparing model performance

---

## Project Report

A detailed report including methodology, model comparison, and conclusions is available here:

[View Full Report]((https://github.com/Tulika-65/upi-time-series-analysis/raw/main/upi_time_series_report.pdf))

---

## Dataset

The dataset consists of monthly UPI transaction values obtained from NPCI (National Payments Corporation of India).

---

## Models Used

The following time series models were implemented:

### 1. Moving Average (MA)
- Smooths short-term fluctuations
- Helps visualize overall trend

### 2. Simple Exponential Smoothing (SES)
- Assumes no trend or seasonality
- Found to be unsuitable for this dataset

### 3. Holt’s Linear Trend Model
- Captures both level and trend
- Provided better forecasts than SES

### 4. ARIMA Model
- Combines autoregression, differencing, and moving average
- Used for final forecasting and comparison

---

## Key Findings

- The time series exhibits a strong upward trend, reflecting rapid adoption of digital payments in India.
  
- Simple Exponential Smoothing (SES) produced nearly constant forecasts, showing its limitation for trending data.
  
- Holt’s Linear Trend Model improved forecast accuracy by incorporating trend.
  
- The ARIMA model provided more adaptive and stable forecasts.
---

## Insight

A key takeaway from this analysis is that **model selection should be driven by the nature of the data rather than convenience**. Ignoring key characteristics like trend can lead to misleading forecasts.

---

## Tools & Libraries

- Python  
- Pandas  
- Matplotlib  
- Statsmodels  

---

## How to Run

Run the following commands:

```bash
pip install pandas matplotlib statsmodels
python analysis.py
```
---

## Future Scope

- Incorporating ACF and PACF for systematic ARIMA parameter selection  
- Extending analysis using seasonal models (SARIMA)

---

## Author

Tulika Gautam
