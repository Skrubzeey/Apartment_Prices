import pandas as pd
import pytest

from apartment_price_prediction.pipelines.data_science.nodes import (
    cross_validate_baseline,
    split_by_time,
    time_series_folds,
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
