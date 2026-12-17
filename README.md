# python-log-triage

Tiny **Python 3** CLI to triage a simple `TIMESTAMP LEVEL message` log.

## Requirements

- Python 3.10+ (3.12 fine)

## Test it

```bash
cd python-log-triage

# Manual run
python3 src/triage_log.py samples/app.log

# Exit 1 when errors present
python3 src/triage_log.py samples/app.log --fail-on-error; echo Exit: $?

# Automated tests
python3 -m unittest discover -s tests -v
```

Expect: summary with INFO/WARN/ERROR counts, two ERROR lines listed, tests OK.

## Author

Matthew Gray (`cutterofstones`)
