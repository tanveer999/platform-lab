"""Tests for platform_lab.tls_check.

One example test is given to show the pattern. Write the rest yourself
(see the test checklist in docs/phase-1/01-tls-checker.md).
"""

import socket
import ssl
from datetime import UTC, datetime, timedelta

import pytest

from platform_lab import tls_check
from platform_lab.tls_check import classify

NOW = datetime(2027, 1, 1, tzinfo=UTC)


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


def fake_fetch_returning(expiry):
    """Build a stand-in for fetch_not_after that returns `expiry` without touching the network."""

    def fake(host, port, timeout=10.0):
        return expiry

    return fake


def fake_fetch_raising(exc):
    """Build a stand-in for fetch_not_after that raises `exc`."""

    def fake(host, port, timeout=10.0):
        raise exc

    return fake


@pytest.mark.parametrize(
    ("remaining", "expected_days", "expected_status"),
    [
        (timedelta(days=90), 90, "OK"),
        (timedelta(days=31), 31, "OK"),
        (timedelta(days=30), 30, "WARN"),
        (timedelta(days=8), 8, "WARN"),
        (timedelta(days=7), 7, "CRIT"),
        (timedelta(days=7, hours=23), 7, "CRIT"),  # partial days round down
        (timedelta(hours=1), 0, "CRIT"),
    ],
)
def test_check_host_success(monkeypatch, remaining, expected_days, expected_status):
    expiry = NOW + remaining
    monkeypatch.setattr(tls_check, "fetch_not_after", fake_fetch_returning(expiry))

    result = tls_check.check_host("example.com", 443, NOW, warn_days=30, crit_days=7)

    assert result.host == "example.com"
    assert result.port == 443
    assert result.not_after == expiry
    assert result.days_left == expected_days
    assert result.status == expected_status
    assert result.error is None


@pytest.mark.parametrize(
    ("exc", "expected_type"),
    [
        (socket.gaierror(-2, "Name or service not known"), "gaierror"),
        (ConnectionRefusedError(111, "Connection refused"), "ConnectionRefusedError"),
        (TimeoutError("timed out"), "TimeoutError"),
        (ssl.SSLCertVerificationError(1, "certificate has expired"), "SSLCertVerificationError"),
    ],
)
def test_check_host_error(monkeypatch, exc, expected_type):
    monkeypatch.setattr(tls_check, "fetch_not_after", fake_fetch_raising(exc))

    result = tls_check.check_host("bad.example", 443, NOW, warn_days=30, crit_days=7)

    assert result.status == "ERROR"
    assert isinstance(result.error, str)
    assert result.error.startswith(f"{expected_type}: ")
    assert result.not_after is None
    assert result.days_left is None


def test_check_host_uses_given_thresholds(monkeypatch):
    monkeypatch.setattr(
        tls_check, "fetch_not_after", fake_fetch_returning(NOW + timedelta(days=50))
    )

    result = tls_check.check_host("example.com", 443, NOW, warn_days=60, crit_days=14)

    assert result.status == "WARN"


# TODO: test main() exit codes: 0 all OK, 1 any WARN, 2 any CRIT/ERROR.
# TODO: test main() reads hosts from a file (use pytest's tmp_path fixture).
