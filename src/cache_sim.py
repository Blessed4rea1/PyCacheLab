class DirectMappedCache:
    def __init__(self, number_of_lines):
        if number_of_lines <= 0:
            raise ValueError("Cache must have at least one line")

        self.number_of_lines = number_of_lines
        self.lines = [None] * number_of_lines

        self.hits = 0
        self.misses = 0

    def access(self, memory_block):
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


if __name__ == "__main__":
    cache = DirectMappedCache(number_of_lines=4)

    memory_accesses = [0, 1, 2, 3, 0, 1, 4, 0]

    for block in memory_accesses:
        result = cache.access(block)
        print(f"Memory block {block}: {result}")

    print()
    print(f"Cache hits: {cache.hits}")
    print(f"Cache misses: {cache.misses}")
    print(f"Hit rate: {cache.hit_rate():.2%}")
