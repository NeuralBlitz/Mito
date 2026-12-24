from unittest.mock import MagicMock
import pytest
from httpclient import HTTPClient

def test_download_single_request_and_failure_cleanup(tmp_path):
    client = HTTPClient("https://example.com")
    session = MagicMock()
    response = session.get.return_value.__enter__.return_value
    response.iter_content.return_value = [b"new"]
    client._session = session
    path = tmp_path / "file"
    path.write_bytes(b"old")
    assert client.download("file", str(path)) == str(path)
    session.get.assert_called_once_with("https://example.com/file", stream=True, timeout=30)
    assert path.read_bytes() == b"new"
    def broken(**kwargs):
        yield b"partial"
        raise OSError("broken stream")
    response.iter_content.side_effect = broken
    with pytest.raises(OSError):
        client.download("/file", str(path))
    assert path.read_bytes() == b"new"
    assert list(tmp_path.iterdir()) == [path]
