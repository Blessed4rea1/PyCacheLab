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
