from converters import json_to_csv, csv_to_json

def test_csv_fields():
    assert csv_to_json(json_to_csv([{"a": 1}, {"b": 2}])) == [{"a": "1", "b": ""}, {"a": "", "b": "2"}]
