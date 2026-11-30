from src.address_decoder import AddressDecoder


class DirectMappedCache:
    def __init__(self, number_of_lines):
        if number_of_lines <= 0:
            raise ValueError("Cache must have at least one line")

        self.number_of_lines = number_of_lines
        self.lines = [None] * number_of_lines
        self.hits = 0
        self.misses = 0

    def access(self, memory_block):
        if not isinstance(memory_block, int) or isinstance(memory_block, bool):
            raise TypeError("Memory block must be an integer")

        if memory_block < 0:
            raise ValueError("Memory block cannot be negative")

        cache_index = memory_block % self.number_of_lines

        if self.lines[cache_index] == memory_block:
            self.hits += 1
            return "HIT"

        self.lines[cache_index] = memory_block
        self.misses += 1
        return "MISS"

    def hit_rate(self):
        total = self.hits + self.misses

        if total == 0:
            return 0.0

        return self.hits / total


class AddressBasedCache:
    def __init__(self, number_of_lines, block_size):
        self.decoder = AddressDecoder(
            number_of_lines,
            block_size
        )

        self.lines = [None] * number_of_lines
        self.hits = 0
        self.misses = 0

    def access(self, address):
        decoded = self.decoder.decode(address)

        cache_index = decoded["cache_index"]
        tag = decoded["tag"]

        if self.lines[cache_index] == tag:
            self.hits += 1
            return "HIT"

        self.lines[cache_index] = tag
        self.misses += 1
        return "MISS"

    def hit_rate(self):
        total = self.hits + self.misses

        if total == 0:
            return 0.0

        return self.hits / total


if __name__ == "__main__":
    cache = AddressBasedCache(
        number_of_lines=4,
        block_size=16
    )

    memory_addresses = [0, 16, 32, 48, 0, 16, 64, 0]

    for address in memory_addresses:
        result = cache.access(address)

        print(f"Address {address:3}: {result}")

    print()
    print(f"Cache hits: {cache.hits}")
    print(f"Cache misses: {cache.misses}")
    print(f"Hit rate: {cache.hit_rate():.2%}")
