import unittest

from benchmarks.workloads import (
    sequential_workload,
    repeated_workload,
    conflict_workload
)


class TestWorkloads(unittest.TestCase):

    def test_sequential_workload(self):
        self.assertEqual(
            sequential_workload(4, 16),
            [0, 16, 32, 48]
        )

    def test_repeated_workload(self):
        self.assertEqual(
            repeated_workload(6, 2, 16),
            [0, 16, 0, 16, 0, 16]
        )

    def test_conflict_workload(self):
        self.assertEqual(
            conflict_workload(4, 8, 16, 4),
            [0, 128, 256, 384]
        )

    def test_invalid_working_set(self):
        with self.assertRaises(ValueError):
            repeated_workload(10, 0)

    def test_invalid_number_of_sets(self):
        with self.assertRaises(ValueError):
            conflict_workload(10, 0)

    def test_invalid_block_size(self):
        with self.assertRaises(ValueError):
            conflict_workload(10, 8, 0)


if __name__ == "__main__":
    unittest.main()
