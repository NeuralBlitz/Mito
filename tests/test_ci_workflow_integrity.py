"""Reject GitHub workflow YAML with duplicated keys at any nesting depth.

PyYAML normally accepts duplicate mapping keys and silently keeps one value,
which can hide test steps during conflict resolution.
"""
from pathlib import Path

import pytest
import yaml


WORKFLOWS = Path(__file__).resolve().parents[1] / ".github" / "workflows"


def _check_unique_mapping_keys(node, path="root"):
    if isinstance(node, yaml.MappingNode):
        seen = set()
        for key, value in node.value:
            assert isinstance(key, yaml.ScalarNode), f"{path}: non-scalar mapping key"
            assert key.value not in seen, f"{path}: duplicate YAML key: {key.value}"
            seen.add(key.value)
            _check_unique_mapping_keys(value, f"{path}.{key.value}")
    elif isinstance(node, yaml.SequenceNode):
        for index, entry in enumerate(node.value):
            _check_unique_mapping_keys(entry, f"{path}[{index}]")


def test_all_github_workflows_have_unique_yaml_keys():
    files = sorted([*WORKFLOWS.glob("*.yaml"), *WORKFLOWS.glob("*.yml")])
    assert files, "No GitHub Actions workflows found"
    for workflow in files:
        node = yaml.compose(workflow.read_text(encoding="utf-8"))
        assert node is not None, f"Empty GitHub Actions workflow: {workflow}"
        _check_unique_mapping_keys(node, str(workflow))


def test_duplicate_step_key_is_rejected():
    invalid = yaml.compose(
        "jobs:\n"
        "  example:\n"
        "    steps:\n"
        "      - run: echo first\n"
        "        run: echo second\n"
    )
    with pytest.raises(AssertionError, match="duplicate YAML key: run"):
        _check_unique_mapping_keys(invalid)
