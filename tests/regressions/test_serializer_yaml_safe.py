import pytest
import yaml
from serializers import to_yaml, from_yaml

def test_safe_yaml():
    assert from_yaml(to_yaml({"a": [1, "é"]})) == {"a": [1, "é"]}
    with pytest.raises(yaml.representer.RepresenterError):
        to_yaml(object())
