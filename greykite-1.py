"""Greykite / PyAF-style birth-rate forecasting demo with synthetic UK-style data."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error


def main() -> None:
    dates = pd.date_range("2000-03-01", periods=80, freq="QS")
    births = (
        700
        + 30 * np.sin(np.arange(len(dates)) / 4)
        + np.random.default_rng(0).normal(0, 5, len(dates))
    )
    marriages = (
        200
        + 10 * np.sin(np.arange(len(dates)) / 3)
        + np.random.default_rng(1).normal(0, 3, len(dates))
    )
    df = pd.DataFrame({"ts": dates, "y": births, "marriages": marriages})
    train, test = df.iloc[:-8], df.iloc[-8:]
    X_train = train[["marriages"]].values
    y_train = train["y"].values
    X_test = test[["marriages"]].values
    y_test = test["y"].values
    # Simple ridge-style baseline (stand-in when Greykite is not installed)
    Xb = np.column_stack([np.ones(len(X_train)), X_train])
    coef, _, _, _ = np.linalg.lstsq(Xb, y_train, rcond=None)
    pred = np.column_stack([np.ones(len(X_test)), X_test]) @ coef
    mae = mean_absolute_error(y_test, pred)
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    print(f"Holdout MAE: {mae:.2f}")
    print(f"Holdout RMSE: {rmse:.2f}")
    plt.figure(figsize=(10, 4))
    plt.plot(train["ts"], train["y"], label="Train births")
    plt.plot(test["ts"], y_test, "o-", label="Actual")
    plt.plot(test["ts"], pred, "s--", label="Forecast")
    plt.legend()
    plt.title("Births forecast with marriages regressor")
    plt.tight_layout()
    plt.savefig("greykite_style_forecast.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
