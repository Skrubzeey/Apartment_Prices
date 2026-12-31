"""
This is a boilerplate test file for pipeline 'data_science'
generated using Kedro 1.7.0.
Please add your pipeline tests here.

Kedro recommends using `pytest` framework, more info about it can be found
in the official documentation:
https://docs.pytest.org/en/latest/getting-started.html
"""

import pandas as pd
import pytest

from apartment_price_prediction.pipelines.data_science.nodes import (
    cross_validate_baseline,
    split_by_time,
    time_series_folds,
    train_and_compare_models,
)

SPLIT_PARAMS = {
    "date_column": "source_month",
    "target": "price",
    "test_months": 1,
    "val_months": 1,
    "cv_splits": 2,
}


def make_df(months: list[str]) -> pd.DataFrame:
    rows = []
    for i, month in enumerate(months):
        for j in range(3):
            rows.append(
                {"source_month": pd.Timestamp(month), "price": 100000 * (i + 1) + j}
            )
    return pd.DataFrame(rows)


def test_split_puts_newest_month_in_test():
    df = make_df(["2024-01-01", "2024-02-01", "2024-03-01", "2024-04-01"])
    train, val, test = split_by_time(df, SPLIT_PARAMS)

    assert set(test["source_month"]) == {pd.Timestamp("2024-04-01")}
    assert set(val["source_month"]) == {pd.Timestamp("2024-03-01")}
    assert train["source_month"].max() < val["source_month"].min()
    assert len(train) + len(val) + len(test) == len(df)


def test_split_raises_when_too_few_months():
    df = make_df(["2024-01-01", "2024-02-01"])
    with pytest.raises(ValueError):
        split_by_time(df, SPLIT_PARAMS)


def test_folds_never_use_future_months():
    df = make_df(["2024-01-01", "2024-02-01", "2024-03-01"])
    folds = time_series_folds(df["source_month"], n_splits=2)

    assert len(folds) == 2
    for train_idx, val_idx in folds:
        train_dates = df.loc[train_idx, "source_month"]
        val_dates = df.loc[val_idx, "source_month"]
        assert train_dates.max() < val_dates.min()


def test_baseline_cv_returns_metrics():
    df = make_df(["2024-01-01", "2024-02-01", "2024-03-01"])
    metrics = cross_validate_baseline(df, SPLIT_PARAMS)

    assert metrics["baseline_cv_mae"] > 0
    assert metrics["cv_splits"] == 2


MODEL_PARAMS = {
    "target": "price",
    "drop_columns": ["id", "price", "source_month"],
    "categorical_columns": ["city"],
    "random_state": 42,
    "candidates": {
        "linear_regression": {},
        "random_forest": {"n_estimators": 10, "max_depth": 3},
    },
}


def make_training_df(months: list[str]) -> pd.DataFrame:
    rows = []
    for month in months:
        for i in range(20):
            sqm = 30 + i * 3
            city = "a" if i % 2 == 0 else "b"
            bonus = 50000 if city == "a" else 0
            rows.append(
                {
                    "id": f"{month}-{i}",
                    "source_month": pd.Timestamp(month),
                    "city": city,
                    "squareMeters": float(sqm),
                    "price": sqm * 10000 + bonus,
                }
            )
    return pd.DataFrame(rows)


def test_training_returns_best_model_and_report():
    train = make_training_df(["2024-01-01", "2024-02-01", "2024-03-01"])
    val = make_training_df(["2024-04-01"])

    model, report = train_and_compare_models(train, val, SPLIT_PARAMS, MODEL_PARAMS)

    assert report["best_model"] in MODEL_PARAMS["candidates"]
    assert set(report["models"]) == set(MODEL_PARAMS["candidates"])
    predictions = model.predict(val.drop(columns=["id", "price", "source_month"]))
    assert len(predictions) == len(val)
