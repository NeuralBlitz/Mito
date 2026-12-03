from features import FeatureFlagManager
def test_zero_percent_never_enables_feature(tmp_path):
    flags = FeatureFlagManager(flags_file=str(tmp_path / "flags.json"))
    flags.create("off", rollout_percentage=0)
    assert not flags.is_enabled("off")
    assert not flags.is_enabled("off", user_id="alice")
def test_partial_rollout_denies_anonymous_user(tmp_path):
    flags = FeatureFlagManager(flags_file=str(tmp_path / "flags.json"))
    flags.create("limited", rollout_percentage=50)
    assert not flags.is_enabled("limited")
def test_allowlist_requires_identity(tmp_path):
    flags = FeatureFlagManager(flags_file=str(tmp_path / "flags.json"))
    flags.create("restricted", allowed_users={"alice"})
    assert not flags.is_enabled("restricted")
    assert flags.is_enabled("restricted", user_id="alice")
    assert not flags.is_enabled("restricted", user_id="bob")
