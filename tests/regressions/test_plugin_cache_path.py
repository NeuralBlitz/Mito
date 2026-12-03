import asyncio
import pytest
from plugins import PluginMetadata, PluginRepository

def test_cache_path_rejection(tmp_path):
    repo = PluginRepository(str(tmp_path))
    for name, version in (("../escape", "1"), ("valid", "../../escape"), ("/absolute", "1")):
        with pytest.raises(ValueError):
            asyncio.run(repo.download_plugin(PluginMetadata(name, version, "", "")))
    target = tmp_path / "valid-1.py"
    target.symlink_to(tmp_path / "outside")
    with pytest.raises(ValueError):
        asyncio.run(repo.download_plugin(PluginMetadata("valid", "1", "", "")))
