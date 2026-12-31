"""
This is a boilerplate pipeline 'data_science'
generated using Kedro 1.7.0
"""

import logging

import numpy as np
import pandas as pd
from lightgbm import LGBMRegressor
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import cross_validate
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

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


def _split_xy(df: pd.DataFrame, params: dict) -> tuple[pd.DataFrame, pd.Series]:
    x = df.drop(columns=[c for c in params["drop_columns"] if c in df.columns])
    y = df[params["target"]]
    return x, y


def _build_model(
    name: str,
    hyperparams: dict,
    categorical: list[str],
    numeric: list[str],
    random_state: int,
) -> Pipeline:
    """Buduje pipeline sklearn: preprocessing + estymator."""
    numeric_steps = [SimpleImputer(strategy="median")]

    if name == "linear_regression":
        numeric_steps.append(StandardScaler())
        estimator = LinearRegression(**hyperparams)
    elif name == "random_forest":
        estimator = RandomForestRegressor(random_state=random_state, **hyperparams)
    elif name == "lightgbm":
        estimator = LGBMRegressor(random_state=random_state, verbose=-1, **hyperparams)
    else:
        raise ValueError(f"Nieznany model: {name}")

    preprocess = ColumnTransformer(
        [
            ("num", make_pipeline(*numeric_steps), numeric),
            (
                "cat",
                make_pipeline(
                    SimpleImputer(strategy="most_frequent"),
                    OneHotEncoder(handle_unknown="ignore"),
                ),
                categorical,
            ),
        ]
    )
    return Pipeline([("preprocess", preprocess), ("model", estimator)])


def train_and_compare_models(
    train: pd.DataFrame,
    val: pd.DataFrame,
    split_params: dict,
    model_params: dict,
) -> tuple[Pipeline, dict]:
    """Trenuje modele kandydujące, liczy CV i wynik na val, wybiera najlepszy wg MAE na val."""
    x_train, y_train = _split_xy(train, model_params)
    x_val, y_val = _split_xy(val, model_params)

    categorical = model_params["categorical_columns"]
    numeric = [c for c in x_train.columns if c not in categorical]
    folds = time_series_folds(
        train[split_params["date_column"]], split_params["cv_splits"]
    )

    results = {}
    fitted = {}
    for name, hyperparams in model_params["candidates"].items():
        model = _build_model(
            name, hyperparams, categorical, numeric, model_params["random_state"]
        )
        cv = cross_validate(
            model,
            x_train,
            y_train,
            cv=folds,
            scoring=["neg_mean_absolute_error", "neg_root_mean_squared_error"],
        )
        model.fit(x_train, y_train)
        predictions = model.predict(x_val)

        results[name] = {
            "cv_mae": float(-cv["test_neg_mean_absolute_error"].mean()),
            "cv_rmse": float(-cv["test_neg_root_mean_squared_error"].mean()),
            "val_mae": float(mean_absolute_error(y_val, predictions)),
            "val_rmse": float(root_mean_squared_error(y_val, predictions)),
            "val_r2": float(r2_score(y_val, predictions)),
        }
        fitted[name] = model
        logger.info("%s: %s", name, results[name])

    best_name = min(results, key=lambda n: results[n]["val_mae"])
    logger.info("Najlepszy model (val MAE): %s", best_name)

    report = {"best_model": best_name, "models": results}
    return fitted[best_name], report
