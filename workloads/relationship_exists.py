import os
import time
import statistics

from dotenv import load_dotenv
from neo4j import GraphDatabase


load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

SOURCE_ID = 12345
TARGET_ID = 0

WARMUP_RUNS = 5
BENCHMARK_RUNS = 30

QUERY = """
MATCH (source:Person {id: $source_id})
      -[:TRUSTS]->
      (target:Person {id: $target_id})
RETURN count(*) > 0 AS exists
"""


driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


def run_query(session):

    result = session.run(
        QUERY,
        source_id=SOURCE_ID,
        target_id=TARGET_ID
    )

    record = result.single()

    return record["exists"] if record else False


try:

    driver.verify_connectivity()

    with driver.session() as session:

        # Warm-up
        for _ in range(WARMUP_RUNS):
            run_query(session)

        # Benchmark
        latencies = []

        relationship_exists = None

        for _ in range(BENCHMARK_RUNS):

            start = time.perf_counter()

            result = run_query(session)

            end = time.perf_counter()

            relationship_exists = result

            latency_ms = (
                end - start
            ) * 1000

            latencies.append(latency_ms)

        latencies.sort()

        p50 = statistics.median(latencies)

        p95_index = (
            int(0.95 * len(latencies)) - 1
        )

        p99_index = (
            int(0.99 * len(latencies)) - 1
        )

        p95 = latencies[p95_index]
        p99 = latencies[p99_index]

        print("\nRelationship Existence Benchmark")
        print("--------------------------------")

        print(
            f"Runs: {BENCHMARK_RUNS}"
        )

        print(
            f"Source ID: {SOURCE_ID}"
        )

        print(
            f"Target ID: {TARGET_ID}"
        )

        print(
            f"Relationship exists: {relationship_exists}"
        )

        print(
            f"P50: {p50:.3f} ms"
        )

        print(
            f"P95: {p95:.3f} ms"
        )

        print(
            f"P99: {p99:.3f} ms"
        )

        print(
            f"Min: {min(latencies):.3f} ms"
        )

        print(
            f"Max: {max(latencies):.3f} ms"
        )

finally:

    driver.close()