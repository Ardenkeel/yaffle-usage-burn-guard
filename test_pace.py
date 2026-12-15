"""Exercise the calculator through its command-line interface."""

from pathlib import Path
import subprocess
import sys
import unittest


class PaceTests(unittest.TestCase):
    def run_pace(self, used, hours_left):
        script = Path(__file__).with_name("pace.py")
        return subprocess.run(
            [sys.executable, str(script), str(used), str(hours_left)],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )

    def test_projects_usage_at_reset(self):
        result = self.run_pace(40, 84)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Projected at reset: 80.0%.", result.stdout)

    def test_85_percent_line_reserves_allowance_before_final_day(self):
        result = self.run_pace(35, 96)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "85% pace line: 36.4% used now. Room to line: 1.4 percentage points.",
            result.stdout,
        )

    def test_no_room_at_or_above_85_percent_line(self):
        for used in (42.5, 50):
            with self.subTest(used=used):
                result = self.run_pace(used, 84)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(
                    "85% pace line: 42.5% used now. Room to line: 0.0 percentage points.",
                    result.stdout,
                )

    def test_pace_line_applies_just_before_final_24_hours(self):
        result = self.run_pace(72, 24.01)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("85% pace line:", result.stdout)

    def test_final_24_hours_report_remaining_allowance(self):
        for hours_left in (24, 0.5):
            with self.subTest(hours_left=hours_left):
                result = self.run_pace(72, hours_left)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(
                    "Final 24 hours. Weekly allowance remaining: 28.0%.",
                    result.stdout,
                )
                self.assertNotIn("85% pace line:", result.stdout)

    def test_new_window_has_no_projection(self):
        result = self.run_pace(0, 168)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("The weekly window just started.", result.stdout)
        self.assertNotIn("Projected at reset:", result.stdout)

    def test_rejects_invalid_inputs(self):
        cases = [
            (-1, 84, "used_percent must be between 0 and 100"),
            (101, 84, "used_percent must be between 0 and 100"),
            ("nan", 84, "used_percent must be between 0 and 100"),
            (40, 0, "hours_left must be greater than 0 and at most 168"),
            (40, 169, "hours_left must be greater than 0 and at most 168"),
        ]
        for used, hours_left, error in cases:
            with self.subTest(used=used, hours_left=hours_left):
                result = self.run_pace(used, hours_left)
                self.assertEqual(result.returncode, 2)
                self.assertIn(error, result.stderr)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
