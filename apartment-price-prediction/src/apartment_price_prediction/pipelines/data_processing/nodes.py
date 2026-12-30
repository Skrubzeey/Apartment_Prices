import logging
import re
from collections.abc import Callable

import pandas as pd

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
