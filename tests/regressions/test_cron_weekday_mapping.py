from datetime import datetime
from scheduler import CronExpression
def test_cron_sunday_zero_and_monday_one():
    sunday = datetime(2026, 12, 6, 12, 0)
    monday = datetime(2026, 12, 7, 12, 0)
    assert CronExpression.parse("* * * * 0").matches(sunday)
    assert not CronExpression.parse("* * * * 0").matches(monday)
    assert CronExpression.parse("* * * * 1").matches(monday)
