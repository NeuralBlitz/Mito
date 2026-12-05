from datetime import datetime, timedelta, timezone
import pytest
from datetime_utils import relative_time

def test_relative_aware():
    current = datetime.now(timezone.utc)
    assert relative_time(current - timedelta(minutes=5)) == "5 minutes ago"
    with pytest.raises(ValueError, match="naive"):
        relative_time(current, datetime(2026, 1, 1))
