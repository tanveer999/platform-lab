# Debugging Python in this repo

How to try out and debug code in `src/platform_lab/` without restarting the REPL after every edit.
The examples use `tls_check.check_host`, but the same steps work for any module.

Setup: `source .venv/bin/activate` (`ipython` is in the `dev` extras).

## 1. IPython with autoreload (the default choice)

```bash
ipython
```

```python
%load_ext autoreload
%autoreload 2
from datetime import UTC, datetime
from platform_lab.tls_check import check_host
check_host("example.com", 443, datetime.now(UTC), 30, 7)
# edit and save the file, then run the same line again: it uses the new code
```

`%autoreload 2` reloads every changed module before each command you run.

To load it every time IPython starts, run `ipython profile create` once and add these lines to
`~/.ipython/profile_default/ipython_config.py`:

```python
c.InteractiveShellApp.extensions = ["autoreload"]
c.InteractiveShellApp.exec_lines = ["%autoreload 2"]
```

Limits: autoreload can't always swap in a changed dataclass definition or a changed import.
If you see odd behaviour, restart IPython.

## 2. Plain REPL with `importlib.reload`

```python
>>> import importlib
>>> from platform_lab import tls_check
>>> tls_check.check_host(...)
# edit and save the file, then:
>>> importlib.reload(tls_check)
```

Catch: `reload` re-executes the module and rebinds the names inside it. Any name that you copied
out earlier with `from platform_lab.tls_check import check_host` still points at the old function.
So call the function through the module, as `tls_check.check_host`.

## 3. `python -i` with a scratch script

Keep your setup lines in a file outside the repo (or one that git ignores), so a restart costs
nothing:

```python
# scratch.py
from datetime import UTC, datetime
from platform_lab.tls_check import check_host

now = datetime.now(UTC)
r = check_host("example.com", 443, now, 30, 7)
print(r)
```

`python -i scratch.py` runs the script and then gives you a prompt with `r` and `now` already
defined. To rerun after an edit, press Ctrl-D and then ↑ Enter.

## 4. Stop at a line with `breakpoint()`

Add `breakpoint()` to the function and run anything that calls it. You land in `pdb` on that line.

| Command | Does |
| --- | --- |
| `p expr` / `pp expr` | print / pretty-print a value |
| `n` | next line (steps over calls) |
| `s` | step into a call |
| `r` | run until the current function returns |
| `c` | continue to the next breakpoint |
| `l` / `ll` | show the code around this line / the whole function |
| `w` | show the call stack |
| `u` / `d` | move up / down the stack |
| `q` | quit |

You can also type plain Python at the `(Pdb)` prompt. Remove `breakpoint()` before you commit,
because ruff doesn't flag it.

## 5. pytest as the debug loop

Once you know how a case should behave, make it a test. Then you don't have to check it by hand
again.

```bash
pytest tests/test_tls_check.py -k check_host   # run only matching tests
pytest ... -x --pdb      # stop at the first failure and open pdb there
pytest ... -s            # show print() output (pytest captures it by default)
pytest ... -vv           # full assertion diffs
pytest --lf              # rerun only the tests that failed last time
```

Unit tests must not use the network. `monkeypatch` `fetch_not_after` in the test and pass a fixed
`now`; this is why `check_host` takes `now` as a parameter.

## Which one when

- **Exploring how something behaves:** IPython + autoreload.
- **"What is this variable halfway through the function?":** `breakpoint()`.
- **Once you know the expected result:** write a pytest test, and use `--pdb` when it fails.
