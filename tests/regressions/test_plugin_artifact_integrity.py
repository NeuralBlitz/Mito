import asyncio
import hashlib
from unittest.mock import patch
import pytest
from plugins import PluginMetadata, PluginRepository

def metadata(data):
    return PluginMetadata("demo", "1", "", "", checksum=hashlib.sha256(data).hexdigest())

def test_cached_artifact_verification(tmp_path):
    repo = PluginRepository(str(tmp_path))
    cached = tmp_path / "demo-1.py"
    cached.write_bytes(b"trusted")
    assert asyncio.run(repo.download_plugin(metadata(b"trusted"))) == cached
    cached.write_bytes(b"tampered")
    with pytest.raises(ValueError, match="checksum mismatch"):
        asyncio.run(repo.download_plugin(metadata(b"trusted")))

def test_missing_digest(tmp_path):
    repo = PluginRepository(str(tmp_path))
    with pytest.raises(ValueError, match="requires a SHA-256"):
        asyncio.run(repo.download_plugin(PluginMetadata("demo", "1", "", "")))

class FakeResponse:
    status = 200
    def __init__(self, data):
        self.data = data
        self.content = self
    async def __aenter__(self):
        return self
    async def __aexit__(self, *args):
        pass
    async def iter_chunked(self, size):
        yield self.data

class FakeSession:
    def __init__(self, data):
        self.data = data
    async def __aenter__(self):
        return self
    async def __aexit__(self, *args):
        pass
    def get(self, url, **kwargs):
        assert kwargs["allow_redirects"] is False
        return FakeResponse(self.data)

def test_download_integrity_and_cleanup(tmp_path):
    repo = PluginRepository(str(tmp_path))
    with patch("plugins.aiohttp.ClientSession", return_value=FakeSession(b"tampered")):
        with pytest.raises(ValueError, match="checksum mismatch"):
            asyncio.run(repo.download_plugin(metadata(b"trusted")))
    assert list(tmp_path.iterdir()) == []
    with patch("plugins.aiohttp.ClientSession", return_value=FakeSession(b"trusted")):
        path = asyncio.run(repo.download_plugin(metadata(b"trusted")))
    assert path.read_bytes() == b"trusted"
    assert list(tmp_path.iterdir()) == [path]
