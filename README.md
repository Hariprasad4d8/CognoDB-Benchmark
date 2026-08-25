\# CognoDB Cloud Benchmark



A reproducible performance benchmark for \*\*CognoDB Cloud\*\* using graph traversal, lookup, relationship, and aggregation workloads.



This project evaluates the performance of CognoDB Cloud across different graph query patterns using the \*\*Epinions social network dataset\*\*. Benchmark results are collected using Python, analyzed using latency percentiles, and visualized using Matplotlib.



\---



\## Overview



The benchmark evaluates CognoDB Cloud using the following graph database workloads:



\- Point Lookup

\- 1-Hop Traversal

\- 2-Hop Traversal

\- 3-Hop Traversal

\- Count Neighbors

\- Filtered Neighbor Traversal

\- Reverse 1-Hop Traversal

\- Reverse 2-Hop Traversal

\- Relationship Existence

\- Degree Aggregation



The benchmark records query execution latency and result information and provides statistical analysis using P50 and P95 latency measurements.



\---



\## Objectives



The primary objectives of this project are to:



\- Measure graph query latency on CognoDB Cloud.

\- Evaluate the effect of traversal depth on query performance.

\- Compare forward and reverse traversal performance.

\- Analyze query result cardinality.

\- Identify workloads with high latency.

\- Detect workloads that exceed the database execution deadline.

\- Generate reproducible benchmark reports and visualizations.



\---



\## Dataset



The benchmark uses the \*\*Epinions social network dataset\*\*.



\### Dataset File



```text

data/soc-Epinions1.txt

