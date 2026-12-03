"""Static Tauri v2 integration contracts; compiled validation is a separate CI job."""
import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT / "desktop" / "src-tauri"


def test_native_tauri2_configuration_contract():
    cfg = json.loads((NATIVE / "tauri.conf.json").read_text(encoding="utf-8"))
    pkg = tomllib.loads((NATIVE / "Cargo.toml").read_text(encoding="utf-8"))
    assert cfg["identifier"] == "com.mito.ai"
    assert cfg["version"] == pkg["package"]["version"]
    assert cfg["build"]["frontendDist"] == "../dist"
    assert cfg["build"]["devUrl"] == "http://localhost:5173"
    assert not cfg["bundle"]["active"], "Release packaging must be enabled deliberately"
    assert pkg["dependencies"]["tauri"]["version"].startswith("2")
    assert pkg["build-dependencies"]["tauri-build"]["version"].startswith("2")
    assert pkg["lib"]["name"] == "mito_desktop_lib"
    assert not (ROOT / "desktop" / "tauri.conf.json").exists(), "Legacy v1 config is still present"


def test_main_is_rust_and_invokes_library():
    main = (NATIVE / "src" / "main.rs").read_text(encoding="utf-8")
    source = (NATIVE / "src" / "lib.rs").read_text(encoding="utf-8")
    assert "mito_desktop_lib::run();" in main
    assert "#include" not in main
    assert "pub fn run()" in source
    assert "tauri::generate_context!()" in source
    assert 'Command::new("./mito")' not in source
    assert "Native command execution is not implemented yet" in source
    assert "External Mito CLI execution is disabled" in source


def test_only_minimal_core_permissions():
    cfg = json.loads((NATIVE / "capabilities" / "main.json").read_text(encoding="utf-8"))
    assert cfg["identifier"] == "main"
    assert cfg["windows"] == ["main"]
    assert cfg["permissions"] == ["core:default"]
