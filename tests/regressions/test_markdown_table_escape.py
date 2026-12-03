from formatters import markdown_table

def test_markdown_table_escaping():
    out = markdown_table([{"a|b": "x|y\nz"}])
    assert out.splitlines() == [r"| a\|b |", "| --- |", r"| x\|y<br>z |"]
