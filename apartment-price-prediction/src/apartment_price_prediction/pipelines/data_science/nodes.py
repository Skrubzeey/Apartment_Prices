import logging

import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import cross_validate

logger = logging.getLogger(__name__)


def split_by_time(
    df: pd.DataFrame, params: dict
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Dzieli dane czasowo: najstarsze miesiące -> train, potem val, najnowsze -> test."""
    date_col = params["date_column"]
    n_test = params["test_months"]
    n_val = params["val_months"]
    months = sorted(df[date_col].unique())

    if len(months) < n_test + n_val + 1:
        raise ValueError(
            f"Za mało miesięcy ({len(months)}) na podział: "
            f"potrzeba co najmniej {n_test + n_val + 1}"
        )

    test_months = months[-n_test:]
    val_months = months[-(n_test + n_val) : -n_test]
    train_months = months[: -(n_test + n_val)]

    train = df[df[date_col].isin(train_months)].reset_index(drop=True)
    val = df[df[date_col].isin(val_months)].reset_index(drop=True)
    test = df[df[date_col].isin(test_months)].reset_index(drop=True)

    logger.info(
        "Podział czasowy: train %s (%s mies.), val %s, test %s",
        len(train),
        len(train_months),
        len(val),
        len(test),
    )
    return train, val, test


def time_series_folds(
    dates: pd.Series, n_splits: int
) -> list[tuple[np.ndarray, np.ndarray]]:
    """Foldy CV z oknem rosnącym: trening na miesiącach < M, walidacja na miesiącu M."""
    values = dates.to_numpy()
    months = np.sort(np.unique(values))
    if len(months) < n_splits + 1:
        raise ValueError(f"Za mało miesięcy ({len(months)}) na {n_splits} foldów CV")

    folds = []
    for month in months[-n_splits:]:
        train_idx = np.where(values < month)[0]
        val_idx = np.where(values == month)[0]
        folds.append((train_idx, val_idx))
    return folds


def cross_validate_baseline(train: pd.DataFrame, params: dict) -> dict:
    """Walidacja krzyżowa (czasowa) modelu bazowego: mediana ceny."""
    folds = time_series_folds(train[params["date_column"]], params["cv_splits"])
    y = train[params["target"]]
    x_dummy = np.zeros((len(y), 1))

    scores = cross_validate(
        DummyRegressor(strategy="median"),
        x_dummy,
        y,
        cv=folds,
        scoring=["neg_mean_absolute_error", "neg_root_mean_squared_error"],
    )
    metrics = {
        "baseline_cv_mae": float(-scores["test_neg_mean_absolute_error"].mean()),
        "baseline_cv_rmse": float(-scores["test_neg_root_mean_squared_error"].mean()),
        "cv_splits": params["cv_splits"],
    }
    logger.info("Baseline CV: %s", metrics)
    return metrics
