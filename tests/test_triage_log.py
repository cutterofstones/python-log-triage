import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "triage_log.py"
SAMPLE = ROOT / "samples" / "app.log"


class TriageLogTests(unittest.TestCase):
    def test_summary_counts(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(SAMPLE)],
            check=True,
            capture_output=True,
            text=True,
        )
        out = proc.stdout
        self.assertIn("ERROR", out)
        self.assertIn("Backup job failed", out)
        self.assertIn("INFO", out)
        self.assertEqual(proc.returncode, 0)

    def test_fail_on_error_exit_code(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(SAMPLE), "--fail-on-error"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)


if __name__ == "__main__":
    unittest.main()
