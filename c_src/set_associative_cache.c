#include <ctype.h>
#include <errno.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef enum {
    POLICY_LRU,
    POLICY_FIFO,
    POLICY_RANDOM
} ReplacementPolicy;

typedef struct {
    uint64_t block_number;
    uint64_t timestamp;
    int valid;
} CacheLine;

typedef struct {
    size_t number_of_sets;
    size_t associativity;
    uint64_t block_size;
    ReplacementPolicy policy;
    CacheLine *lines;
    uint64_t clock;
    uint64_t hits;
    uint64_t misses;
    uint64_t random_state;
} Cache;

static int parse_positive_size(const char *text, size_t *value) {
    char *end;
    unsigned long long parsed;

    errno = 0;
    parsed = strtoull(text, &end, 10);

    if (errno || text == end || *end != '\0' ||
        parsed == 0 || parsed > SIZE_MAX) {
        return 0;
    }

    *value = (size_t)parsed;
    return 1;
}

static int parse_policy(const char *text, ReplacementPolicy *policy) {
    char name[16];
    size_t length = strlen(text);

    if (length >= sizeof(name)) {
        return 0;
    }

    for (size_t i = 0; i <= length; i++) {
        name[i] = (char)toupper((unsigned char)text[i]);
    }

    if (strcmp(name, "LRU") == 0) {
        *policy = POLICY_LRU;
    } else if (strcmp(name, "FIFO") == 0) {
        *policy = POLICY_FIFO;
    } else if (strcmp(name, "RANDOM") == 0) {
        *policy = POLICY_RANDOM;
    } else {
        return 0;
    }

    return 1;
}

static uint64_t next_random(Cache *cache) {
    uint64_t x = cache->random_state;

    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;

    cache->random_state = x;
    return x * UINT64_C(2685821657736338717);
}

static int cache_init(
    Cache *cache,
    size_t sets,
    size_t ways,
    uint64_t block_size,
    ReplacementPolicy policy,
    uint64_t seed
) {
    if (sets > SIZE_MAX / ways) {
        return 0;
    }

    size_t total_lines = sets * ways;

    if (total_lines > SIZE_MAX / sizeof(CacheLine)) {
        return 0;
    }

    cache->lines = calloc(total_lines, sizeof(CacheLine));

    if (cache->lines == NULL) {
        return 0;
    }

    cache->number_of_sets = sets;
    cache->associativity = ways;
    cache->block_size = block_size;
    cache->policy = policy;
    cache->clock = 0;
    cache->hits = 0;
    cache->misses = 0;
    cache->random_state = seed ? seed : UINT64_C(0x9E3779B97F4A7C15);

    return 1;
}

static int cache_access(Cache *cache, uint64_t address) {
    uint64_t block_number = address / cache->block_size;
    size_t set_index = (size_t)(block_number % cache->number_of_sets);
    CacheLine *set = cache->lines + set_index * cache->associativity;

    for (size_t way = 0; way < cache->associativity; way++) {
        if (set[way].valid && set[way].block_number == block_number) {
            cache->hits++;

            if (cache->policy == POLICY_LRU) {
                set[way].timestamp = ++cache->clock;
            }

            return 1;
        }
    }

    cache->misses++;

    size_t victim = cache->associativity;
    uint64_t oldest_timestamp = UINT64_MAX;

    for (size_t way = 0; way < cache->associativity; way++) {
        if (!set[way].valid) {
            victim = way;
            break;
        }

        if (cache->policy != POLICY_RANDOM &&
            set[way].timestamp < oldest_timestamp) {
            oldest_timestamp = set[way].timestamp;
            victim = way;
        }
    }

    if (victim == cache->associativity) {
        if (cache->policy == POLICY_RANDOM) {
            victim = (size_t)(next_random(cache) % cache->associativity);
        }
    }

    set[victim].block_number = block_number;
    set[victim].valid = 1;
    set[victim].timestamp = ++cache->clock;

    return 0;
}

int main(int argc, char *argv[]) {
    if (argc < 5 || argc > 6) {
        fprintf(stderr,
            "Usage: %s <sets> <associativity> <block_size> <LRU|FIFO|RANDOM> [seed]\n",
            argv[0]);
        return 1;
    }

    size_t sets, ways, block_size;
    ReplacementPolicy policy;

    if (!parse_positive_size(argv[1], &sets) ||
        !parse_positive_size(argv[2], &ways) ||
        !parse_positive_size(argv[3], &block_size) ||
        !parse_policy(argv[4], &policy)) {
        fprintf(stderr, "Error: invalid cache configuration.\n");
        return 1;
    }

    uint64_t seed = 42;

    if (argc == 6) {
        char *end;
        errno = 0;
        unsigned long long parsed = strtoull(argv[5], &end, 10);

        if (errno || argv[5] == end || *end != '\0' || argv[5][0] == '-') {
            fprintf(stderr, "Error: invalid random seed.\n");
            return 1;
        }

        seed = (uint64_t)parsed;
    }

    Cache cache;

    if (!cache_init(&cache, sets, ways, block_size, policy, seed)) {
        fprintf(stderr, "Error: unable to allocate cache memory.\n");
        return 1;
    }

    char line[256];

    while (fgets(line, sizeof(line), stdin) != NULL) {
        char *start = line;
        while (isspace((unsigned char)*start)) {
            start++;
        }

        if (*start == '\0') {
            continue;
        }

        if (*start == '-') {
            fprintf(stderr, "Error: addresses cannot be negative.\n");
            free(cache.lines);
            return 1;
        }

        char *end;
        errno = 0;
        unsigned long long address = strtoull(start, &end, 10);

        while (isspace((unsigned char)*end)) {
            end++;
        }

        if (errno || start == end || *end != '\0') {
            fprintf(stderr, "Error: invalid address input.\n");
            free(cache.lines);
            return 1;
        }

        int hit = cache_access(&cache, (uint64_t)address);
        puts(hit ? "HIT" : "MISS");
    }

    uint64_t total = cache.hits + cache.misses;
    double hit_rate = total ? (double)cache.hits / (double)total : 0.0;

    printf("HITS=%" PRIu64 "\n", cache.hits);
    printf("MISSES=%" PRIu64 "\n", cache.misses);
    printf("HIT_RATE=%.6f\n", hit_rate);

    free(cache.lines);
    return 0;
}
