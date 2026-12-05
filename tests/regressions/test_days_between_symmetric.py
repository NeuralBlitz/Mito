from datetime import datetime, timedelta
from datetime_utils import days_between

def test_symmetric_days():
    start = datetime(2026, 1, 1)
    end = start + timedelta(hours=23)
    assert days_between(start, end) == days_between(end, start) == 0
    end += timedelta(hours=2)
    assert days_between(start, end) == days_between(end, start) == 1
