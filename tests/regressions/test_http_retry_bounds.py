import pytest
from httpclient import HTTPClient

def test_retry_bounds():
    for kwargs in ({"max_retries": -1}, {"timeout": 0}, {"timeout": float("nan")}, {"retry_delay": -1}):
        with pytest.raises(ValueError):
            HTTPClient(**kwargs)
    assert HTTPClient(max_retries=0).max_retries == 0
