import os

from dotenv import load_dotenv
from neo4j import GraphDatabase


load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")


if not URI or not USERNAME or not PASSWORD:
    raise ValueError("CognoDB credentials are missing from .env")


driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


try:
    driver.verify_connectivity()
    print("Connected to CognoDB successfully!")

    with driver.session() as session:
        result = session.run("RETURN 1 AS test")
        record = result.single()

        print("Test query result:", record["test"])

finally:
    driver.close()    
