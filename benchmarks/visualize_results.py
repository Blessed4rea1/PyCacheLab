
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = PROJECT_ROOT / "results" / "benchmark_results.csv"
OUTPUT_DIR = PROJECT_ROOT / "results" / "plots"

WORKLOAD_ORDER = ["Sequential", "Repeated", "Conflict"]
POLICY_ORDER = ["LRU", "FIFO", "RANDOM"]
ASSOCIATIVITY_ORDER = [1, 2, 4, 8]


def load_results():
    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"Benchmark CSV not found: {CSV_FILE}"
        )

    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError("The benchmark CSV contains no results.")

    required_fields = {
        "workload",
        "replacement_policy",
        "associativity",
        "hit_rate",
        "miss_rate",
        "median_ns_per_access"
    }

    if not required_fields.issubset(rows[0].keys()):
        raise ValueError(
            "The CSV does not contain all required benchmark fields."
        )

    return rows


def create_chart(rows, metric, ylabel, title, filename,
                 percentage=False):
    results = {}

    for row in rows:
        key = (
            row["workload"],
            row["replacement_policy"],
            int(row["associativity"])
        )

        if key in results:
            raise ValueError(f"Duplicate benchmark result: {key}")

        results[key] = float(row[metric])

    categories = [
        (workload, ways)
        for workload in WORKLOAD_ORDER
        for ways in ASSOCIATIVITY_ORDER
    ]

    for workload, ways in categories:
        for policy in POLICY_ORDER:
            key = (workload, policy, ways)

            if key not in results:
                raise ValueError(
                    f"Missing benchmark result: "
                    f"{workload}, {policy}, {ways}-way"
                )

    x_positions = list(range(len(categories)))
    bar_width = 0.25

    figure, axis = plt.subplots(figsize=(15, 7))

    for policy_index, policy in enumerate(POLICY_ORDER):
        values = []

        for workload, ways in categories:
            value = results[(workload, policy, ways)]

            if percentage:
                value *= 100

            values.append(value)

        offset = (
            policy_index - (len(POLICY_ORDER) - 1) / 2
        ) * bar_width

        axis.bar(
            [position + offset for position in x_positions],
            values,
            bar_width,
            label=policy
        )

    labels = [
        f"{workload}\n{ways}-way"
        for workload, ways in categories
    ]

    axis.set_xticks(x_positions, labels)
    axis.set_xlabel("Workload and Cache Associativity")
    axis.set_ylabel(ylabel)
    axis.set_title(title)
    axis.legend(title="Replacement Policy")
    axis.grid(axis="y", alpha=0.25)
    axis.set_axisbelow(True)

    if percentage:
        axis.set_ylim(0, 110)

    figure.tight_layout()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / filename
    figure.savefig(output_file, dpi=150, bbox_inches="tight")
    plt.close(figure)

    print(f"Chart saved: {output_file}")


def main():
    rows = load_results()

    create_chart(
        rows,
        "hit_rate",
        "Hit Rate (%)",
        "Cache Hit Rate: LRU vs FIFO vs Random",
        "replacement_policy_hit_rate.png",
        percentage=True
    )

    create_chart(
        rows,
        "miss_rate",
        "Miss Rate (%)",
        "Cache Miss Rate: LRU vs FIFO vs Random",
        "replacement_policy_miss_rate.png",
        percentage=True
    )

    create_chart(
        rows,
        "median_ns_per_access",
        "Median Time per Access (ns)",
        "Cache Access Time: LRU vs FIFO vs Random",
        "replacement_policy_access_time.png"
    )

    print("\nAll replacement policy comparison charts generated successfully.")


if __name__ == "__main__":
    main()
