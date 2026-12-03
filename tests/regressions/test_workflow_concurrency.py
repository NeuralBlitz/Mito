"""Cancel obsolete pull request CI jobs, but never cancel sequential main builds."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2] / ".github" / "workflows"
def test_workflows_cancel_only_superseded_pr_runs():
    for name in ("ci.yml", "workflow-lint.yml"):
        definition = yaml.safe_load((ROOT / name).read_text(encoding="utf-8"))
        policy = definition["concurrency"]
        assert "github.workflow" in policy["group"]
        assert "github.ref" in policy["group"]
        assert policy["cancel-in-progress"] == "$" + "{{ github.event_name == 'pull_request' }}"
