class AddressDecoder:
    def __init__(self, number_of_lines, block_size):
        if number_of_lines <= 0:
            raise ValueError("Number of cache lines must be positive")

        if block_size <= 0:
            raise ValueError("Block size must be positive")

        self.number_of_lines = number_of_lines
        self.block_size = block_size

    def decode(self, address):
        if not isinstance(address, int) or isinstance(address, bool):
            raise TypeError("Address must be an integer")

        if address < 0:
            raise ValueError("Address cannot be negative")

        block_number = address // self.block_size
        cache_index = block_number % self.number_of_lines
        tag = block_number // self.number_of_lines

        return {
            "address": address,
            "block_number": block_number,
            "cache_index": cache_index,
            "tag": tag
        }


if __name__ == "__main__":
    decoder = AddressDecoder(
        number_of_lines=4,
        block_size=16
    )

    addresses = [0, 4, 12, 16, 20, 32, 64]

    for address in addresses:
        result = decoder.decode(address)

        print(
            f"Address: {address:3} | "
            f"Block: {result['block_number']:2} | "
            f"Index: {result['cache_index']} | "
            f"Tag: {result['tag']}"
        )
