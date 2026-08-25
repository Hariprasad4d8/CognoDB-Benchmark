import os
import time
import statistics

from dotenv import load_dotenv
from neo4j import GraphDatabase
from neo4j.exceptions import (
    Neo4jError,
    ServiceUnavailable,
)


load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

NODE_ID = 12345

WARMUP_RUNS = 5
BENCHMARK_RUNS = 30

QUERY = """
MATCH (p:Person {id: $node_id})
      -[:TRUSTS]->()
      -[:TRUSTS]->()
      -[:TRUSTS]->(neighbor)
RETURN neighbor.id AS id
"""


def create_driver():
    return GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )


def run_query(driver):
    try:
        with driver.session() as session:

            start = time.perf_counter()

            result = session.run(
                QUERY,
                node_id=NODE_ID
            )

            rows = list(result)

            end = time.perf_counter()

            latency = (end - start) * 1000

            return {
                "status": "success",
                "latency": latency,
                "results": len(rows)
            }

    except ServiceUnavailable as e:

        return {
            "status": "connection_error",
            "error": str(e)
        }

    except Neo4jError as e:

        return {
            "status": "query_error",
            "error": str(e)
        }

    except Exception as e:

        return {
            "status": "other_error",
            "error": str(e)
        }


driver = create_driver()

try:

    # ----------------------------------------
    # CONNECTIVITY CHECK
    # ----------------------------------------

    print("Checking database connectivity...")

    try:

        driver.verify_connectivity()

        print("CONNECTED SUCCESSFULLY")

    except Exception as e:

        print("Initial connection failed.")
        print(f"Error: {e}")

        driver.close()

        print("Retrying connection...")

        time.sleep(2)

        driver = create_driver()

        driver.verify_connectivity()

        print("CONNECTED SUCCESSFULLY ON RETRY")

    # ----------------------------------------
    # WARM-UP
    # ----------------------------------------

    print("\n3-Hop Traversal Benchmark")
    print("-------------------------")

    print("\nRunning warm-up...")

    warmup_success = False

    for i in range(WARMUP_RUNS):

        result = run_query(driver)

        status = result["status"]

        if status == "success":

            warmup_success = True

            print(
                f"Warm-up {i + 1}/{WARMUP_RUNS}: "
                f"{result['latency']:.3f} ms "
                f"({result['results']} results)"
            )

        else:

            print(
                f"Warm-up {i + 1}/{WARMUP_RUNS}: "
                f"{status}"
            )

            print(
                result.get("error", "")
            )

    # ----------------------------------------
    # BENCHMARK
    # ----------------------------------------

    print("\nRunning benchmark...")

    latencies = []

    result_count = None

    query_errors = 0
    connection_errors = 0
    other_errors = 0

    for i in range(BENCHMARK_RUNS):

        result = run_query(driver)

        status = result["status"]

        if status == "success":

            latencies.append(
                result["latency"]
            )

            result_count = result["results"]

            print(
                f"Run {i + 1}/{BENCHMARK_RUNS}: "
                f"{result['latency']:.3f} ms "
                f"({result['results']} results)"
            )

        elif status == "connection_error":

            connection_errors += 1

            print(
                f"Run {i + 1}/{BENCHMARK_RUNS}: "
                "CONNECTION ERROR"
            )

        elif status == "query_error":

            query_errors += 1

            print(
                f"Run {i + 1}/{BENCHMARK_RUNS}: "
                "QUERY ERROR"
            )

        else:

            other_errors += 1

            print(
                f"Run {i + 1}/{BENCHMARK_RUNS}: "
                "OTHER ERROR"
            )

    # ----------------------------------------
    # FINAL RESULTS
    # ----------------------------------------

    print("\n")
    print("3-Hop Traversal Benchmark Results")
    print("----------------------------------")

    print(f"Node ID: {NODE_ID}")

    print(
        f"Runs requested: {BENCHMARK_RUNS}"
    )

    print(
        f"Successful runs: {len(latencies)}"
    )

    print(
        f"Connection errors: {connection_errors}"
    )

    print(
        f"Query errors: {query_errors}"
    )

    print(
        f"Other errors: {other_errors}"
    )

    if result_count is not None:

        print(
            f"Results returned: {result_count}"
        )

    if latencies:

        latencies.sort()

        p50 = statistics.median(latencies)

        p95_index = max(
            0,
            int(0.95 * len(latencies)) - 1
        )

        p99_index = max(
            0,
            int(0.99 * len(latencies)) - 1
        )

        p95 = latencies[p95_index]

        p99 = latencies[p99_index]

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

    else:

        print("P50: N/A")
        print("P95: N/A")
        print("P99: N/A")
        print("Min: N/A")
        print("Max: N/A")

finally:

    driver.close()

    print("\nDatabase connection closed.")