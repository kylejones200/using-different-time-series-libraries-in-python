"""Generated from Jupyter notebook: greykite-1

Magics and shell lines are commented out. Run with a normal Python interpreter."""


# --- code cell ---

from greykite.framework.templates.autogen.forecast_config import ForecastConfigfrom greykite.framework.templates.forecast_config import ModelComponentsParamfrom greykite.framework.templates.forecaster import Forecasterfrom sklearn.metrics import mean_squared_error, mean_absolute_errorimport pyaf.ForecastEngine as autofimport matplotlib.pyplot as pltimport numpy as npimport pandas as pd# Install Greykite locally if needed# pip install greykite# Load your Excel datadf = pd.read_excel("Uk marriage data - unique.xlsx")# Prepare the datedf["Year"] = df["Year"].ffill().astype(int)month_map = {"Mar": 3, "Jun": 6, "Sep": 9, "Dec": 12}df["Month"] = df["Quarter"].map(month_map)df["ds"] = pd.to_datetime(dict(year = df["Year"], month = df["Month"], day = 1))# Prepare the final datasetdf_gk = df[["ds", "Births", "Marriages"]].dropna()df_gk.columns = ["ts", "y", "marriages"]# Forecastforecaster = Forecaster()forecast_config = ForecastConfig(model_template="SILVERKITE",forecast_horizon = 8,coverage = 0.95,metadata_param={"time_col": "ts","value_col": "y","regressor_cols": ["marriages"],},model_components_param = ModelComponentsParam(custom={"fit_algorithm_dict": {"fit_algorithm": "ridge"}}),)result = forecaster.run_forecast_config(df = df_gk, config = forecast_config)# View forecastforecast_df = result.forecast.dfprint(forecast_df[["ts", "y", "y_hat", "y_hat_lower", "y_hat_upper"]])


# --- code cell ---

# ! pip install greykite  # Jupyter-only


# --- code cell ---

# Load and prepare datadf = pd.read_excel("Uk marriage data - unique.xlsx")df["Year"] = df["Year"].ffill().astype(int)month_map = {"Mar": 3, "Jun": 6, "Sep": 9, "Dec": 12}df["Month"] = df["Quarter"].map(month_map)df["Date"] = pd.to_datetime(dict(year = df["Year"], month = df["Month"], day = 1))df = df[["Date", "Births", "Marriages"]].dropna()df.columns = ["Time", "Births", "Marriages"]# Forecast configurationdf = df.sort_values("Time").reset_index(drop = True)lEngine = autof.cForecastEngine()lEngine# Train the model with Births as target and Marriages as exogenous variablelEngine.train(iInputDS = df,iTime="Time",iSignal="Births",iHorizon = 8,iExogenousData = df[["Time", "Marriages"]],)# Forecastdf_forecast = lEngine.forecast(df, 8)forecast_df = df_forecast[["Time","Births_Forecast","Births_Forecast_Lower_Bound","Births_Forecast_Upper_Bound",]]# Display resultsprint(forecast_df)


# --- code cell ---

# Load and clean datadf = pd.read_excel("Uk marriage data - unique.xlsx")df["Year"] = df["Year"].ffill().astype(int)month_map = {"Mar": 3, "Jun": 6, "Sep": 9, "Dec": 12}df["Month"] = df["Quarter"].map(month_map)df["Date"] = pd.to_datetime(dict(year = df["Year"], month = df["Month"], day = 1))# Select and rename columnsdf = df[["Date", "Births", "Marriages"]].copy()df.columns = ["Time", "Births", "Marriages"]df = df.sort_values("Time").ffill().reset_index(drop = True)# Set time column as index in exogenous datadf_exog = df[["Time", "Marriages"]].set_index("Time").reset_index()# Final checksassert "Time" in df.columnsassert "Time" in df_exog.columnsassert df.shape[0] == df_exog.shape[0]# Forecasting with PyAFlEngine = autof.cForecastEngine()lEngine.train(iInputDS = df, iTime="Time", iSignal="Births", iHorizon = 8, iExogenousData = df_exog)# Forecasting resultdf_forecast = lEngine.forecast(df, 8)print(df_forecast[["Time","Births_Forecast","Births_Forecast_Lower_Bound","Births_Forecast_Upper_Bound",]].tail(8))


# --- code cell ---

df.reset_index(inplace = True)


# --- code cell ---

# Load and prepare minimal datasetdf = pd.read_excel("Uk marriage data - unique.xlsx")df["Year"] = df["Year"].ffill().astype(int)month_map = {"Mar": 3, "Jun": 6, "Sep": 9, "Dec": 12}df["Month"] = df["Quarter"].map(month_map)df["Date"] = pd.to_datetime(dict(year = df["Year"], month = df["Month"], day = 1))df = df[["Date", "Births"]].copy()df.columns = ["Time", "Births"]df = df.sort_values("Time").reset_index(drop = True).ffill()# Forecast with NO exogenous regressorengine = autof.cForecastEngine()engine.train(df, "Time", "Births", 8)# Forecast resultsdf_forecast = engine.forecast(df, 8)print(df_forecast[["Time", "Births", "Births_Forecast"]].tail(10))


# --- code cell ---

df.head()


# --- code cell ---

# Actual and forecast from the PyAF forecast DataFrameactual = df_forecast["Births"].values[-8:]predicted = df_forecast["Births_Forecast"].values[-8:]time = df_forecast["Time"]# sMAPE calculationdef smape(y_true, y_pred):return 100 * np.mean(2 * np.abs(y_pred - y_true) / (np.abs(y_pred) + np.abs(y_true)))# Metricsmae = mean_absolute_error(actual, predicted)rmse = np.sqrt(mean_squared_error(actual, predicted))smape_val = smape(actual, predicted)# Minimalist Plotplt.figure(figsize=(12, 5))plt.plot(time, df_forecast["Births"], color="black", label="Actual", linewidth = 1)plt.plot(time[-8:],df_forecast["Births_Forecast"].iloc[-8:],color="red",label="Forecast",linewidth = 1,)# Edward Tufte - inspired stylingax = plt.gca()ax.spines["top"].set_visible(False)ax.spines["right"].set_visible(False)ax.spines["left"].set_position(("outward", 5))ax.spines["bottom"].set_position(("outward", 5))ax.tick_params(axis="x", labelrotation = 45)plt.xlabel("Time")plt.ylabel("Births")plt.title("Minimalist Forecast: PyAF (Red = Forecast)")plt.legend(frameon = False)plt.tight_layout()plt.savefig("pyaf_minimalist_forecast.png", dpi = 300)plt.show()print(f"MAE:   {mae:.2f}")print(f"RMSE:  {rmse:.2f}")


# --- code cell ---

lEngine = autof.cForecastEngine()lEngine.train(iInputDS = df, iTime="Time", iSignal="Births", iHorizon = 8)df_forecast = lEngine.forecast(df, 8)


# --- code cell ---

df_forecast


# --- code cell ---

forecast_only = df_forecast[df_forecast["Births"].isna()]print(f"Forecast horizon returned: {len(forecast_only)} periods")print(forecast_only[["Time", "Births_Forecast"]])


# --- code cell ---

# Convert time columndf_forecast["Time"] = pd.to_datetime(df_forecast["Time"])# Split observed and forecast periodsobserved_df = df_forecast[df_forecast["Births"].notna()]forecast_df = df_forecast[df_forecast["Births"].isna()]# Plot: Minimalist styleplt.figure(figsize=(12, 5))plt.plot(observed_df["Time"],observed_df["Births"],color="black",label="Actual",linewidth = 1,)plt.plot(forecast_df["Time"],forecast_df["Births_Forecast"],color="red",label="Forecast",linewidth = 1,)ax = plt.gca()ax.spines["top"].set_visible(False)ax.spines["right"].set_visible(False)ax.spines["left"].set_position(("outward", 5))ax.spines["bottom"].set_position(("outward", 5))plt.title("UK Births by Quarter")plt.legend(frameon = False)plt.tight_layout()plt.savefig("pyaf_minimalist_forecast.png", dpi = 300)plt.show()# Compute metrics using the last 8 actuals (if available)actual = observed_df["Births"].values[-8:]predicted = observed_df["Births_Forecast"].values[-8:]def smape(y_true, y_pred):return 100 * np.mean(2 * np.abs(y_pred - y_true) / (np.abs(y_true) + np.abs(y_pred)))mae = mean_absolute_error(actual, predicted)rmse = np.sqrt(mean_squared_error(actual, predicted))smape_val = smape(actual, predicted)print(f"MAE:   {mae:.2f}")print(f"RMSE:  {rmse:.2f}")print(f"sMAPE: {smape_val:.2f}%")


# --- code cell ---

# Plot a zoomed - in version: from 1980 onwardzoom_df = df_forecast.copy()zoom_df["Time"] = pd.to_datetime(zoom_df["Time"])zoom_df = zoom_df[zoom_df["Time"] >= "1980 - 01 - 01"]observed_zoom = zoom_df[zoom_df["Births"].notna()]forecast_zoom = zoom_df[zoom_df["Births"].isna()]# Minimalist zoomed - in plotplt.figure(figsize=(12, 4))plt.plot(observed_zoom["Time"],observed_zoom["Births"],color="black",label="Actual",linewidth = 1,)plt.plot(forecast_zoom["Time"],forecast_zoom["Births_Forecast"],color="red",label="Forecast",linewidth = 1,)ax = plt.gca()ax.spines["top"].set_visible(False)ax.spines["right"].set_visible(False)ax.spines["left"].set_position(("outward", 5))ax.spines["bottom"].set_position(("outward", 5))plt.xticks(rotation = 45)plt.xlabel("Time")plt.ylabel("Births")plt.title("UK Births (Zoom: 1980 to Forecast)")plt.legend(frameon = False)plt.tight_layout()plt.savefig("pyaf_zoomed_forecast.png", dpi = 300)plt.show()


# --- code cell ---

# Ensure Time column is in datetime formatdf["Time"] = pd.to_datetime(df["Time"])# Split into train (up to 1979) and full set for later forecast alignmenttrain_df = df[df["Time"] < "1980 - 01 - 01"].copy()full_df = df.copy()# Determine how many future points to forecast (1980 to end)forecast_horizon = full_df[full_df["Time"] >= "1980 - 01 - 01"].shape[0]# Train model on pre - 1980 data and forecast through to the endengine = autof.cForecastEngine()engine.train(iInputDS = train_df, iTime="Time", iSignal="Births", iHorizon = forecast_horizon)# Forecast from 1980 forwarddf_forecast = engine.forecast(train_df, forecast_horizon)df_forecast["Time"] = pd.to_datetime(df_forecast["Time"])# Show forecast range for confirmationdf_forecast.tail(forecast_horizon)


# --- code cell ---

# Plot forecast from 1980 onward using updated forecastdf_forecast["Time"] = pd.to_datetime(df_forecast["Time"])forecast_only = df_forecast[df_forecast["Births"].isna()]# Minimalist forecast - only plotplt.figure(figsize=(12, 4))plt.plot(forecast_only["Time"],forecast_only["Births_Forecast"],color="red",label="Forecast",linewidth = 1,)ax = plt.gca()ax.spines["top"].set_visible(False)ax.spines["right"].set_visible(False)ax.spines["left"].set_position(("outward", 5))ax.spines["bottom"].set_position(("outward", 5))plt.xticks(rotation = 45)plt.xlabel("Time")plt.ylabel("Births")plt.title("Forecasted UK Births (1980 onward, PyAF)")plt.legend(frameon = False)plt.tight_layout()plt.savefig("pyaf_forecast_1980_onward.png", dpi = 300)plt.show()


# --- code cell ---

# Assume df is your full original dataset with actuals# and df_forecast is the forecast result from PyAFdf["Time"] = pd.to_datetime(df["Time"])df_forecast["Time"] = pd.to_datetime(df_forecast["Time"])# Merge original actuals into the forecast DataFramemerged = pd.merge(df_forecast,df[["Time", "Births"]],on="Time",how="left",suffixes=("_forecasted", "_actual"),)# Filter from 1980 onwardzoom = merged[merged["Time"] >= "1980 - 01 - 01"]# Plot actuals and forecastplt.figure(figsize=(12, 4))plt.plot(zoom["Time"], zoom["Births_actual"], color="black", label="Actual", linewidth = 1)plt.plot(zoom["Time"], zoom["Births_Forecast"], color="red", label="Forecast", linewidth = 1)# Minimalist Tufte - style plotax = plt.gca()ax.spines["top"].set_visible(False)ax.spines["right"].set_visible(False)ax.spines["left"].set_position(("outward", 5))ax.spines["bottom"].set_position(("outward", 5))plt.title("UK Births: Actual and Forecast (1980 to 1984)")plt.legend(frameon = False)plt.tight_layout()plt.savefig("uk_births_actual_forecast_fixed.png", dpi = 300)plt.show()
