import unittest

from src.cache_sim import DirectMappedCache


class TestDirectMappedCache(unittest.TestCase):

    def test_first_access_is_miss(self):
        cache = DirectMappedCache(4)

        self.assertEqual(cache.access(0), "MISS")
        self.assertEqual(cache.misses, 1)
        self.assertEqual(cache.hits, 0)

    def test_repeated_access_is_hit(self):
        cache = DirectMappedCache(4)

        cache.access(0)

        self.assertEqual(cache.access(0), "HIT")
        self.assertEqual(cache.hits, 1)

    def test_conflict_miss(self):
        cache = DirectMappedCache(4)

        cache.access(0)
        cache.access(4)

        self.assertEqual(cache.access(0), "MISS")

    def test_hit_rate(self):
        cache = DirectMappedCache(4)

        cache.access(0)
        cache.access(0)
        cache.access(1)
        cache.access(1)

        self.assertEqual(cache.hit_rate(), 0.5)

    def test_invalid_cache_size(self):
        with self.assertRaises(ValueError):
            DirectMappedCache(0)


if __name__ == "__main__":
    unittest.main()
