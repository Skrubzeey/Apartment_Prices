"""
This is a boilerplate pipeline 'data_processing'
generated using Kedro 1.7.0
"""

from kedro.pipeline import node, Pipeline  # noqa


from .nodes import ingest_snapshots


def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline(
        [
            node(
                func=ingest_snapshots,
                inputs="raw_snapshots",
                outputs="apartments_ingested",
                name="ingest_snapshots_node",
            ),
        ]
    )
