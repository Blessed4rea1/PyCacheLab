
import subprocess
import unittest

from src.set_associative_cache import SetAssociativeCache


C_EXECUTABLE = "c_src/cache_sim.exe"


class TestPythonCEquivalence(unittest.TestCase):

    def compare_implementations(
        self, number_of_sets, associativity, block_size, policy, addresses
    ):
        python_cache = SetAssociativeCache(
            number_of_sets, associativity, block_size, policy
        )

        python_results = [
            python_cache.access(address) for address in addresses
        ]

        input_data = "".join("{}\n".format(a) for a in addresses)

        result = subprocess.run(
            [
                C_EXECUTABLE,
                str(number_of_sets),
                str(associativity),
                str(block_size),
                policy
            ],
            input=input_data,
            capture_output=True,
            text=True,
            check=True
        )

        output = result.stdout.splitlines()
        c_results = [line for line in output if line in ("HIT", "MISS")]

        self.assertEqual(python_results, c_results)

        c_hits = int(next(
            line.split("=")[1] for line in output
            if line.startswith("HITS=")
        ))
        c_misses = int(next(
            line.split("=")[1] for line in output
            if line.startswith("MISSES=")
        ))

        self.assertEqual(python_cache.hits, c_hits)
        self.assertEqual(python_cache.misses, c_misses)

    def test_lru_multiple_configurations(self):
        configurations = [
            (1, 1, 16, [0, 16, 0, 32, 16, 0]),
            (2, 2, 16, [0, 32, 0, 32, 64, 32, 0]),
            (4, 4, 32, [0, 32, 64, 96, 0, 128, 32, 64]),
            (3, 2, 8, [0, 8, 24, 0, 48, 8, 24, 56, 0])
        ]

        for sets, ways, block_size, addresses in configurations:
            with self.subTest(sets=sets, ways=ways):
                self.compare_implementations(
                    sets, ways, block_size, "LRU", addresses
                )

    def test_fifo_multiple_configurations(self):
        configurations = [
            (1, 1, 16, [0, 16, 0, 32, 16, 0]),
            (2, 2, 16, [0, 32, 0, 64, 0, 32]),
            (4, 4, 32, [0, 32, 64, 96, 0, 128, 32, 64]),
            (3, 2, 8, [0, 8, 24, 0, 48, 8, 24, 56, 0])
        ]

        for sets, ways, block_size, addresses in configurations:
            with self.subTest(sets=sets, ways=ways):
                self.compare_implementations(
                    sets, ways, block_size, "FIFO", addresses
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
