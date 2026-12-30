import pandas as pd
import pytest
from pandera.errors import SchemaErrors

from apartment_price_prediction.pipelines.data_processing.nodes import (
    clean_apartments,
    create_features,
    ingest_snapshots,
    validate_apartments,
)

VALIDATION_PARAMS = {
    "price": {"min": 10000, "max": 50000000},
    "square_meters": {"min": 10, "max": 1000},
    "max_rooms": 10,
    "min_build_year": 1800,
    "max_build_year": 2026,
    "max_missing_ratio": 0.5,
    "missing_check_columns": ["floor", "buildYear"],
}


def make_valid_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "id": ["a1", "a2"],
            "city": ["bydgoszcz", "torun"],
            "price": [450000, 520000],
            "squareMeters": [50.0, 62.5],
            "rooms": [2, 3],
            "buildYear": [2010.0, None],
            "latitude": [53.12, 53.01],
            "longitude": [18.00, 18.60],
            "floor": [3.0, 1.0],
            "hasParkingSpace": ["yes", "no"],
            "hasBalcony": ["yes", None],
            "hasElevator": ["no", "yes"],
            "hasSecurity": ["no", "no"],
            "hasStorageRoom": ["yes", "no"],
            "source_month": ["2024-06", "2024-06"],
        }
    )


def test_ingest_adds_source_month_and_skips_other_files():
    partitions = {
        "apartments_pl_2023_08": lambda: pd.DataFrame({"price": [100]}),
        "apartments_pl_2023_09": lambda: pd.DataFrame({"price": [200]}),
        "apartments_all": lambda: pd.DataFrame({"price": [999]}),
    }
    result = ingest_snapshots(partitions)
    assert len(result) == 2
    assert list(result["source_month"]) == ["2023-08", "2023-09"]


def test_ingest_raises_when_no_snapshots():
    with pytest.raises(ValueError):
        ingest_snapshots({})


def test_validation_passes_on_correct_data():
    df = make_valid_df()
    assert len(validate_apartments(df, VALIDATION_PARAMS)) == len(df)


def test_validation_fails_on_negative_price():
    df = make_valid_df()
    df.loc[0, "price"] = -1
    with pytest.raises(SchemaErrors):
        validate_apartments(df, VALIDATION_PARAMS)


def test_validation_fails_on_duplicate_listing_in_same_month():
    df = make_valid_df()
    df.loc[1, "id"] = "a1"
    with pytest.raises(SchemaErrors):
        validate_apartments(df, VALIDATION_PARAMS)


CLEANING_PARAMS = {
    "distance_columns": ["schoolDistance"],
    "group_column": "city",
    "fill_zero_columns": ["floor", "floorCount"],
    "fill_no_columns": ["hasElevator"],
    "max_missing_column_ratio": 0.5,
    "max_missing_rows_count": 0,
}


def test_cleaning_follows_notebook_steps():
    df = pd.DataFrame(
        {
            "city": ["a", "a", "b"],
            "schoolDistance": [None, 1.0, 3.0],
            "floor": [None, 2.0, 3.0],
            "floorCount": [None, 5.0, 5.0],
            "hasElevator": [None, "yes", "no"],
            "buildYear": [2000.0, None, 1990.0],
            "condition": [None, None, "good"],
        }
    )
    result = clean_apartments(df, CLEANING_PARAMS)

    assert "condition" not in result.columns
    assert len(result) == 2
    first = result.iloc[0]
    assert first["schoolDistance"] == 1.0
    assert first["floor"] == 0
    assert first["floorCount"] == 0
    assert first["hasElevator"] == "no"


def test_features_encode_binary_and_parse_date():
    df = pd.DataFrame(
        {
            "hasBalcony": ["yes", "no"],
            "source_month": ["2023-08", "2024-06"],
        }
    )
    params = {
        "binary_columns": ["hasBalcony"],
        "date_column": "source_month",
        "date_format": "%Y-%m",
    }
    result = create_features(df, params)

    assert list(result["hasBalcony"]) == [1, 0]
    assert result.loc[0, "source_month"] == pd.Timestamp("2023-08-01")
