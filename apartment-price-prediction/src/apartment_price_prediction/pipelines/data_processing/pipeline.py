from kedro.pipeline import Pipeline, node

from .nodes import ingest_snapshots, validate_apartments


def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline(
        [
            node(
                func=ingest_snapshots,
                inputs="raw_snapshots",
                outputs="apartments_ingested",
                name="ingest_snapshots_node",
            ),
            node(
                func=validate_apartments,
                inputs=["apartments_ingested", "params:validation"],
                outputs="apartments_validated",
                name="validate_apartments_node",
            ),
        ]
    )
