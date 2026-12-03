from pathlib import Path
import yaml
def test_compose_stays_loopback_and_strict():
    path = Path(__file__).resolve().parents[2] / "deploy" / "docker-compose.yml"
    compose = yaml.safe_load(path.read_text(encoding="utf-8"))
    api = compose["services"]["mito-api"]
    assert "MITO_AUTH_MODE=strict" in api["environment"]
    assert all(str(port).startswith("127.0.0.1:") for port in api["ports"])
    assert "privileged" not in api
