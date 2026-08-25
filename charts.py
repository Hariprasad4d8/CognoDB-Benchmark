import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


RESULTS_FILE = "results.csv"


workloads = []
p50_values = []
p95_values = []
result_counts = []


with open(RESULTS_FILE, "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        workloads.append(row["workload"])

        if row["status"] == "success":

            p50_values.append(float(row["p50_ms"]))
            p95_values.append(float(row["p95_ms"]))

            try:
                result_counts.append(float(row["result"]))
            except ValueError:
                result_counts.append(0)

        else:
            # 3-Hop timed out
            p50_values.append(0)
            p95_values.append(0)
            result_counts.append(0)


# -------------------------------
# P50 LATENCY
# -------------------------------

plt.figure(figsize=(12, 6))

plt.bar(workloads, p50_values)

plt.title("CognoDB Benchmark - P50 Latency")
plt.xlabel("Workload")
plt.ylabel("Latency (ms)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("p50_latency.png", dpi=300)

plt.close()


# -------------------------------
# P95 LATENCY
# -------------------------------

plt.figure(figsize=(12, 6))

plt.bar(workloads, p95_values)

plt.title("CognoDB Benchmark - P95 Latency")
plt.xlabel("Workload")
plt.ylabel("Latency (ms)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("p95_latency.png", dpi=300)

plt.close()


# -------------------------------
# RESULT COUNT
# -------------------------------

plt.figure(figsize=(12, 6))

plt.bar(workloads, result_counts)

plt.title("CognoDB Benchmark - Result Count")
plt.xlabel("Workload")
plt.ylabel("Results / Value")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("result_counts.png", dpi=300)

plt.close()


print()
print("Charts generated successfully!")
print()
print("1. p50_latency.png")
print("2. p95_latency.png")
print("3. result_counts.png")