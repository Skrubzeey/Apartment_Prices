"""
This is a boilerplate pipeline 'data_processing'
generated using Kedro 1.7.0
"""

from kedro.pipeline import Pipeline, node

from .nodes import (
    clean_apartments,
    create_features,
    ingest_snapshots,
    validate_apartments,
)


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
            node(
                func=clean_apartments,
                inputs=["apartments_validated", "params:cleaning"],
                outputs="apartments_clean",
                name="clean_apartments_node",
            ),
            node(
                func=create_features,
                inputs=["apartments_clean", "params:features"],
                outputs="apartments_features",
                name="create_features_node",
            ),
        ]
    )
