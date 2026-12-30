import pandas as pd
import pytest

from apartment_price_prediction.pipelines.data_processing.nodes import ingest_snapshots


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
