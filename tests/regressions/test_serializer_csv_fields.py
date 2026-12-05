from serializers import to_csv, from_csv, save_csv, load_csv

def test_heterogeneous_csv(tmp_path):
    rows = [{"a": 1}, {"b": 2}]
    expected = [{"a": "1", "b": ""}, {"a": "", "b": "2"}]
    assert from_csv(to_csv(rows)) == expected
    path = tmp_path / "data.csv"
    save_csv(rows, str(path))
    assert load_csv(str(path)) == expected
