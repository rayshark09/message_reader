
import importlib

import pytest

GRAPH_MODULE = "agent.workflow.graph"


@pytest.fixture
def graph_module():
    return importlib.import_module(GRAPH_MODULE)


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "integration: LangGraph réel + vrais Nodes, seules les I/O (MCP, LLM, tri) sont simulées",
    )