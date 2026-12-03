from formatters import table

def test_table_truncation():
    out = table([{"longcolumn": "abcdefgh"}], max_width=5)
    assert out.splitlines() == ["lo...", "-----", "ab..."]
