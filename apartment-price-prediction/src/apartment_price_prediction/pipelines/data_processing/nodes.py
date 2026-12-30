import logging
import re
from collections.abc import Callable

import pandas as pd
from pandera.errors import SchemaErrors

from .schemas import build_apartments_schema

logger = logging.getLogger(__name__)

SNAPSHOT_PATTERN = re.compile(r"^apartments_pl_(\d{4})_(\d{2})$")


def ingest_snapshots(partitions: dict[str, Callable[[], pd.DataFrame]]) -> pd.DataFrame:
    """Wczytuje miesięczne snapshoty i łączy je w jedną tabelę z kolumną source_month."""
    frames = []
    for name in sorted(partitions):
        match = SNAPSHOT_PATTERN.match(name)
        if not match:
            logger.info("Pomijam plik spoza wzorca: %s", name)
            continue
        df = partitions[name]()
        df["source_month"] = f"{match.group(1)}-{match.group(2)}"
        frames.append(df)
        logger.info("Wczytano %s: %s", name, df.shape)

    if not frames:
        raise ValueError("Brak snapshotów apartments_pl_RRRR_MM w data/01_raw")

    return pd.concat(frames, ignore_index=True)


def validate_apartments(df: pd.DataFrame, params: dict) -> pd.DataFrame:
    """Waliduje dane po ingeście; przerywa pipeline, jeśli dane są niepoprawne."""
    schema = build_apartments_schema(params)
    try:
        validated = schema.validate(df, lazy=True)
    except SchemaErrors as err:
        logger.error(
            "Walidacja nie przeszła (%s błędów). Przykłady:\n%s",
            len(err.failure_cases),
            err.failure_cases.head(20).to_string(),
        )
        raise
    logger.info("Walidacja OK: %s wierszy", len(validated))
    return validated


def clean_apartments(df: pd.DataFrame, params: dict) -> pd.DataFrame:
    """Czyszczenie danych - odwzorowanie kroków z notebooka EDA."""
    df = df.copy()

    # Krok 1: braki w odległościach -> średnia dla miasta
    dist_cols = params["distance_columns"]
    df[dist_cols] = df[dist_cols].fillna(
        df.groupby(params["group_column"])[dist_cols].transform("mean")
    )

    # Kroki 2-4: proste uzupełnienia
    for col in params["fill_zero_columns"]:
        df[col] = df[col].fillna(0)
    for col in params["fill_no_columns"]:
        df[col] = df[col].fillna("no")

    # Krok 5: usunięcie kolumn z udziałem braków powyżej progu
    column_limit = len(df) * params["max_missing_column_ratio"]
    dropped_columns = df.columns[df.isna().sum() > column_limit].tolist()
    df = df.loc[:, df.isna().sum() <= column_limit]
    logger.info("Usunięte kolumny: %s", dropped_columns)

    # Krok 6: usunięcie wierszy z brakami w kolumnach z dużą liczbą braków
    rows_before = len(df)
    columns_to_clean = df.columns[df.isna().sum() > params["max_missing_rows_count"]]
    df = df.dropna(subset=columns_to_clean)
    logger.info(
        "Usunięte wiersze (braki w %s): %s -> %s",
        list(columns_to_clean),
        rows_before,
        len(df),
    )

    return df


def create_features(df: pd.DataFrame, params: dict) -> pd.DataFrame:
    """Kodowanie cech - odwzorowanie kroków z notebooka EDA."""
    df = df.copy()

    # Krok 7: yes/no -> 1/0
    for col in params["binary_columns"]:
        df[col] = df[col].map({"yes": 1, "no": 0})

    # Krok 8: miesiąc ogłoszenia jako data
    date_col = params["date_column"]
    df[date_col] = pd.to_datetime(df[date_col], format=params["date_format"])

    logger.info("Dane po przetworzeniu: %s", df.shape)
    return df
