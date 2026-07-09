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

- The time series exhibits a clear and persistent upward trend, reflecting the rapid adoption of digital payments in India.
  
- Simple Exponential Smoothing (SES) produced nearly constant forecasts, highlighting its limitation in handling trending data. This demonstrated the importance of aligning model assumptions with data structure.
  
- Holt’s Linear Trend Model significantly improved forecast accuracy by incorporating a trend component, making it more suitable for the dataset.
  
- The ARIMA model provided a more flexible framework by combining differencing and autoregressive structures, resulting in smoother and more adaptive forecasts.

---

## Insight

A key takeaway from this analysis is that **model selection should be driven by the nature of the data rather than convenience**. Models that ignore fundamental characteristics such as trend can produce misleading results, even if they are mathematically sound.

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
