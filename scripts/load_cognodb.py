import os
import time

from dotenv import load_dotenv
from neo4j import GraphDatabase


# Load credentials from .env
load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "soc-Epinions1.txt"
)

BATCH_SIZE = 5000


if not URI or not USERNAME or not PASSWORD:
    raise ValueError("CognoDB credentials are missing from .env")


def load_data():
    driver = GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )

    try:
        driver.verify_connectivity()
        print("Connected to CognoDB!")

        start_time = time.perf_counter()

        with driver.session() as session:

            # Create a uniqueness constraint for Person IDs.
            session.run("""
                CREATE CONSTRAINT person_id_unique IF NOT EXISTS
                FOR (p:Person)
                REQUIRE p.id IS UNIQUE
            """).consume()

            print("Constraint created/verified.")

            # Read the dataset
            edges = []

            with open(DATA_FILE, "r", encoding="utf-8") as file:

                for line in file:

                    # Ignore comments/header lines
                    if line.startswith("#"):
                        continue

                    parts = line.strip().split()

                    if len(parts) != 2:
                        continue

                    source = int(parts[0])
                    target = int(parts[1])

                    edges.append({
                        "source": source,
                        "target": target
                    })

                    # Send a batch
                    if len(edges) >= BATCH_SIZE:

                        session.run("""
                            UNWIND $edges AS edge

                            MERGE (source:Person {id: edge.source})
                            MERGE (target:Person {id: edge.target})

                            MERGE (source)-[:TRUSTS]->(target)
                        """, edges=edges).consume()

                        print(f"Loaded {len(edges)} edges in current batch.")

                        edges.clear()

                # Load remaining edges
                if edges:

                    session.run("""
                        UNWIND $edges AS edge

                        MERGE (source:Person {id: edge.source})
                        MERGE (target:Person {id: edge.target})

                        MERGE (source)-[:TRUSTS]->(target)
                    """, edges=edges).consume()

                    print(f"Loaded final {len(edges)} edges.")

            end_time = time.perf_counter()

            print("\nData loading completed!")
            print(f"Load time: {end_time - start_time:.2f} seconds")

            # Verify counts
            node_count = session.run("""
                MATCH (p:Person)
                RETURN count(p) AS count
            """).single()["count"]

            relationship_count = session.run("""
                MATCH ()-[r:TRUSTS]->()
                RETURN count(r) AS count
            """).single()["count"]

            print(f"Nodes loaded: {node_count}")
            print(f"Relationships loaded: {relationship_count}")

    finally:
        driver.close()


if __name__ == "__main__":
    load_data()