from formatters import diff_table

def test_missing_sentinel():
    assert "✓" in diff_table({}, {"x": "(missing)"})
    assert "✓" not in diff_table({"x": "(missing)"}, {"x": "(missing)"})
