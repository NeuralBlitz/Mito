from unittest.mock import Mock, patch
from httpclient import HTTPClient

def test_final_url_and_elapsed():
    client = HTTPClient("https://example.com")
    client._session = Mock()
    response = client._session.request.return_value
    response.status_code = 200
    response.headers = {}
    response.text = "{}"
    response.url = "https://example.com/final"
    response.ok = True
    with patch("httpclient.time.monotonic", side_effect=[10, 11]):
        result = client.get("/initial")
    assert result.url == response.url
    assert result.elapsed == 1
