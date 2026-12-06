# Exercise 1: TLS certificate expiry checker

**Goal:** rewrite the TLS expiry checker you made with AI in July 2026, this time **by hand**, to production quality.
**Time:** ~2 weeks (8 hrs/week)
**Files:** `src/platform_lab/tls_check.py`, `tests/test_tls_check.py`

## Requirements

1. **Input:**
   - hosts as arguments (`tls-check example.com api.example.com:8443`)
   - or a file (`--file hosts.txt`): one `host[:port]` per line, with blank lines and `#` comments ignored
2. **Options:** `--warn-days` (default 30), `--crit-days` (default 7), `--timeout` (default 5s), `--output text|json`
3. **Output:**
   - text: one aligned line per host
   - json: a list of objects, so other tools (or Prometheus via a textfile exporter) can read it
4. **Exit codes:** `0` all OK · `1` any WARN · `2` any CRIT or ERROR. Monitoring and CI depend on these.
5. **Errors:** one bad host (DNS failure, timeout, refused connection, invalid certificate) must **not** stop the other checks. Report it as `ERROR` with a message.
6. **Logging:** use the `logging` module, not `print`, for diagnostics. Add `-v` for debug output. Results go to stdout and logs to stderr.
7. **Concurrency (stretch goal):** check hosts in parallel with `concurrent.futures.ThreadPoolExecutor`.

## Test checklist (write these yourself)

- [ ] `classify()` at the boundaries (30, 7, 0, negative)
- [ ] `check_host()` turns exceptions into `ERROR` and never raises
- [ ] `days_left` is correct when given a fixed `now`
- [ ] host:port parsing (`example.com` → 443, `example.com:8443` → 8443, bad input → clear error)
- [ ] hosts file parsing (comments, blank lines)
- [ ] exit codes for mixed results
- [ ] JSON output is valid JSON with the expected keys
- [ ] coverage ≥ 80% (`make test` shows it)

**Don't hit the real internet in unit tests.** Use `monkeypatch` to fake `fetch_not_after`. You can test the real network call by hand against `expired.badssl.com` and `google.com`.

## Concepts to learn along the way

- `ssl.create_default_context()`, and why disabling verification is a bad default
- `datetime` with time zones: always use UTC-aware datetimes
- `argparse` subcommands, mutually exclusive groups
- `dataclasses`
- pytest: `parametrize`, `monkeypatch`, `tmp_path`, `capsys`

## Done when

- [ ] `make lint test` passes
- [ ] You can explain every line without notes
- [ ] Claude has reviewed your MR, and you've applied or argued against every comment
- [ ] Merged through a feature branch + MR (practise the Git workflow)

## Notes / what I learned

1. Exact 30 is WARN and 7 is CRIT as `<=` is used for comparison
2. CRIT is checked first otherwise it would have been caught by WARN, because every value ≤ 7 is also ≤ 30. 
   Example: 5
   - If warn is mentioned first then this would return WARN which is wrong
   - If crit is mentioned first then this would return CRIT which is correct
