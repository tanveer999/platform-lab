# P7: `tail -f` with a regex filter

**Goal:** build `tail -f file | grep -E pattern` in Python, and understand what Fluent Bit's `tail` input does for
you: follow a growing file, deal with half-written lines, and survive log rotation.
**Do after:** any week (it doesn't depend on a LeetCode pattern) · **Time:** ~4 hrs
**Files:** `practice/p7_tail/tail.py`, `practice/p7_tail/test_tail.py`

## Problem

```python
def follow(
    path: str | Path,
    pattern: str | None = None,
    *,
    from_start: bool = False,
    poll_interval: float = 0.5,
    sleep: Callable[[float], None] = time.sleep,
    max_polls: int | None = None,
) -> Iterator[str]:
    """Yield complete lines (without the trailing newline) appended to `path`
    that match `pattern` (re.search). With pattern=None, yield every line."""
```

CLI: `tail.py /var/log/app.log --grep 'ERROR|\b5\d\d\b' [--from-start]`, which runs until Ctrl-C and exits cleanly on
`KeyboardInterrupt` (exit `0`, no traceback).

## Requirements

1. By default start at the **end** of the file, so only new lines are shown. Use `--from-start` to read the existing content first.
2. When there's no new data, call `sleep(poll_interval)` and try again. Stop after `max_polls` empty polls if it's set (tests
   need this; the CLI leaves it as `None`).
3. **Partial lines:** if the writer has written `"partial ERR"` without a newline yet, don't yield it. Buffer it and
   join it with what comes next.
4. It's a **generator**: lines come out as they arrive, and memory doesn't grow with the file size.
5. Compile the regex once. An invalid regex → a clear error and exit `2` (not a traceback).

## Example

Pattern `ERROR`, not from the start. The file starts as `"boot ok\n"`.

| Step | Writer appends | `follow` yields |
|---|---|---|
| 1 | `"INFO request ok\n"` | (nothing, no match) |
| 2 | `"ERROR db timeout\n"` | `"ERROR db timeout"` |
| 3 | `"partial ERR"` (no newline) | (nothing yet, still a partial line) |
| 4 | `"OR done\n"` | `"partial ERROR done"` |

`"boot ok"` is never yielded, because it was already there before `follow` started.

## Testing without real waiting

The trick: make the injected `sleep` **do the writing**. Each time `follow` would sleep, your fake `sleep` appends the
next chunk to the file in `tmp_path`. Then collect results with `list(follow(..., max_polls=N))`. The test runs in
milliseconds and needs no threads.

## Test checklist

- [ ] Existing content is skipped by default and yielded with `from_start=True`
- [ ] Only matching lines are yielded; `pattern=None` yields all of them
- [ ] The partial-line example above
- [ ] `max_polls` stops the generator
- [ ] An invalid regex → `re.error` is handled in the CLI → exit `2`
- [ ] The tests take < 1 s (nothing really sleeps)

## Concepts

- Generators and `yield`, and why they suit infinite streams
- `f.seek(0, os.SEEK_END)`, `f.tell()`, `f.readline()` returning `""` at EOF vs `"\n"` for an empty line
- `re.compile`, `re.search` vs `re.match`
- Log rotation: rename+create (`logrotate` default) vs `copytruncate`

## Interview follow-ups

- "logrotate just ran. What does your tool do?" (with rename: it keeps reading the old file forever; with truncate:
  `tell()` is now past the end of the file)
- "How does Fluent Bit remember where it was after a restart?" (the offset DB: `DB` in the `tail` input)
- "Why poll instead of inotify?"

## Stretch

- **Rotation:** detect it (the inode changed via `os.stat(path).st_ino`, or the size shrank below your offset), then reopen
  and carry on. Test both rotation styles in `tmp_path`.
- `-n 10`: print the last 10 lines first (`collections.deque(f, maxlen=10)`)
- Follow several files and prefix each line with its file name

## Done when

- [ ] Tests pass, lint is clean
- [ ] Ran it against a real log while `logrotate -f` ran (the stretch goal)
- [ ] You can explain the partial-line handling without notes

## Notes / what I learned
