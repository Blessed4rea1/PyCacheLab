# Benchmark Methodology

## Objective

Evaluate how cache associativity and replacement policies affect cache hit rates, conflict misses, and simulated cache-access execution time.

The experiment compares three replacement policies:

- **LRU (Least Recently Used):** Replaces the block that has not been accessed for the longest time.
- **FIFO (First In, First Out):** Replaces the block that has been resident in the cache for the longest time.
- **RANDOM:** Selects a resident cache block randomly for replacement.

## Cache Configuration

| Parameter | Value |
|---|---|
| Total cache lines | 8 |
| Block size | 16 bytes |
| Associativities | 1-way, 2-way, 4-way, 8-way |
| Replacement policies | LRU, FIFO, RANDOM |
| Random seed | 42 |

The number of sets changes with associativity so that total cache capacity remains constant.

A fixed random seed is used to make RANDOM replacement experiments reproducible.

## Workloads

### Sequential

Access 64 distinct memory blocks in sequence.

**Purpose:** Examine cache behaviour when the working set exceeds cache capacity.

### Repeated

Repeatedly access four memory blocks over 256 accesses.

**Purpose:** Examine cache behaviour when the working set fits in cache.

### Conflict

Repeatedly access four blocks that map to the same cache set over 64 accesses.

**Purpose:** Examine how associativity and replacement policies influence conflict misses.

## Measurement Methodology

- Seven independent timing trials per configuration.
- One untimed warm-up round before each trial.
- 1,000 repetitions of the workload during each timed trial.
- Timing uses Python's `time.perf_counter_ns()`.
- Reported execution time is the median nanoseconds per simulated access.
- Random replacement uses a fixed seed of 42.
- Hit and miss statistics are collected separately from timing measurements.

The benchmark evaluates 36 configurations: three workloads, three replacement policies and four associativity levels.

## Results Interpretation

### Sequential Workload

All three replacement policies produce a 0% hit rate across the tested configurations.

The workload accesses 64 distinct blocks, exceeding the cache's eight-line capacity.

### Repeated Workload

All three replacement policies achieve a 98.44% hit rate across the tested associativity levels.

The four-block working set fits within the available cache capacity.

### Conflict Workload

The results demonstrate the effect of associativity and replacement strategy.

- LRU and FIFO produce no hits at 1-way and 2-way associativity.
- RANDOM produces a 7.81% hit rate at 2-way associativity in the recorded experiment.
- All three policies achieve a 93.75% hit rate at 4-way and 8-way associativity.

The results illustrate how increased associativity can reduce conflict misses when multiple memory blocks compete for the same cache set.

Replacement policies can also produce different outcomes depending on access patterns and eviction decisions.

## Limitations

- This is a software simulation, not a measurement of physical CPU cache hardware.
- Python interpreter overhead contributes to execution time.
- Timing results can vary with operating-system scheduling and background activity.
- The workloads are synthetic and do not represent every real application.
- The benchmark measures simulated cache-access execution time after warm-up.
- RANDOM replacement outcomes depend on the random seed and workload.
- A fixed seed improves reproducibility but does not establish that one replacement policy is universally superior.

Results should therefore be interpreted as comparisons within this simulation rather than predictions of real processor performance.

## Reproducibility

Run the benchmark from the repository root:

```bash
python -m benchmarks.run_benchmarks
```

The benchmark exports its results to:

`results/benchmark_results.csv`

Generate the comparison charts with:

```bash
python -m benchmarks.visualize_results
```

The charts are saved in `results/plots/`.


## Python vs C Cross-Language Benchmark

### Objective

Compare the execution performance of the Python and C implementations of the set-associative cache simulator using identical memory-access traces and cache configurations.

The experiment evaluates software simulator throughput, not physical CPU cache latency.

### Experimental Configuration

| Parameter | Value |
|---|---|
| CPU | Intel Core i7-4500U @ 1.80 GHz |
| RAM | 16 GB |
| Operating system | Windows 10 (Build 19045) |
| Python | 3.9.6 |
| C compiler | GCC 16.2.0 (MSYS2 UCRT64) |
| Compiler optimisation | -O2 |
| Cache sets | 64 |
| Associativity | 4 ways |
| Block size | 64 bytes |
| Memory accesses | 100,000 per workload |
| Timed trials | 10 |
| Warm-up runs | 1 |

### Workloads

Three deterministic traces were generated and supplied unchanged to both implementations.

1. **Sequential:** Consecutive memory blocks.
2. **Repeated:** Repeated access to a working set of 128 blocks.
3. **Mixed locality:** 80% of accesses drawn from a 64-block hot working set, with the remaining 20% drawn from a broader 4096-block address space.

### Measurement Methodology

- Trace generation occurs outside the timed region.
- Cache initialisation occurs outside the timed region.
- Python execution is measured using `time.perf_counter_ns()`.
- C execution is measured using Windows `QueryPerformanceCounter`.
- C input parsing and process startup are excluded from the measured execution interval.
- Each implementation processes the same trace and configuration.
- Hit and miss counts are checked for functional equivalence.
- Results are reported using the median of 10 timed trials.
- LRU and FIFO policies are compared. RANDOM is excluded because the implementations use different random-number generators.

### Results

| Workload | Policy | Python/C Speedup |
|---|---|---:|
| Sequential | LRU | 48.96x |
| Sequential | FIFO | 46.45x |
| Repeated | LRU | 52.70x |
| Repeated | FIFO | 43.89x |
| Mixed locality | LRU | 39.35x |
| Mixed locality | FIFO | 31.08x |

The C implementation demonstrated higher measured execution throughput across all six workload and policy combinations.

### Interpretation and Limitations

These measurements compare two software implementations of the same cache simulation model. They do not measure physical CPU cache performance or establish hardware-level latency improvements.

Results are specific to the tested hardware, compiler, optimisation settings, runtime environment and workload configurations.

Operating-system scheduling, background processes, CPU frequency scaling and interpreter overhead may influence measurements.

Further experiments should evaluate additional cache configurations, larger traces, and more hardware platforms.

### Reproducibility

The benchmark can be executed using:

```bash
py -3 benchmarks/cross_language/benchmark.py --accesses 100000 --trials 10
```

Results are written to:

`benchmarks/cross_language/results.csv`
