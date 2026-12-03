import pytest
from scheduler import CronExpression
@pytest.mark.parametrize("spec", ["*/0", "*/-1", "3/0"])
def test_cron_step_must_be_positive(spec):
    with pytest.raises(ValueError, match="cron step must be positive"):
        CronExpression()._match_field(10, spec)
def test_valid_step_unchanged():
    assert CronExpression()._match_field(10, "*/5")
