import pytest
from serializers import save_json, load_json

def test_atomic_json(tmp_path):
    path = tmp_path / "data.json"
    save_json({"original": 1}, str(path))
    cycle = []
    cycle.append(cycle)
    with pytest.raises(ValueError):
        save_json(cycle, str(path))
    assert load_json(str(path)) == {"original": 1}
    assert list(tmp_path.iterdir()) == [path]
