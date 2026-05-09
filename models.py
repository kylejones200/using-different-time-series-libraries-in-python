"""Model utilities and helpers for time series examples."""

from __future__ import annotations

import logging
from typing import Iterable, Tuple

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from statsmodels.tsa.arima.model import ARIMA, ARIMAResults
import yaml



from pathlib import Path


def load_config(config_path=None):
    """Load configuration from YAML file."""
    if config_path is None:
        config_path = Path(__file__).parent / 'config.yaml'
    if not config_path.exists():
        return {}
    with open(config_path) as _f:
        import yaml as _yaml
        return _yaml.safe_load(_f) or {}

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


def fit_arima_series(
    series: pd.Series,
    order: Tuple[int, int, int],
) -> ARIMAResults:
    """Fit an ARIMA model to a univariate time series.

    Args:
        series: Target time series indexed by time.
        order: ARIMA order ``(p, d, q)``.

    Returns:
        Fitted ``ARIMAResults`` instance.
    """
    logger.info("Fitting ARIMA model with order=%s", order)
    model = ARIMA(series, order=order)
    result: ARIMAResults = model.fit()
    return result


def fit_random_forest_regressor(
    X: pd.DataFrame | np.ndarray,
    y: Iterable[float],
    n_estimators: int = 100,
    random_state: int = 42,
) -> RandomForestRegressor:
    """Fit a RandomForestRegressor for time series-style tabular features.

    Args:
        X: Feature matrix of shape (n_samples, n_features).
        y: Target values aligned with X.
        n_estimators: Number of trees in the forest.
        random_state: Random seed for reproducibility.

    Returns:
        Fitted ``RandomForestRegressor`` instance.
    """
    logger.info(
        "Fitting RandomForestRegressor with n_estimators=%d, random_state=%d",
        n_estimators,
        random_state,
    )
    model = RandomForestRegressor(
        n_estimators=n_estimators,
        random_state=random_state,
    )
    model.fit(X, np.asarray(list(y)))
    return model


