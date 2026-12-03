import pytest
from workflow import Workflow, StepConfig

def test_dag_order():
    w = Workflow("dag")
    fn = lambda context: None
    w.add_step(StepConfig("child", fn, depends_on=["parent"]))
    w.add_step(StepConfig("parent", fn))
    w.add_step(StepConfig("alpha", fn))
    assert w.get_execution_order() == [["alpha", "parent"], ["child"]]
    assert w.reverse_deps["parent"] == {"child"}
    with pytest.raises(ValueError, match="Duplicate"):
        w.add_step(StepConfig("parent", fn))
