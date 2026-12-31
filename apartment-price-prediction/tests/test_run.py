"""
This module contains example tests for a Kedro project.
Tests should be placed in ``src/tests``, in modules that mirror your
project's structure, and in files named test_*.py.
"""

from pathlib import Path

from kedro.framework.project import pipelines
from kedro.framework.startup import bootstrap_project

# The tests below are here for the demonstration purpose
# and should be replaced with the ones testing the project
# functionality


class TestKedroRun:
    def test_kedro_run_no_pipeline(self):
        # This example test expects a pipeline run failure, since
        # the default project template contains no pipelines.
        bootstrap_project(Path.cwd())

        assert "data_processing" in pipelines
        assert "data_science" in pipelines
        assert "__default__" in pipelines
