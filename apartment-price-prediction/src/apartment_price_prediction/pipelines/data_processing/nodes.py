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
