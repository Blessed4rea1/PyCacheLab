
import unittest
from src.set_associative_cache import SetAssociativeCache


class TestSetAssociativeCache(unittest.TestCase):
    def setUp(self):
        self.cache = SetAssociativeCache(
            number_of_sets=2,
            associativity=2,
            block_size=16
        )

    def test_first_access_is_miss(self):
        self.assertEqual(self.cache.access(0), "MISS")

    def test_repeated_access_is_hit(self):
        self.cache.access(0)
        self.assertEqual(self.cache.access(0), "HIT")

    def test_lru_replacement(self):
        self.cache.access(0)
        self.cache.access(32)
        self.cache.access(0)
        self.cache.access(32)
        self.cache.access(64)

        self.assertEqual(self.cache.access(32), "HIT")
        self.assertEqual(self.cache.access(0), "MISS")

    def test_fifo_replacement(self):
        cache = SetAssociativeCache(
            2, 2, 16, replacement_policy="FIFO"
        )

        cache.access(0)
        cache.access(32)
        cache.access(0)
        cache.access(64)

        self.assertEqual(cache.access(32), "HIT")
        self.assertEqual(cache.access(0), "MISS")

    def test_random_replacement_preserves_capacity(self):
        cache = SetAssociativeCache(
            2, 2, 16,
            replacement_policy="RANDOM",
            random_seed=42
        )

        cache.access(0)
        cache.access(32)
        cache.access(64)

        self.assertEqual(len(cache.sets[0]), 2)
        self.assertIn(4, cache.sets[0])
        self.assertTrue(
            set(cache.sets[0]).intersection({0, 2})
        )

    def test_random_replacement_is_reproducible(self):
        cache_a = SetAssociativeCache(
            2, 2, 16,
            replacement_policy="RANDOM",
            random_seed=42
        )

        cache_b = SetAssociativeCache(
            2, 2, 16,
            replacement_policy="RANDOM",
            random_seed=42
        )

        addresses = [0, 32, 64, 96, 128, 160, 192]

        for address in addresses:
            self.assertEqual(
                cache_a.access(address),
                cache_b.access(address)
            )

            self.assertEqual(cache_a.sets, cache_b.sets)

    def test_lru_is_default_policy(self):
        self.assertEqual(self.cache.replacement_policy, "LRU")

    def test_policy_name_is_case_insensitive(self):
        cache = SetAssociativeCache(
            2, 2, 16, replacement_policy="fifo"
        )

        self.assertEqual(cache.replacement_policy, "FIFO")

    def test_invalid_replacement_policy(self):
        with self.assertRaises(ValueError):
            SetAssociativeCache(
                2, 2, 16, replacement_policy="INVALID"
            )

    def test_non_string_replacement_policy(self):
        with self.assertRaises(TypeError):
            SetAssociativeCache(
                2, 2, 16, replacement_policy=None
            )

    def test_different_sets_do_not_conflict(self):
        self.cache.access(0)
        self.cache.access(16)

        self.assertEqual(self.cache.access(0), "HIT")
        self.assertEqual(self.cache.access(16), "HIT")

    def test_hit_rate(self):
        self.cache.access(0)
        self.cache.access(0)

        self.assertEqual(self.cache.hit_rate(), 0.5)

    def test_negative_address_rejected(self):
        with self.assertRaises(ValueError):
            self.cache.access(-1)


if __name__ == "__main__":
    unittest.main()
