from pathlib import Path
import yaml
def test_kubernetes_probes_use_existing_public_root_route():
    path = Path(__file__).resolve().parents[2] / "deploy" / "k8s" / "deployment.yaml"
    items = list(yaml.safe_load_all(path.read_text(encoding="utf-8")))
    deployment = next(obj for obj in items if obj["kind"] == "Deployment")
    container = deployment["spec"]["template"]["spec"]["containers"][0]
    for name in ("livenessProbe", "readinessProbe"):
        assert container[name]["httpGet"] == {"path": "/", "port": 8000}
    assert next(obj for obj in items if obj["kind"] == "Service")
