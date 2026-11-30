import unittest
from src.cache_sim import AddressBasedCache


class TestAddressBasedCache(unittest.TestCase):
    def setUp(self):
        self.cache = AddressBasedCache(
            number_of_lines=4,
            block_size=16
        )

    def test_first_address_is_miss(self):
        self.assertEqual(self.cache.access(0), "MISS")

    def test_addresses_in_same_block_are_hits(self):
        self.cache.access(0)
        self.assertEqual(self.cache.access(4), "HIT")

    def test_conflicting_blocks_replace_each_other(self):
        self.cache.access(0)
        self.cache.access(64)
        self.assertEqual(self.cache.access(0), "MISS")

    def test_different_blocks_can_be_cached(self):
        self.cache.access(0)
        self.cache.access(16)
        self.assertEqual(self.cache.access(16), "HIT")

    def test_hit_rate(self):
        self.cache.access(0)
        self.cache.access(0)
        self.assertAlmostEqual(self.cache.hit_rate(), 0.5)

    def test_negative_address_is_rejected(self):
        with self.assertRaises(ValueError):
            self.cache.access(-1)


if __name__ == "__main__":
    unittest.main()
