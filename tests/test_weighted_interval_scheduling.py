import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from weighted_interval_scheduling import Job, compute_optimal_schedule


class WeightedIntervalSchedulingTests(unittest.TestCase):
    def test_optimal_schedule(self) -> None:
        jobs = [
            Job(start=1, end=3, weight=5, name="A"),
            Job(start=2, end=5, weight=6, name="B"),
            Job(start=4, end=6, weight=5, name="C"),
            Job(start=6, end=7, weight=4, name="D"),
            Job(start=5, end=8, weight=11, name="E"),
            Job(start=7, end=9, weight=2, name="F"),
        ]

        result = compute_optimal_schedule(jobs)
        self.assertEqual(result.total_weight, 17)
        self.assertEqual([job.name for job in result.selected_jobs], ["B", "E"])

    def test_validation(self) -> None:
        with self.assertRaises(ValueError):
            compute_optimal_schedule([Job(start=5, end=5, weight=1)])


if __name__ == "__main__":
    unittest.main()
