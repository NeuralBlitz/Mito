"""Check Mito's npm lock metadata without installing dependencies.

JSON normally accepts duplicate object keys and silently keeps the last value.
That can hide an inconsistent dependency declaration from reviewers.
"""

import json
from pathlib import Path

import pytest

REPOSITORY = Path(__file__).resolve().parents[1]


def _unique_object_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _load_json_strict(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object_pairs)


@pytest.mark.parametrize("directory", [REPOSITORY, REPOSITORY / "desktop"], ids=["root", "desktop"])
def test_npm_lock_metadata_matches_manifest(directory):
    manifest = _load_json_strict(directory / "package.json")
    lock = _load_json_strict(directory / "package-lock.json")
    root = lock["packages"][""]

    assert lock["lockfileVersion"] == 3
    assert lock["name"] == manifest["name"] == root["name"]
    if "version" in manifest:
        assert lock["version"] == manifest["version"] == root["version"]
    for field in ("dependencies", "devDependencies", "optionalDependencies"):
        assert root.get(field, {}) == manifest.get(field, {}), f"{directory}: stale {field}"


def test_canonical_npm_lockfiles_only():
    """Do not accidentally revive contradictory root-level lockfiles."""
    for name in ("bun.lock", "bun.lockb", "pnpm-lock.yaml", "yarn.lock"):
        assert not (REPOSITORY / name).exists(), f"Unexpected root lockfile: {name}"


def test_manifest_parsers_reject_duplicate_keys(tmp_path):
    duplicate = tmp_path / "invalid.json"
    duplicate.write_text('{"dependencies":{"x":"1","x":"2"}}', encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate JSON object key"):
        _load_json_strict(duplicate)
