import pytest
from config.observability import RequestLogger
def test_stats_counts_and_durations():
    logger = RequestLogger()
    logger.log("GET", "/", 200, 0.2)
    logger.log("POST", "/miss", 404, 0.4)
    stats = logger.get_stats()
    assert stats["total"] == 2
    assert stats["avg_duration"] == pytest.approx(0.3)
    assert stats["by_status"] == {200: 1, 404: 1}
    assert stats["by_method"] == {"GET": 1, "POST": 1}
    assert logger.get_recent(0) == []
    assert len(logger.get_recent(1)) == 1
def test_empty_stats_are_consistent():
    assert RequestLogger().get_stats() == {"total": 0, "avg_duration": 0.0, "by_status": {}, "by_method": {}}
