import pytest
from data.store import SQLiteStore
def test_search_scopes_to_requested_json_field(tmp_path):
    db = SQLiteStore(str(tmp_path / "records.db"))
    try:
        db.insert({"name": "Alpha", "notes": "Bravo"})
        assert db.search("name", "Alpha")
        assert db.search("notes", "Bravo")
        assert not db.search("name", "Bravo")
        with pytest.raises(ValueError, match="identifier"):
            db.search("name') OR 1=1 --", "Alpha")
    finally:
        db.close()
