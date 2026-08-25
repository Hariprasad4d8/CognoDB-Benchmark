\# CognoDB Benchmark



A reproducible benchmark suite for evaluating graph database query

performance using the Neo4j-compatible CognoDB database.



\---



\## 1. Objective



The purpose of this benchmark is to measure the performance of common

graph database operations against CognoDB.



The benchmark evaluates:



\- Point lookups

\- Forward graph traversal

\- Multi-hop traversal

\- Reverse traversal

\- Neighbor counting

\- Filtered traversal

\- Relationship existence checks

\- Degree aggregation



Performance is measured using:



\- P50 latency

\- P95 latency

\- P99 latency

\- Minimum latency

\- Maximum latency

\- Result count



\---



\## 2. Environment



\### Database



CognoDB



\### Driver



Neo4j Python Driver



\### Language



Python



\### Python Version



Python 3.14.6



\### Benchmark Configuration



\- Warm-up runs: 5

\- Benchmark runs: 30

\- Test node ID: 12345



\---



\## 3. Project Structure



```text

CognoDB-Benchmark/

│

├── workloads/

│   ├── point\_lookup.py

│   ├── onehop.py

│   ├── twohop.py

│   ├── threehop.py

│   ├── count\_neighbors.py

│   ├── filtered\_neighbors.py

│   ├── reverse\_onehop.py

│   ├── reverse\_twohop.py

│   ├── relationship\_exists.py

│   └── degree.py

│

├── results.csv

├── analysis.py

├── charts.py

│

├── p50\_latency.png

├── p95\_latency.png

└── result\_counts.png

│

└── README.md

