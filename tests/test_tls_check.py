"""Tests for platform_lab.tls_check.

One example test is given to show the pattern. Write the rest yourself
(see the test checklist in docs/phase-1/01-tls-checker.md).
"""

import pytest

from platform_lab.tls_check import classify


@pytest.mark.parametrize(
    ("days_left", "expected"),
    [
        (90, "OK"),
        (31, "OK"),
        (30, "WARN"),  # boundary: 30 is WARN
        (8, "WARN"),
        (7, "CRIT"),
        (0, "CRIT"),
        (-1, "CRIT"),  # already expired
    ],
)
def test_classify(days_left, expected):
    assert classify(days_left, warn_days=30, crit_days=7) == expected


# TODO: test check_host() returns status="ERROR" (and does not raise) when the connection fails.
#       Hint: monkeypatch fetch_not_after to raise, e.g. ConnectionRefusedError.
# TODO: test days_left is computed correctly. Pass a fixed `now` so the test is deterministic.
# TODO: test main() exit codes: 0 all OK, 1 any WARN, 2 any CRIT/ERROR.
# TODO: test main() reads hosts from a file (use pytest's tmp_path fixture).
