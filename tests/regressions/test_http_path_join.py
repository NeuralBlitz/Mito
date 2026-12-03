from unittest.mock import MagicMock
from httpclient import HTTPClient

def test_relative_path():
    client = HTTPClient("https://example.com/api/")
    client._session = MagicMock()
    client.get("items")
    assert client._session.request.call_args.args[:2] == ("GET", "https://example.com/api/items")
    client.get("/items")
    assert client._session.request.call_args.args[:2] == ("GET", "https://example.com/api/items")
