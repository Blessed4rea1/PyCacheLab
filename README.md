# PyCacheLab

### Exploring Computer Architecture Through Cache Simulation

PyCacheLab is a Python-based engineering project investigating cache memory behaviour, address decoding, cache associativity, replacement policies and memory-access performance.

It combines cache simulation, automated testing and repeatable benchmarking to explore fundamental computer architecture concepts.

## Key Features

- Direct-mapped cache simulation
- Address decoding
- Set-associative cache
- LRU replacement policy
- Three synthetic benchmark workloads
- 31 automated tests
- Repeated-trial performance measurements

## Benchmark Results

| Workload | 1-way | 2-way | 4-way | 8-way |
|---|---:|---:|---:|---:|
| Sequential | 0% | 0% | 0% | 0% |
| Repeated | 98.44% | 98.44% | 98.44% | 98.44% |
| Conflict | 0% | 0% | 93.75% | 93.75% |

## Getting Started

```bash
python -m src.set_associative_cache
python -m src.cache_sim
python -m benchmarks.run_benchmarks
```

## Testing

```bash
python -m unittest discover -s tests -v
```

## Documentation

See [Benchmark Methodology](docs/benchmark-methodology.md).

## Roadmap

- [ ] Cache visualisation
- [ ] CSV benchmark export
- [ ] FIFO and Random replacement policies
- [ ] C/C++ implementation
- [ ] Python versus C performance comparison
- [ ] GitHub Actions CI

## Engineering Focus

An ongoing computer engineering project exploring cache architecture, memory systems, systems programming and performance analysis.

**Language:** Python | **Domain:** Computer Engineering
