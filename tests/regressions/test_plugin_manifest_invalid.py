from plugins import PluginRepository

def test_corrupt_manifest(tmp_path):
    repo = PluginRepository(str(tmp_path))
    manifest = tmp_path / "manifest.json"
    for payload in ("{", "[]", '{"plugins":[{}]}'):
        manifest.write_text(payload)
        assert repo._get_local_manifest() == []
    manifest.write_text('{"plugins":[{"name":"demo","version":"1","description":"","author":""}]}')
    assert repo._get_local_manifest()[0].name == "demo"
