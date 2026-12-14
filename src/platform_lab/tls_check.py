"""TLS certificate expiry checker.

Exercise brief: docs/phase-1/01-tls-checker.md

Write every function body yourself. The signatures below are a *suggested* design;
change them if you have a reason (and write that reason down in the brief's notes).
"""

from __future__ import annotations

import socket
import ssl
from dataclasses import dataclass
from datetime import UTC, datetime


@dataclass
class CertResult:
    host: str
    port: int
    not_after: datetime | None  # None if the check failed
    days_left: int | None
    status: str  # "OK" | "WARN" | "CRIT" | "ERROR"
    error: str | None = None


def fetch_not_after(host: str, port: int = 443, timeout: float = 10.0) -> datetime:
    """Connect to host:port over TLS and return the certificate's expiry (UTC).

    Hints: the `ssl` and `socket` modules; ssl.create_default_context();
    getpeercert(); ssl.cert_time_to_seconds().
    """
    context = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=timeout) as sock:
        with context.wrap_socket(sock, server_hostname=host) as tls_sock:
            cert = tls_sock.getpeercert()
    seconds = ssl.cert_time_to_seconds(cert["notAfter"])
    return datetime.fromtimestamp(seconds, tz=UTC)


def classify(days_left: int, warn_days: int = 30, crit_days: int = 7) -> str:
    """Return "OK", "WARN" or "CRIT" for a given number of days left."""

    if days_left <= crit_days:
        return "CRIT"
    if days_left <= warn_days:
        return "WARN"

    return "OK"


def check_host(host: str, port: int, now: datetime, warn_days: int, crit_days: int) -> CertResult:
    """Run one check and never raise: turn failures into status="ERROR"."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI entry point. Returns the process exit code.

    Exit codes: 0 = all OK, 1 = any WARN, 2 = any CRIT or ERROR.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
