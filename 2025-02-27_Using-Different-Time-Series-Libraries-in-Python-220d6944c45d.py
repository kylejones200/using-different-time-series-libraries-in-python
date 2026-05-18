# Description: Short example for Using Different Time Series Libraries in Python.

# Load the ERCOT dataset and parse dates

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from darts import TimeSeries
from darts.models import ExponentialSmoothing
from data_io import read_csv
from prophet import Prophet
from sklearn.preprocessing import StandardScaler
from statsmodels.tsa.seasonal import seasonal_decompose

df = read_csv("ercot_load_data.csv", parse_dates=["date"])

# Set the date column as the index
df.set_index("date", inplace=True)

# Resample to hourly data by taking the mean
df = df.resample("h").mean().dropna()

# Basic line plot of energy demand over time
plt.figure(figsize=(12, 6))
plt.plot(df.index, df["values"], label="Demand")
plt.title("Energy Demand Over Time (Hourly)")
plt.xlabel("Date")
plt.ylabel("Demand (MW)")

plt.tight_layout()

# Customization: No top and right spines, no grid lines
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
plt.savefig("ercot_demand_plot.png")
plt.show()

# Seasonal decomposition
decomposition = seasonal_decompose(df["values"], period=24, model="additive")

plt.figure(figsize=(12, 10))
plt.subplot(311)
plt.plot(df.index, decomposition.trend, label="Trend", color="blue")
plt.title("Trend Component")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.subplot(312)
plt.plot(df.index, decomposition.seasonal, label="Seasonality", color="green")
plt.title("Seasonal Component")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.subplot(313)
plt.plot(df.index, decomposition.resid, label="Residual", color="red")
plt.title("Residual Component")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("seasonal_decomposition_ercot.png")
plt.show()

# Feature engineering for ML
df["hour"] = df.index.hour
df["day_of_week"] = df.index.dayofweek

scaler = StandardScaler()
scaled_features = scaler.fit_transform(df[["values", "hour", "day_of_week"]])
scaled_df = pd.DataFrame(scaled_features, columns=["values", "hour", "day_of_week"])

plt.figure(figsize=(15, 10))
plt.subplot(221)
sns.boxplot(x=df["hour"], y=df["values"])
plt.title("Demand by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Demand (MW)")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.subplot(222)
sns.boxplot(x=df["day_of_week"], y=df["values"])
plt.title("Demand by Day of Week")
plt.xlabel("Day of Week (0=Monday)")
plt.ylabel("Demand (MW)")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.subplot(223)
correlation_matrix = scaled_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", center=0)
plt.title("Correlation Matrix")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.subplot(224)
sns.histplot(scaled_df["values"], kde=True)
plt.title("Distribution of Scaled Demand")
plt.xlabel("Standardized Demand")
plt.ylabel("Count")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("feature_analysis_ercot.png")
plt.show()


def prophet_forecast(df, periods=24):
    df = df.reset_index()
    prophet_df = df[["date", "values"]]
    prophet_df.rename(columns={"date": "ds", "values": "y"}, inplace=True)
    model = Prophet(daily_seasonality=True, weekly_seasonality=True)
    model.fit(prophet_df)
    future = model.make_future_dataframe(periods=periods, freq="h")
    forecast = model.predict(future)
    return forecast, model


def main():
    global df
    prophet_results, m = prophet_forecast(df)
    fig = m.plot_components(prophet_results)
    fig.set_size_inches(15, 10)
    plt.tight_layout()
    plt.savefig("prophet_components.png")
    plt.show()

    # Set date as index and resample to hourly mean
    df.set_index("date", inplace=True)
    df = df.resample("h").mean().dropna()
    df.reset_index(inplace=True)
    # Convert to Darts TimeSeries
    series = TimeSeries.from_dataframe(df, time_col="date", value_cols="values")
    # Create and train model
    model = ExponentialSmoothing()
    model.fit(series)
    # Generate forecast for the next 24 hours
    forecast = model.predict(24)
    # Plotting
    plt.figure(figsize=(15, 8))
    series.plot(label="Actual")
    forecast.plot(label="Forecast")
    plt.title("Energy Demand Forecast (Exponential Smoothing)")
    plt.xlabel("Time")
    plt.ylabel("Demand")
    plt.legend()
    plt.tight_layout()
    plt.savefig("forecast_comparison.png")
    plt.show()


if __name__ == "__main__":
    main()
