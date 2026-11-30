import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = PROJECT_ROOT / "results" / "benchmark_results.csv"
OUTPUT_DIR = PROJECT_ROOT / "results" / "plots"

WORKLOAD_ORDER = ["Sequential", "Repeated", "Conflict"]


def load_results():
    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"Benchmark CSV not found: {CSV_FILE}"
        )

    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError("The benchmark CSV contains no results.")

    return rows


def create_chart(rows, metric, ylabel, title, filename, percentage=False):
    workloads = [
        name for name in WORKLOAD_ORDER
        if any(row["workload"] == name for row in rows)
    ]

    associativities = sorted({
        int(row["associativity"]) for row in rows
    })

    x_positions = list(range(len(associativities)))
    bar_width = 0.8 / len(workloads)

    figure, axis = plt.subplots(figsize=(10, 6))

    for workload_index, workload in enumerate(workloads):
        values = []

        for ways in associativities:
            matching_rows = [
                row for row in rows
                if row["workload"] == workload
                and int(row["associativity"]) == ways
            ]

            if not matching_rows:
                raise ValueError(
                    f"Missing result: {workload}, {ways}-way"
                )

            value = float(matching_rows[0][metric])

            if percentage:
                value *= 100

            values.append(value)

        offset = (
            workload_index - (len(workloads) - 1) / 2
        ) * bar_width

        bars = axis.bar(
            [position + offset for position in x_positions],
            values,
            bar_width,
            label=workload
        )

        axis.bar_label(
            bars,
            fmt="%.1f",
            padding=3,
            fontsize=8
        )

    axis.set_xticks(
        x_positions,
        [f"{ways}-way" for ways in associativities]
    )

    axis.set_xlabel("Cache Associativity")
    axis.set_ylabel(ylabel)
    axis.set_title(title)
    axis.legend(title="Workload")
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
        "Cache Hit Rate by Associativity",
        "hit_rate_comparison.png",
        percentage=True
    )

    create_chart(
        rows,
        "miss_rate",
        "Miss Rate (%)",
        "Cache Miss Rate by Associativity",
        "miss_rate_comparison.png",
        percentage=True
    )

    create_chart(
        rows,
        "median_ns_per_access",
        "Median Time per Access (ns)",
        "Cache Access Time by Associativity",
        "median_access_time.png"
    )

    print("\nAll benchmark charts generated successfully.")


if __name__ == "__main__":
    main()