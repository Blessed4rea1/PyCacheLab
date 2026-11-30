
# PyCacheLab

### Exploring Computer Architecture Through Cache Simulation

PyCacheLab is a Python-based computer engineering project investigating cache memory behaviour, address decoding, cache associativity, replacement policies and memory-access performance.

The project combines computer architecture concepts, software implementation, automated testing and experimental performance analysis.

## Key Features

- Direct-mapped cache simulation
- Memory address decoding
- Set-associative cache architecture
- Least Recently Used (LRU) replacement policy
- Configurable cache associativity
- Synthetic memory-access workloads
- Repeated-trial performance benchmarking
- CSV benchmark data export
- Automated benchmark visualisation
- 31 automated unit tests
- GitHub Actions continuous integration

## Benchmark Configuration

| Parameter | Configuration |
|---|---|
| Total cache lines | 8 |
| Block size | 16 bytes |
| Associativity | 1, 2, 4, 8 ways |
| Replacement policy | LRU |
| Workloads | Sequential, Repeated, Conflict |
| Timing trials | 7 |
| Warm-up rounds | 1 |
| Timed repetitions | 1,000 |

## Benchmark Results

The following results were collected from the Python cache simulator.

### Cache Hit Rate

| Workload | 1-way | 2-way | 4-way | 8-way |
|---|---:|---:|---:|---:|
| Sequential | 0% | 0% | 0% | 0% |
| Repeated | 98.44% | 98.44% | 98.44% | 98.44% |
| Conflict | 0% | 0% | 93.75% | 93.75% |

### Benchmark Visualisations

#### 1. Cache Hit Rate

![Cache Hit Rate Comparison](results/plots/hit_rate_comparison.png)

#### 2. Cache Miss Rate

![Cache Miss Rate Comparison](results/plots/miss_rate_comparison.png)

#### 3. Median Access Time

![Median Cache Access Time](results/plots/median_access_time.png)

### Engineering Observations

- The sequential workload produces a 0% hit rate across all configurations because its working set exceeds the available cache capacity.
- The repeated workload achieves a 98.44% hit rate across all configurations.
- The conflict workload improves significantly with higher associativity, increasing from 0% at 1-way and 2-way to 93.75% at 4-way and 8-way.
- Higher associativity reduces conflict misses in this particular workload.
- Execution-time measurements vary and should not be interpreted as hardware CPU cache performance.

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

Generate the benchmark charts:

```bash
python -m benchmarks.visualize_results
```

The output is saved in:

```text
results/
├── benchmark_results.csv
└── plots/
    ├── hit_rate_comparison.png
    ├── miss_rate_comparison.png
    └── median_access_time.png
```

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project currently contains 31 automated tests.

## Continuous Integration

GitHub Actions automatically runs the unit test suite when changes are pushed to the master branch or a pull request is opened against it.

## Documentation

See [Benchmark Methodology](docs/benchmark-methodology.md) for experimental design, timing procedures and measurement limitations.

## Roadmap

- [x] Cache simulation
- [x] Address decoding
- [x] Set-associative cache
- [x] LRU replacement policy
- [x] Automated unit testing
- [x] GitHub Actions CI
- [x] Synthetic benchmark workloads
- [x] CSV benchmark export
- [x] Benchmark visualisation
- [ ] FIFO and Random replacement policies
- [ ] C/C++ implementation
- [ ] Python versus C performance comparison
- [ ] Additional cache configurations and workloads

## Engineering Focus

An ongoing computer engineering project exploring cache architecture, memory systems, systems programming, experimental methodology and performance analysis.

**Language:** Python
**Domain:** Computer Engineering
**Testing:** Python unittest
**Visualisation:** Matplotlib
**CI:** GitHub Actions

---

**Repository:** [Blessed4rea1/PyCacheLab](https://github.com/Blessed4rea1/PyCacheLab)
