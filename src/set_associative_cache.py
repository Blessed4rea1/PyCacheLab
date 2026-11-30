
import random


class SetAssociativeCache:
    VALID_POLICIES = {"LRU", "FIFO", "RANDOM"}

    def __init__(
        self,
        number_of_sets,
        associativity,
        block_size,
        replacement_policy="LRU",
        random_seed=None
    ):
        if number_of_sets <= 0:
            raise ValueError("Number of sets must be positive")

        if associativity <= 0:
            raise ValueError("Associativity must be positive")

        if block_size <= 0:
            raise ValueError("Block size must be positive")

        if not isinstance(replacement_policy, str):
            raise TypeError("Replacement policy must be a string")

        replacement_policy = replacement_policy.upper()

        if replacement_policy not in self.VALID_POLICIES:
            raise ValueError(
                f"Unsupported replacement policy: {replacement_policy}"
            )

        self.number_of_sets = number_of_sets
        self.associativity = associativity
        self.block_size = block_size
        self.replacement_policy = replacement_policy

        self.sets = [[] for _ in range(number_of_sets)]
        self.hits = 0
        self.misses = 0

        self.random_generator = random.Random(random_seed)

    def access(self, address):
        if not isinstance(address, int) or isinstance(address, bool):
            raise TypeError("Address must be an integer")

        if address < 0:
            raise ValueError("Address cannot be negative")

        block_number = address // self.block_size
        set_index = block_number % self.number_of_sets
        cache_set = self.sets[set_index]

        if block_number in cache_set:
            if self.replacement_policy == "LRU":
                cache_set.remove(block_number)
                cache_set.append(block_number)

            self.hits += 1
            return "HIT"

        self.misses += 1

        if len(cache_set) >= self.associativity:
            self._replace_block(cache_set)

        cache_set.append(block_number)

        return "MISS"

    def _replace_block(self, cache_set):
        if self.replacement_policy in {"LRU", "FIFO"}:
            cache_set.pop(0)

        elif self.replacement_policy == "RANDOM":
            victim_index = self.random_generator.randrange(len(cache_set))
            cache_set.pop(victim_index)

    def hit_rate(self):
        total = self.hits + self.misses

        if total == 0:
            return 0.0

        return self.hits / total


if __name__ == "__main__":
    cache = SetAssociativeCache(
        number_of_sets=2,
        associativity=2,
        block_size=16,
        replacement_policy="LRU"
    )

    memory_addresses = [0, 32, 0, 32, 64, 32, 0]

    for address in memory_addresses:
        print(f"Address {address:3}: {cache.access(address)}")

    print()
    print(f"Replacement policy: {cache.replacement_policy}")
    print(f"Cache hits: {cache.hits}")
    print(f"Cache misses: {cache.misses}")
    print(f"Hit rate: {cache.hit_rate():.2%}")
