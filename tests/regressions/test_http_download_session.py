from unittest.mock import MagicMock
from httpclient import HTTPClient

def test_download_session(tmp_path):
    client = HTTPClient("https://example.com")
    client._session = MagicMock()
    context = client._session.get.return_value
    context.__enter__.return_value.iter_content.return_value = [b"abc"]
    target = tmp_path / "file"
    assert client.download("/file", str(target)) == str(target)
    assert target.read_bytes() == b"abc"
    client._session.get.assert_called_once_with("https://example.com/file", stream=True, timeout=30)
    context.__exit__.assert_called_once()
