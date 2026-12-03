import pytest
from formatters import progress_bar

def test_progress_bounds():
    assert progress_bar(20, 10, 4, "#", "-").startswith("[####] 100.0%")
    assert progress_bar(-1, 10, 4, "#", "-").startswith("[----] 0.0%")
    with pytest.raises(ValueError):
        progress_bar(1, -1)
