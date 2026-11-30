import unittest

from src.address_decoder import AddressDecoder


class TestAddressDecoder(unittest.TestCase):

    def setUp(self):
        self.decoder = AddressDecoder(
            number_of_lines=4,
            block_size=16
        )

    def test_address_to_block_conversion(self):
        result = self.decoder.decode(20)
        self.assertEqual(result["block_number"], 1)

    def test_cache_index_calculation(self):
        result = self.decoder.decode(64)
        self.assertEqual(result["cache_index"], 0)

    def test_tag_calculation(self):
        result = self.decoder.decode(64)
        self.assertEqual(result["tag"], 1)

    def test_address_inside_same_block(self):
        addresses = [0, 4, 8, 12]

        for address in addresses:
            result = self.decoder.decode(address)
            self.assertEqual(result["block_number"], 0)

    def test_negative_address_rejected(self):
        with self.assertRaises(ValueError):
            self.decoder.decode(-1)

    def test_non_integer_address_rejected(self):
        with self.assertRaises(TypeError):
            self.decoder.decode(12.5)

    def test_boolean_address_rejected(self):
        with self.assertRaises(TypeError):
            self.decoder.decode(True)

    def test_invalid_block_size_rejected(self):
        with self.assertRaises(ValueError):
            AddressDecoder(4, 0)


if __name__ == "__main__":
    unittest.main()
