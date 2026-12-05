from strings import template, interpolate

def test_single_pass_template():
    assert template("{{a}} {{b}}", {"a": "{{b}}", "b": "done"}) == "{{b}} done"
    assert interpolate("{a} {b}", a="{b}", b="done") == "{b} done"
    assert template("{{unknown}}", {}) == "{{unknown}}"
    assert template("[x]", {"x": r"\1"}, "[", "]") == r"\1"
