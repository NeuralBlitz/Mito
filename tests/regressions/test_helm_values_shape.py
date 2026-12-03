from pathlib import Path
import yaml
def test_values_file_uses_helm_root_settings():
    chart = Path(__file__).resolve().parents[2] / "deploy" / "helm" / "mito"
    values = yaml.safe_load((chart / "values.yaml").read_text(encoding="utf-8"))
    metadata = yaml.safe_load((chart / "Chart.yaml").read_text(encoding="utf-8"))
    assert metadata["apiVersion"] == "v2"
    assert "values" not in values
    assert "apiVersion" not in values
    assert values["image"]["repository"]
    assert values["resources"]["limits"]["memory"]
    assert values["replicaCount"] >= 1
