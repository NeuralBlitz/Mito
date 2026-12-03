from datetime import datetime
import pytest
from datetime_utils import date_range

def test_range_bounds():
    start = datetime(2026, 1, 1)
    end = datetime(2026, 1, 3)
    assert len(date_range(start, end)) == 3
    for step in (0, -1, True, 0.5):
        with pytest.raises(ValueError):
            date_range(start, end, step)
