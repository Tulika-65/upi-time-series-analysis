import pandas as pd
import os
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import SimpleExpSmoothing
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.arima.model import ARIMA

#combining data
files = os.listdir("data")
df = pd.concat([pd.read_excel(f"data/{file}") for file in files if file.endswith(".xlsx")])

print(df.head())

#sorting
df['Month'] = pd.to_datetime(df['Month'])
df = df.sort_values('Month')
df.set_index('Month', inplace=True)
df = df[['Volume (In Mn.)']]
df['Volume (In Mn.)'] = pd.to_numeric(df['Volume (In Mn.)'], errors='coerce')
df = df.dropna()  #removing missing points
print(df.head())

#visualisation
df.plot()
plt.title('UPI Transactions Over Time')
plt.show()

#differencing
df_diff = df.diff()
rolling_mean = df_diff.rolling(window=3).mean()
plt.figure()

plt.plot(df_diff, label='Differenced Data')
plt.plot(rolling_mean, label='Rolling Mean') #moving averages

plt.legend()
plt.title("Rolling Mean of Differenced Series")
plt.show()

#The differenced series appears to be approximately stationary.

#Model 1 (Moving Averages)
df['MA_3'] = df['Volume (In Mn.)'].rolling(window=3).mean()
plt.figure()
plt.plot(df['Volume (In Mn.)'], label= 'Original')
plt.plot(df['MA_3'], label ='Moving Averages (3)')
plt.legend()
plt.title('Moving Average Model')
plt.show()

#Model 1 Forecasting
data = df['Volume (In Mn.)'].tolist()
forecast_ma = []
print(df.tail())
for i in range(3):
    next_val = sum(data[-3:])/3
    forecast_ma.append(next_val)
    data.append(next_val)

print('Moving Average Forecast for next 3 months')
print(forecast_ma)

#Model 1 Plotting
future_index = pd.date_range(start=df.index[-1], periods=4, freq='M')[1:]

plt.figure()
plt.plot(df['Volume (In Mn.)'], label='Original')
plt.plot(future_index, forecast_ma, linestyle='--', label='MA Forecast')

plt.legend()
plt.title('Moving Average Forecast')
plt.show()

#Model 2
model = SimpleExpSmoothing(df['Volume (In Mn.)'])
fit = model.fit(smoothing_level= 0.3)

forecast_exp=fit.forecast(3)
print(forecast_exp)

#Model 2 Plotting
plt.figure()
plt.plot(df['Volume (In Mn.)'], label= 'Original')
plt.plot(forecast_exp, linestyle= '--', label= 'Exponential Smoothing Forecast')

plt.legend()
plt.title('Exponential Smoothing Forecast')
plt.show()

#Model 2 shows a bad forecast, so Holt's Linear Trend Method is to be used now

#Holt Forecast
model = ExponentialSmoothing(df['Volume (In Mn.)'], trend = 'add')
fit = model.fit()

forecast_holt=fit.forecast(3)
print(forecast_holt)

#Holt Plotting
plt.figure()
plt.plot(df['Volume (In Mn.)'], label= 'Original')
plt.plot(forecast_holt, linestyle= '--', label= 'Holt Forecast')

plt.legend()
plt.title('Holt Linear Trend Forecast')
plt.show()

#Model 3 (ARIMA)
model = ARIMA(df['Volume (In Mn.)'], order=(1,1,1))
fit = model.fit()

forecast_arima = fit.forecast((3))
print(forecast_arima)

#Model 3 Forecast Plotting
plt.figure()
plt.plot(df['Volume (In Mn.)'], label= 'Original')
plt.plot(forecast_arima, linestyle= '--', label= 'ARIMA Forecast')

plt.legend()
plt.title('ARIMA Forecast')
plt.show()

#Model Comparison Plotting
plt.figure()
plt.plot(df['Volume (In Mn.)'], label= 'Original')
plt.plot(forecast_holt, linestyle= '--', label= 'Holt Forecast')
plt.plot(forecast_arima, linestyle= '--', label= 'ARIMA Forecast')

plt.legend()
plt.title('Model Comparison')
plt.show()