from datetime import datetime, timedelta
from unittest.mock import patch
import pytest
from generators import random_date

def test_random_date_bounds():
    start = datetime(2026, 1, 1)
    end = start + timedelta(microseconds=25)
    with patch("generators.random.randint", side_effect=lambda a,b: b):
        assert random_date(start, end) == end
    with pytest.raises(ValueError, match="precede"):
        random_date(end, start)
