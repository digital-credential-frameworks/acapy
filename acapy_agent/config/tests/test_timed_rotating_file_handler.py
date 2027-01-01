import logging
from datetime import datetime, timedelta
from unittest import mock

import pytest

from ..logging import timed_rotating_file_multi_process_handler as test_module
from ..logging.timed_rotating_file_multi_process_handler import (
    TimedRotatingFileMultiProcessHandler,
)

NOW = datetime(2027, 1, 6, 15, 30)  # a Wednesday


@pytest.fixture
def clock():
    """Fixed time, which the tests can change."""
    with (
        mock.patch.object(test_module, "datetime") as mock_datetime,
        mock.patch.object(test_module.mod_time, "time") as mock_time,
    ):

        def _set(now: datetime):
            mock_datetime.now.return_value = now
            mock_time.return_value = now.timestamp()

        _set(NOW)
        yield _set


@pytest.fixture
def make_handler(clock, tmp_path):
    """Create handlers for the same log file and close them after the test."""
    handlers = []

    def _make(**kwargs):
        handlers.append(
            TimedRotatingFileMultiProcessHandler(tmp_path / "acapy.log", **kwargs)
        )
        return handlers[-1]

    yield _make
    for handler in handlers:
        handler.close()


@pytest.mark.parametrize(
    "when, interval, expected",
    [
        ("h", 1, datetime(2027, 1, 6, 16)),
        ("d", 1, datetime(2027, 1, 7)),
        ("d", 7, datetime(2027, 1, 13)),
        ("d", 60, datetime(2027, 3, 7)),
        ("w1", 1, datetime(2027, 1, 12)),
        ("w2", 1, datetime(2027, 1, 13)),
        ("w3", 1, datetime(2027, 1, 7)),
        ("w2", 2, datetime(2027, 1, 20)),
        ("w3", 2, datetime(2027, 1, 14)),
    ],
)
def test_next_rollover_time(make_handler, when, interval, expected):
    handler = make_handler(when=when, interval=interval)

    assert datetime.fromtimestamp(handler.next_rollover_time) == expected


def test_daily_rollover(make_handler, clock, tmp_path):
    handler = make_handler(when="d", interval=1, backupCount=1)
    for day in range(3):
        clock(NOW + timedelta(days=day))
        handler.emit(logging.makeLogRecord({"msg": f"day {day}"}))

    assert (tmp_path / "acapy.log").read_text() == "day 2\n"
    backups = [path.name for path in tmp_path.glob("acapy.log.*")]
    assert backups == ["acapy.log.2027-01-07"]


def test_lock_file_time(make_handler, clock, tmp_path):
    first = make_handler(when="d", interval=7)
    clock(NOW + timedelta(days=2))

    # a restart keeps the time of the lock file
    second = make_handler(when="d", interval=7)
    assert second.next_rollover_time == first.next_rollover_time

    # unless it is later than the interval allows
    (tmp_path / "acapy.lock").write_text(str(int(datetime(3682, 1, 1).timestamp())))
    third = make_handler(when="d", interval=7)
    assert datetime.fromtimestamp(third.next_rollover_time) == datetime(2027, 1, 15)
    assert third.get_next_rollover_time() == third.next_rollover_time
