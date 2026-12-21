import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tracker

class TrackerTest(unittest.TestCase):
    def test_log_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "runs.db"
            run_id = tracker.log_run("baseline", {"lr": 0.01}, {"acc": 0.91}, db_path=db)
            self.assertEqual(run_id, 1)

if __name__ == "__main__":
    unittest.main()
