import pytest
from config import observability
@pytest.mark.parametrize("rate,period", [(0, 10), (-1, 10), (10, 0), (10, -1)])
def test_invalid_bucket_parameters_fail(rate, period):
    with pytest.raises(ValueError, match="positive"):
        observability.RateLimiter(rate, period)
def test_remaining_refills_without_consuming(monkeypatch):
    tick = [100.0]
    monkeypatch.setattr(observability.time, "time", lambda: tick[0])
    limit = observability.RateLimiter(rate=2, period=10)
    assert limit.allow("alice")
    assert limit.allow("alice")
    assert not limit.allow("alice")
    tick[0] += 5
    assert limit.get_remaining("alice") == 1
    assert limit.get_remaining("alice") == 1
    assert limit.allow("alice")
