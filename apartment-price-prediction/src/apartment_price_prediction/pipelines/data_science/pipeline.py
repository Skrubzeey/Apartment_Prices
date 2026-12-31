"""
This is a boilerplate pipeline 'data_science'
generated using Kedro 1.7.0
"""

from kedro.pipeline import Pipeline, node

from .nodes import cross_validate_baseline, split_by_time, train_and_compare_models


def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline(
        [
            node(
                func=split_by_time,
                inputs=["apartments_features", "params:split"],
                outputs=["train_set", "val_set", "test_set"],
                name="split_by_time_node",
            ),
            node(
                func=cross_validate_baseline,
                inputs=["train_set", "params:split"],
                outputs="baseline_cv_metrics",
                name="cross_validate_baseline_node",
            ),
            node(
                func=train_and_compare_models,
                inputs=["train_set", "val_set", "params:split", "params:models"],
                outputs=["best_model", "model_comparison"],
                name="train_and_compare_models_node",
            ),
        ]
    )
