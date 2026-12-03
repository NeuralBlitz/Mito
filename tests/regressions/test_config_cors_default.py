import yaml
from config import APIConfig, DEFAULT_CONFIG
def test_default_api_cors_is_not_wildcard():
    assert APIConfig().cors_origins == []
    assert yaml.safe_load(DEFAULT_CONFIG)["api"]["cors_origins"] == []
