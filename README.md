# PyCacheLab

### Exploring Computer Architecture Through Cache Simulation

PyCacheLab is a Python-based computer engineering project investigating cache memory behaviour, address decoding, cache associativity, replacement algorithms and memory-access performance.

The project combines computer architecture concepts, software implementation, automated testing and experimental performance analysis.

## Key Features

- Direct-mapped cache simulation
- Memory address decoding
- Set-associative cache architecture
- Three cache replacement policies: LRU, FIFO and RANDOM
- Configurable cache associativity
- Reproducible random replacement using a fixed seed
- Synthetic memory-access workloads
- Repeated-trial performance benchmarking
- CSV benchmark data export
- Automated benchmark visualisation
- 38 automated unit tests
- GitHub Actions continuous integration

## Benchmark Configuration

| Parameter | Configuration |
|---|---|
| Total cache lines | 8 |
| Block size | 16 bytes |
| Associativity | 1, 2, 4, 8 ways |
| Replacement policies | LRU, FIFO, RANDOM |
| Workloads | Sequential, Repeated, Conflict |
| Random seed | 42 |
| Timing trials | 7 |
| Warm-up rounds | 1 |
| Timed repetitions | 1,000 |

The experiment evaluates 36 configurations across three workloads, three replacement policies and four associativity levels.

## Benchmark Results

The following results were collected using the Python cache simulator.

### Cache Hit Rate

The table shows the recorded LRU results:

| Workload | 1-way | 2-way | 4-way | 8-way |
|---|---:|---:|---:|---:|
| Sequential | 0% | 0% | 0% | 0% |
| Repeated | 98.44% | 98.44% | 98.44% | 98.44% |
| Conflict | 0% | 0% | 93.75% | 93.75% |

### Replacement Policy Comparison

The benchmark also compares LRU, FIFO and RANDOM replacement.

Key observations from the recorded experiment:

- Sequential workloads produce a 0% hit rate across all tested policies and configurations.
- Repeated workloads achieve a 98.44% hit rate across all tested policies and associativities.
- In the conflict workload, LRU and FIFO produce no hits at 1-way and 2-way associativity.
- RANDOM achieves a 7.81% hit rate at 2-way associativity in this seeded experiment.
- All three policies achieve a 93.75% hit rate at 4-way and 8-way associativity.

### Benchmark Visualisations

#### 1. Cache Hit Rate Comparison

![Replacement Policy Hit Rate](results/plots/replacement_policy_hit_rate.png)

#### 2. Cache Miss Rate Comparison

![Replacement Policy Miss Rate](results/plots/replacement_policy_miss_rate.png)

#### 3. Median Simulated Access Time

![Replacement Policy Access Time](results/plots/replacement_policy_access_time.png)

### Engineering Observations

- Cache associativity can significantly reduce conflict misses for workloads where multiple memory blocks compete for the same cache set.
- Replacement algorithms can produce different cache outcomes depending on access patterns and eviction decisions.
- RANDOM replacement introduces random-number generation overhead in this Python implementation.
- Execution-time differences reflect simulator overhead and should not be interpreted as physical CPU cache latency.
- No single replacement policy should be considered universally superior based on these synthetic workloads.

## Project Structure

```text
PyCacheLab/
│
├── src/
│   ├── address_decoder.py
│   ├── cache_sim.py
│   └── set_associative_cache.py
│
├── tests/
│   ├── test_address_based_cache.py
│   ├── test_address_decoder.py
│   ├── test_cache_sim.py
│   ├── test_set_associative_cache.py
│   └── test_workloads.py
│
├── benchmarks/
│   ├── workloads.py
│   ├── run_benchmarks.py
│   └── visualize_results.py
│
├── results/
│   ├── benchmark_results.csv
│   └── plots/
│       ├── replacement_policy_hit_rate.png
│       ├── replacement_policy_miss_rate.png
│       └── replacement_policy_access_time.png
│
├── docs/
│   └── benchmark-methodology.md
│
└── .github/
    └── workflows/
        └── tests.yml
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Blessed4rea1/PyCacheLab.git
cd PyCacheLab
```

Run the cache simulations:

```bash
python -m src.set_associative_cache
python -m src.cache_sim
```

## Running Benchmarks

Generate benchmark measurements and export the results to CSV:

```bash
python -m benchmarks.run_benchmarks
```

Generate the benchmark comparison charts:

```bash
python -m benchmarks.visualize_results
```

The output is saved in:

```text
results/
├── benchmark_results.csv
└── plots/
    ├── replacement_policy_hit_rate.png
    ├── replacement_policy_miss_rate.png
    └── replacement_policy_access_time.png
```

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project currently contains 38 automated tests.

## Continuous Integration

GitHub Actions automatically runs the unit test suite when changes are pushed to the master branch or a pull request is opened against it.

## Documentation

See [Benchmark Methodology](docs/benchmark-methodology.md) for experimental design, replacement policies, timing procedures, reproducibility and measurement limitations.

## Roadmap

- [x] Cache simulation
- [x] Address decoding
- [x] Set-associative cache
- [x] LRU replacement policy
- [x] FIFO replacement policy
- [x] RANDOM replacement policy
- [x] Automated unit testing
- [x] GitHub Actions CI
- [x] Synthetic benchmark workloads
- [x] CSV benchmark export
- [x] Benchmark visualisation
- [x] Replacement policy comparison
- [ ] C/C++ implementation
- [ ] Python versus C performance comparison
- [ ] Additional cache configurations and workloads
- [ ] Advanced cache performance analysis

## Engineering Focus

An ongoing computer engineering project exploring cache architecture, memory systems, systems programming, experimental methodology and performance analysis.

**Language:** Python  
**Domain:** Computer Engineering  
**Testing:** Python unittest  
**Visualisation:** Matplotlib  
**CI:** GitHub Actions

---

**Repository:** [Blessed4rea1/PyCacheLab](https://github.com/Blessed4rea1/PyCacheLab)