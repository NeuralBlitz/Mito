"""Guard the two independently installed Python requirements profiles.

This catches duplicated names introduced by parallel dependency-update PRs and
ensures the API smoke image never lags behind full-image dependency minimums.
"""
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name


ROOT = Path(__file__).resolve().parents[1]


def _read_requirements(path: Path):
    requirements = {}
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.split(" #", 1)[0].strip()
        if not line or line.startswith("#"):
            continue
        requirement = Requirement(line)
        package = canonicalize_name(requirement.name)
        assert package not in requirements, (
            f"{path.name}:{number}: duplicate direct requirement for {package}"
        )
        requirements[package] = requirement
    return requirements


@pytest.mark.parametrize("name", ["requirements.txt", "requirements-api.txt"])
def test_direct_requirements_are_unique(name):
    assert _read_requirements(ROOT / name)


def test_api_profile_tracks_full_profile_versions_and_extras():
    full = _read_requirements(ROOT / "requirements.txt")
    api = _read_requirements(ROOT / "requirements-api.txt")
    assert api.keys() <= full.keys(), "The API smoke profile contains an untracked dependency"
    for name, smaller in api.items():
        production = full[name]
        assert smaller.specifier == production.specifier, (
            f"{name}: API profile version constraints differ from full runtime"
        )
        assert smaller.extras == production.extras, (
            f"{name}: API profile extras differ from full runtime"
        )
        assert smaller.marker == production.marker and smaller.url == production.url, (
            f"{name}: API profile markers or direct references differ"
        )


def test_duplicate_detection(tmp_path):
    path = tmp_path / "duplicate-requirements.txt"
    path.write_text("pydantic>=2.0\npydantic>=2.14\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="duplicate direct requirement"):
        _read_requirements(path)
