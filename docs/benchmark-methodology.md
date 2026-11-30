# Benchmark Methodology

## Objective

Evaluate how cache associativity affects hit rates, conflict misses, and
simulated cache-access execution time.

## Cache configuration

| Parameter | Value |
|---|---:|
| Total cache lines | 8 |
| Block size | 16 bytes |
| Associativities | 1-way, 2-way, 4-way, 8-way |
| Replacement policy | Least Recently Used (LRU) |

The number of sets changes with associativity so that total cache capacity
remains constant.

## Workloads

### Sequential

Access 64 distinct memory blocks in sequence.

Purpose: examine cache behaviour when the working set exceeds cache capacity.

### Repeated

Repeatedly access four memory blocks over 256 accesses.

Purpose: examine cache behaviour when the working set fits in cache.

### Conflict

Repeatedly access four blocks that map to the same cache set over 64 accesses.

Purpose: examine the effect of associativity on conflict misses.

## Measurement methodology

- Seven independent timing trials per configuration.
- One untimed warm-up round before each trial.
- 1,000 repetitions of the workload during each timed trial.
- Timing uses Python's `time.perf_counter_ns()`.
- Reported execution time is the median nanoseconds per simulated access.

Hit and miss statistics are collected separately from timing measurements.

## Results interpretation

The conflict workload produces 64 misses in both the 1-way and 2-way
configurations.

The 4-way and 8-way configurations produce four compulsory misses followed
by 60 hits, giving a 93.75% hit rate.

This demonstrates how increased associativity can reduce conflict misses
when multiple memory blocks map to the same set.

The repeated workload produces a 98.44% hit rate across all configurations.
The sequential workload produces no hits because its 64 distinct blocks
exceed the eight-line cache capacity.

## Limitations

- This is a software simulation, not a measurement of physical CPU cache
  hardware.
- Python interpreter overhead contributes to execution time.
- Timing results can vary with operating-system scheduling and background
  activity.
- The workloads are synthetic and do not represent every real application.
- The benchmark measures steady-state access performance after warm-up.

Results should therefore be interpreted as comparisons within this
simulation rather than predictions of real processor performance.
