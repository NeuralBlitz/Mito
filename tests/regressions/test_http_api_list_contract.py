from unittest.mock import Mock
import pytest
from httpclient import APIClient

def test_collection_contract():
    client = APIClient("https://example.com")
    client.client = Mock()
    response = client.client.get.return_value
    for invalid in (None, {"data": None}, {"data": "bad"}, "bad"):
        response.body = invalid
        with pytest.raises(ValueError):
            client.list("items")
    response.body = {"data": [{"id": 1}]}
    assert client.list("items") == [{"id": 1}]
