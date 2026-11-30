
import csv
import time
from pathlib import Path
from statistics import median

from src.set_associative_cache import SetAssociativeCache
from benchmarks.workloads import (
    sequential_workload,
    repeated_workload,
    conflict_workload
)


TOTAL_LINES = 8
BLOCK_SIZE = 16
CONFIGURATIONS = [1, 2, 4, 8]
REPLACEMENT_POLICIES = ["LRU", "FIFO", "RANDOM"]
RANDOM_SEED = 42

TRIALS = 7
WARMUP_ROUNDS = 1
TIMED_ROUNDS = 1000

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "results"
CSV_FILE = RESULTS_DIR / "benchmark_results.csv"


def create_cache(associativity, replacement_policy):
    number_of_sets = TOTAL_LINES // associativity

    return SetAssociativeCache(
        number_of_sets=number_of_sets,
        associativity=associativity,
        block_size=BLOCK_SIZE,
        replacement_policy=replacement_policy,
        random_seed=RANDOM_SEED
    )


def benchmark_cache(addresses, associativity, replacement_policy):
    statistics_cache = create_cache(
        associativity, replacement_policy
    )

    for address in addresses:
        statistics_cache.access(address)

    total = statistics_cache.hits + statistics_cache.misses

    timings = []

    for _ in range(TRIALS):
        cache = create_cache(associativity, replacement_policy)

        for _ in range(WARMUP_ROUNDS):
            for address in addresses:
                cache.access(address)

        start = time.perf_counter_ns()

        for _ in range(TIMED_ROUNDS):
            for address in addresses:
                cache.access(address)

        elapsed = time.perf_counter_ns() - start

        operations = TIMED_ROUNDS * len(addresses)
        timings.append(elapsed / operations)

    return {
        "replacement_policy": replacement_policy,
        "associativity": associativity,
        "hits": statistics_cache.hits,
        "misses": statistics_cache.misses,
        "hit_rate": statistics_cache.hit_rate(),
        "miss_rate": (
            statistics_cache.misses / total if total else 0.0
        ),
        "median_ns_per_access": median(timings)
    }


def run_experiment(workload_name, addresses):
    results = []

    print()
    print("=" * 100)
    print(f"WORKLOAD: {workload_name}")
    print("=" * 100)

    for policy in REPLACEMENT_POLICIES:
        print()
        print(f"REPLACEMENT POLICY: {policy}")

        print(
            f"{'Ways':<10}{'Hits':<10}{'Misses':<10}"
            f"{'Hit Rate':<15}{'Miss Rate':<15}"
            f"{'Median ns/access':<20}"
        )

        for associativity in CONFIGURATIONS:
            result = benchmark_cache(
                addresses,
                associativity,
                policy
            )

            print(
                f"{result['associativity']:<10}"
                f"{result['hits']:<10}"
                f"{result['misses']:<10}"
                f"{result['hit_rate']:<15.2%}"
                f"{result['miss_rate']:<15.2%}"
                f"{result['median_ns_per_access']:<20.2f}"
            )

            results.append({
                "workload": workload_name,
                **result
            })

    return results


def save_results(results):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "workload",
        "replacement_policy",
        "associativity",
        "hits",
        "misses",
        "hit_rate",
        "miss_rate",
        "median_ns_per_access"
    ]

    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"\nBenchmark results saved to: {CSV_FILE}")
    print(f"Total configurations recorded: {len(results)}")


def main():
    workloads = {
        "Sequential": sequential_workload(64, BLOCK_SIZE),
        "Repeated": repeated_workload(256, 4, BLOCK_SIZE),
        "Conflict": conflict_workload(64, TOTAL_LINES, BLOCK_SIZE)
    }

    print("CACHE REPLACEMENT POLICY COMPARISON")
    print(f"Total cache lines: {TOTAL_LINES}")
    print(f"Block size: {BLOCK_SIZE} bytes")
    print(f"Replacement policies: {', '.join(REPLACEMENT_POLICIES)}")
    print(f"Associativity levels: {CONFIGURATIONS}")
    print(f"Random seed: {RANDOM_SEED}")
    print(f"Timing trials: {TRIALS}")
    print(f"Warm-up rounds: {WARMUP_ROUNDS}")
    print(f"Timed repetitions per trial: {TIMED_ROUNDS}")

    all_results = []

    for name, addresses in workloads.items():
        all_results.extend(run_experiment(name, addresses))

    save_results(all_results)


if __name__ == "__main__":
    main()
