import argparse
import csv
import random
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.set_associative_cache import SetAssociativeCache


ROOT = Path(__file__).resolve().parents[2]
C_BENCHMARK = ROOT / "c_src" / "cache_benchmark.exe"
DEFAULT_OUTPUT = ROOT / "benchmarks" / "cross_language" / "results.csv"

SETS = 64
WAYS = 4
BLOCK_SIZE = 64
SEED = 42


def generate_traces(accesses):
    rng = random.Random(SEED)

    sequential = [i * BLOCK_SIZE for i in range(accesses)]

    repeated = [
        (i % 128) * BLOCK_SIZE
        for i in range(accesses)
    ]

    mixed = []
    for _ in range(accesses):
        if rng.random() < 0.8:
            block = rng.randrange(64)
        else:
            block = rng.randrange(4096)

        mixed.append(block * BLOCK_SIZE)

    return {
        "sequential": sequential,
        "repeated": repeated,
        "mixed_locality": mixed,
    }


def run_python(trace, policy):
    cache = SetAssociativeCache(
        number_of_sets=SETS,
        associativity=WAYS,
        block_size=BLOCK_SIZE,
        replacement_policy=policy,
        random_seed=SEED,
    )

    start = time.perf_counter_ns()

    for address in trace:
        cache.access(address)

    elapsed = time.perf_counter_ns() - start

    return elapsed, cache.hits, cache.misses


def run_c(trace_text, policy):
    result = subprocess.run(
        [
            str(C_BENCHMARK),
            str(SETS),
            str(WAYS),
            str(BLOCK_SIZE),
            policy,
        ],
        input=trace_text,
        text=True,
        capture_output=True,
        check=True,
        cwd=ROOT,
    )

    values = {}
    for line in result.stdout.splitlines():
        key, value = line.split("=", 1)
        values[key] = int(value)

    return (
        values["ELAPSED_NS"],
        values["HITS"],
        values["MISSES"],
    )


def benchmark_trace(name, trace, policy, trials, warmups):
    trace_text = "".join(f"{address}\n" for address in trace)

    for _ in range(warmups):
        run_python(trace, policy)
        run_c(trace_text, policy)

    python_times = []
    c_times = []

    expected_hits = None
    expected_misses = None

    for trial in range(trials):
        python_ns, python_hits, python_misses = run_python(
            trace, policy
        )

        c_ns, c_hits, c_misses = run_c(
            trace_text, policy
        )

        if (python_hits, python_misses) != (c_hits, c_misses):
            raise RuntimeError(
                f"Results differ for {name}/{policy}: "
                f"Python={python_hits}/{python_misses}, "
                f"C={c_hits}/{c_misses}"
            )

        if expected_hits is None:
            expected_hits = python_hits
            expected_misses = python_misses

        python_times.append(python_ns)
        c_times.append(c_ns)

        print(
            f"  Trial {trial + 1}/{trials}: "
            f"Python {python_ns:,} ns | C {c_ns:,} ns"
        )

    python_median = statistics.median(python_times)
    c_median = statistics.median(c_times)

    speedup = python_median / c_median if c_median else 0

    return {
        "workload": name,
        "policy": policy,
        "accesses": len(trace),
        "sets": SETS,
        "associativity": WAYS,
        "block_size": BLOCK_SIZE,
        "python_median_ns": int(python_median),
        "c_median_ns": int(c_median),
        "c_speedup_vs_python": round(speedup, 3),
        "hits": expected_hits,
        "misses": expected_misses,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Compare Python and C cache simulator performance."
    )

    parser.add_argument("--accesses", type=int, default=200000)
    parser.add_argument("--trials", type=int, default=5)
    parser.add_argument("--warmups", type=int, default=1)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)

    args = parser.parse_args()

    if args.accesses < 1 or args.trials < 1 or args.warmups < 0:
        parser.error("Accesses and trials must be positive; warmups cannot be negative.")

    if not C_BENCHMARK.exists():
        raise FileNotFoundError(
            f"C benchmark executable not found: {C_BENCHMARK}"
        )

    traces = generate_traces(args.accesses)
    results = []

    print("Python vs C cache simulator benchmark")
    print(f"Accesses per workload: {args.accesses:,}")
    print(f"Trials: {args.trials}")
    print(f"Warmups: {args.warmups}")
    print(f"Configuration: {SETS} sets, {WAYS} ways, {BLOCK_SIZE}-byte blocks")
    print()

    for workload_name, trace in traces.items():
        for policy in ("LRU", "FIFO"):
            print(f"Benchmarking {workload_name} / {policy}")

            result = benchmark_trace(
                workload_name,
                trace,
                policy,
                args.trials,
                args.warmups,
            )

            results.append(result)

            print(
                f"  Median speedup: "
                f"{result['c_speedup_vs_python']}x\n"
            )

    args.output.parent.mkdir(parents=True, exist_ok=True)

    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys(),
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"Results saved to: {args.output}")


if __name__ == "__main__":
    main()