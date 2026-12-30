import pandera.pandas as pa

YES_NO = ["yes", "no"]
AMENITY_COLUMNS = [
    "hasParkingSpace",
    "hasBalcony",
    "hasElevator",
    "hasSecurity",
    "hasStorageRoom",
]


def build_apartments_schema(params: dict) -> pa.DataFrameSchema:
    """Schemat surowych danych o mieszkaniach po ingeście."""
    price = params["price"]
    sqm = params["square_meters"]
    missing_cols = params["missing_check_columns"]
    max_missing = params["max_missing_ratio"]

    columns = {
        "id": pa.Column(str, nullable=False),
        "city": pa.Column(str, nullable=False),
        "price": pa.Column(
            float, pa.Check.in_range(price["min"], price["max"]), coerce=True
        ),
        "squareMeters": pa.Column(
            float, pa.Check.in_range(sqm["min"], sqm["max"]), coerce=True
        ),
        "rooms": pa.Column(int, pa.Check.in_range(1, params["max_rooms"]), coerce=True),
        "buildYear": pa.Column(
            float,
            pa.Check.in_range(params["min_build_year"], params["max_build_year"]),
            nullable=True,
            coerce=True,
        ),
        "latitude": pa.Column(float, pa.Check.in_range(49.0, 55.0), nullable=True),
        "longitude": pa.Column(float, pa.Check.in_range(14.0, 24.5), nullable=True),
        "source_month": pa.Column(str, pa.Check.str_matches(r"^\d{4}-\d{2}$")),
    }
    for col in AMENITY_COLUMNS:
        columns[col] = pa.Column(str, pa.Check.isin(YES_NO), nullable=True)

    return pa.DataFrameSchema(
        columns,
        checks=[
            pa.Check(
                lambda df: df[missing_cols].isna().mean() <= max_missing,
                error=f"Udział braków przekracza {max_missing} w kolumnach {missing_cols}",
            )
        ],
        unique=["id", "source_month"],
        strict=False,
    )
