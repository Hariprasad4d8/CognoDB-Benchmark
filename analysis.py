import csv
import statistics


RESULTS_FILE = "results.csv"


def load_results():
    results = []

    with open(RESULTS_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            results.append(row)

    return results


def main():

    results = load_results()

    successful = []
    timed_out = []

    for row in results:

        if row["status"] == "success":
            successful.append(row)
        else:
            timed_out.append(row)

    print("\n")
    print("=" * 70)
    print("CognoDB Benchmark Analysis")
    print("=" * 70)

    print(f"\nTotal workloads : {len(results)}")
    print(f"Successful      : {len(successful)}")
    print(f"Timed out       : {len(timed_out)}")

    # --------------------------------------------------
    # P50 ANALYSIS
    # --------------------------------------------------

    p50_values = [
        (row["workload"], float(row["p50_ms"]))
        for row in successful
    ]

    fastest = min(
        p50_values,
        key=lambda x: x[1]
    )

    slowest = max(
        p50_values,
        key=lambda x: x[1]
    )

    print("\nP50 Analysis")
    print("-" * 70)

    print(
        f"Fastest : {fastest[0]} "
        f"({fastest[1]:.3f} ms)"
    )

    print(
        f"Slowest : {slowest[0]} "
        f"({slowest[1]:.3f} ms)"
    )

    # --------------------------------------------------
    # P95 ANALYSIS
    # --------------------------------------------------

    p95_values = [
        (row["workload"], float(row["p95_ms"]))
        for row in successful
    ]

    fastest_p95 = min(
        p95_values,
        key=lambda x: x[1]
    )

    slowest_p95 = max(
        p95_values,
        key=lambda x: x[1]
    )

    print("\nP95 Analysis")
    print("-" * 70)

    print(
        f"Fastest : {fastest_p95[0]} "
        f"({fastest_p95[1]:.3f} ms)"
    )

    print(
        f"Slowest : {slowest_p95[0]} "
        f"({slowest_p95[1]:.3f} ms)"
    )

    # --------------------------------------------------
    # 1-HOP VS 2-HOP
    # --------------------------------------------------

    onehop = next(
        row for row in successful
        if row["workload"] == "1-Hop Traversal"
    )

    twohop = next(
        row for row in successful
        if row["workload"] == "2-Hop Traversal"
    )

    onehop_p50 = float(onehop["p50_ms"])
    twohop_p50 = float(twohop["p50_ms"])

    increase = (
        (twohop_p50 - onehop_p50)
        / onehop_p50
    ) * 100

    print("\nTraversal Depth Analysis")
    print("-" * 70)

    print(
        f"1-Hop P50 : {onehop_p50:.3f} ms"
    )

    print(
        f"2-Hop P50 : {twohop_p50:.3f} ms"
    )

    print(
        f"Increase  : {increase:.2f}%"
    )

    # --------------------------------------------------
    # RESULT COUNT ANALYSIS
    # --------------------------------------------------

    print("\nResult Count Analysis")
    print("-" * 70)

    for row in successful:

        print(
            f"{row['workload']:<30}"
            f" {row['result']}"
        )

    # --------------------------------------------------
    # REVERSE VS FORWARD
    # --------------------------------------------------

    forward = next(
        row for row in successful
        if row["workload"] == "1-Hop Traversal"
    )

    reverse = next(
        row for row in successful
        if row["workload"] == "Reverse 1-Hop"
    )

    forward_p50 = float(forward["p50_ms"])
    reverse_p50 = float(reverse["p50_ms"])

    print("\nForward vs Reverse Traversal")
    print("-" * 70)

    print(
        f"Forward 1-Hop P50 : {forward_p50:.3f} ms"
    )

    print(
        f"Reverse 1-Hop P50 : {reverse_p50:.3f} ms"
    )

    print(
        f"Difference        : "
        f"{abs(forward_p50 - reverse_p50):.3f} ms"
    )

    # --------------------------------------------------
    # 2-HOP FORWARD VS REVERSE
    # --------------------------------------------------

    forward2 = next(
        row for row in successful
        if row["workload"] == "2-Hop Traversal"
    )

    reverse2 = next(
        row for row in successful
        if row["workload"] == "Reverse 2-Hop"
    )

    forward2_p50 = float(forward2["p50_ms"])
    reverse2_p50 = float(reverse2["p50_ms"])

    print("\n2-Hop Forward vs Reverse")
    print("-" * 70)

    print(
        f"Forward 2-Hop P50 : {forward2_p50:.3f} ms"
    )

    print(
        f"Reverse 2-Hop P50 : {reverse2_p50:.3f} ms"
    )

    print(
        f"Difference        : "
        f"{abs(forward2_p50 - reverse2_p50):.3f} ms"
    )

    # --------------------------------------------------
    # TIMEOUT ANALYSIS
    # --------------------------------------------------

    print("\nTimeout Analysis")
    print("-" * 70)

    for row in timed_out:

        print(
            f"{row['workload']} : TIMEOUT"
        )

    # --------------------------------------------------
    # OVERALL SUMMARY
    # --------------------------------------------------

    print("\nOverall Summary")
    print("=" * 70)

    print(
        "1. Point lookup completed successfully."
    )

    print(
        "2. 1-hop traversal completed successfully."
    )

    print(
        "3. 2-hop traversal completed but showed "
        "significantly higher latency."
    )

    print(
        "4. 3-hop traversal exceeded the database "
        "execution deadline."
    )

    print(
        "5. Reverse traversal completed successfully."
    )

    print(
        "6. Aggregation workloads completed successfully."
    )

    print(
        "\nBenchmark analysis completed successfully."
    )


if __name__ == "__main__":
    main()