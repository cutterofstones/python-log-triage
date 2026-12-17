# python-log-triage

[![CI](https://github.com/cutterofstones/python-log-triage/actions/workflows/ci.yml/badge.svg)](https://github.com/cutterofstones/python-log-triage/actions/workflows/ci.yml)


**Why it matters:** turn a noisy app log into level counts + ERROR lines fast, with `--fail-on-error` so CI/monitors fail closed.

Tiny **Python 3** CLI to triage a simple `TIMESTAMP LEVEL message` log.

Sanitised portfolio / lab demo — not production tooling from any employer.

## When you’d use this

| Situation | What to run |
|-----------|-------------|
| Incident: noisy log, need level counts + ERROR lines fast | `python src/triage_log.py samples/app.log` |
| Script / CI gate: fail the job when ERROR lines exist | add `--fail-on-error` (exit `1` if errors) |
| Teach/demo the ops pattern: read signal → decide → exit 0/1 | both |

Same habit as real ops: quick triage during outages, then a non-zero exit so monitors or pipelines notice.

## Requirements

- **Python 3.10+** (3.12 fine)
- On Windows, `python` is usually enough; on Mac/Linux try `python3` if `python` is missing

## Test it

### Windows (PowerShell)

```powershell
cd $HOME\python-log-triage
# or wherever you cloned/unzipped it

python src\triage_log.py samples\app.log

python src\triage_log.py samples\app.log --fail-on-error
echo $LASTEXITCODE

python -m unittest discover -s tests -v
```

### Mac / Linux

```bash
cd python-log-triage

python3 src/triage_log.py samples/app.log

python3 src/triage_log.py samples/app.log --fail-on-error; echo Exit: $?

python3 -m unittest discover -s tests -v
```

**Expect:**

- Summary: INFO 3 / WARN 1 / ERROR 2 / OTHER 0, plus the two ERROR lines listed
- `--fail-on-error` → exit code **1** (errors present)
- Unit tests → `OK` (2 tests)

## What's inside

| Path | Purpose |
|------|---------|
| `src/triage_log.py` | CLI: count levels, list ERROR lines, optional fail-on-error |
| `samples/app.log` | Demo log |
| `tests/test_triage_log.py` | Unit tests for counts and exit code |

## Author

cutterofstones
