import pytest
from middleware import RateLimitMiddleware

def test_rate_config():
    for kwargs in ({"rate": 0}, {"rate": True}, {"period": 0}, {"period": float("nan")}):
        with pytest.raises(ValueError):
            RateLimitMiddleware(**kwargs)
