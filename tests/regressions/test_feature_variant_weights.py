import pytest
from features import FeatureFlagManager
@pytest.mark.parametrize("weights", [{"a": 0}, {"a": -1}, {"a": float("nan")}, {"a": float("inf")}])
def test_invalid_variant_weights_return_default(weights, tmp_path):
    flags = FeatureFlagManager(flags_file=str(tmp_path / "flags.json"))
    flags.create("invalid", default_value="safe", variants=weights)
    assert flags.get_value("invalid", user_id="alice") == "safe"
def test_positive_weights_select_known_variant(tmp_path):
    flags = FeatureFlagManager(flags_file=str(tmp_path / "flags.json"))
    flags.create("valid", default_value="safe", variants={"a": 1, "b": 2})
    assert flags.get_value("valid", user_id="alice") in {"a", "b"}
