#define main cache_simulator_main
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include "set_associative_cache.c"
#undef main

int main(int argc, char *argv[]) {
    if (argc != 5) {
        fprintf(stderr,
            "Usage: %s <sets> <associativity> <block_size> <LRU|FIFO>\n",
            argv[0]);
        return 1;
    }

    size_t sets, ways, block_size;
    ReplacementPolicy policy;

    if (!parse_positive_size(argv[1], &sets) ||
        !parse_positive_size(argv[2], &ways) ||
        !parse_positive_size(argv[3], &block_size) ||
        !parse_policy(argv[4], &policy) ||
        policy == POLICY_RANDOM) {
        fprintf(stderr, "Error: invalid benchmark configuration.\n");
        return 1;
    }

    size_t capacity = 1024;
    size_t count = 0;
    uint64_t *addresses = malloc(capacity * sizeof(uint64_t));

    if (addresses == NULL) {
        fprintf(stderr, "Error: unable to allocate trace.\n");
        return 1;
    }

    char line[256];

    while (fgets(line, sizeof(line), stdin) != NULL) {
        char *end;
        errno = 0;
        unsigned long long value = strtoull(line, &end, 10);

        while (isspace((unsigned char)*end)) {
            end++;
        }

        if (errno || line == end || *end != '\0' || line[0] == '-') {
            fprintf(stderr, "Error: invalid address input.\n");
            free(addresses);
            return 1;
        }

        if (count == capacity) {
            if (capacity > SIZE_MAX / 2 / sizeof(uint64_t)) {
                fprintf(stderr, "Error: trace too large.\n");
                free(addresses);
                return 1;
            }

            capacity *= 2;
            uint64_t *expanded =
                realloc(addresses, capacity * sizeof(uint64_t));

            if (expanded == NULL) {
                fprintf(stderr, "Error: unable to expand trace.\n");
                free(addresses);
                return 1;
            }

            addresses = expanded;
        }

        addresses[count++] = (uint64_t)value;
    }

    Cache cache;

    if (!cache_init(&cache, sets, ways, block_size, policy, 42)) {
        fprintf(stderr, "Error: unable to allocate cache.\n");
        free(addresses);
        return 1;
    }

LARGE_INTEGER frequency, start, finish;

if (!QueryPerformanceFrequency(&frequency)) {
    fprintf(stderr, "Error: high-resolution timer unavailable.\n");
    free(cache.lines);
    free(addresses);
    return 1;
}

QueryPerformanceCounter(&start);

for (size_t i = 0; i < count; i++) {
    cache_access(&cache, addresses[i]);
}

QueryPerformanceCounter(&finish);

int64_t elapsed_ns = (int64_t)(
    (double)(finish.QuadPart - start.QuadPart)
    * 1000000000.0
    / (double)frequency.QuadPart
);

    printf("ACCESSES=%zu\n", count);
    printf("HITS=%" PRIu64 "\n", cache.hits);
    printf("MISSES=%" PRIu64 "\n", cache.misses);
    printf("ELAPSED_NS=%" PRId64 "\n", elapsed_ns);

    free(cache.lines);
    free(addresses);

    return 0;
}