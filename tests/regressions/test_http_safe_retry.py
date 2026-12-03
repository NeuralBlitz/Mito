from unittest.mock import Mock
import pytest
import requests
from httpclient import HTTPClient

def test_post_not_replayed():
    client = HTTPClient(max_retries=3, retry_delay=0)
    client._session = Mock()
    client._session.request.side_effect = requests.exceptions.ConnectionError("failed")
    with pytest.raises(requests.exceptions.ConnectionError):
        client.post("/write", json_data={"x": 1})
    assert client._session.request.call_count == 1

def test_get_retries():
    client = HTTPClient(max_retries=2, retry_delay=0)
    client._session = Mock()
    client._session.request.side_effect = requests.exceptions.ConnectionError("failed")
    with pytest.raises(requests.exceptions.ConnectionError):
        client.get("/read")
    assert client._session.request.call_count == 3
