# Distributed Single-Scan Spark (DS3 / DSSS)

PySpark implementation of the **DS3 (Distributed Single-Scan)** algorithm for frequent itemset mining, applied to large-scale particle physics and machine learning benchmark datasets. The algorithm discovers frequent 1-itemsets and 2-itemsets in a single distributed scan of the data.

## Use Case

Frequent itemset mining at scale — finding feature co-occurrence patterns in high-dimensional datasets too large for single-machine approaches. Applied here to the **HIGGS** particle physics dataset and the **Otto Group Product Classification** dataset as research paper benchmarks.

## Algorithm Details

The **DSSS (Distributed Single-Scan)** algorithm:
1. **Partitioning:** Distributes data across Spark worker nodes.
2. **Local Scanning:** Each partition scans locally for candidate 1-itemsets and 2-itemsets.
3. **Global Aggregation:** Local counts are aggregated globally using PySpark's `reduceByKey`.
4. **Filtering:** Items and pairs exceeding the predefined support threshold are output as frequent itemsets.

This methodology achieves full coverage in **one single pass** over the dataset, effectively avoiding the multi-pass overhead characteristic of the Apriori algorithm, while remaining exact rather than approximate.

## Datasets

| Dataset | Description | Size |
|---|---|---|
| HIGGS | Particle physics signal/background classification features | ~11M rows |
| Otto Group | E-commerce product feature counts | ~62K rows |

## Tech Stack

| Layer | Tools |
|---|---|
| Distributed Computing | Apache Spark (PySpark) |
| Language | Python 3 |
| Data Format | CSV |
| Algorithm | DS3 / DSSS frequent itemset mining |

## Prerequisites

- Apache Spark 3.x with PySpark
- Python 3.7 or higher
- Sufficient memory for the HIGGS dataset (~6–8 GB RAM recommended for local mode)

## Installation

```bash
pip install pyspark
```

Or use an existing Spark cluster / cloud environment (Databricks, Google Colab with Spark, etc.).

## Running

```bash
# Run DSSS on HIGGS dataset with k=2 itemsets
spark-submit DS3/scripts/run_dsss_higgs_k2.py

# Or run directly with Python if PySpark is in the path
python DS3/scripts/run_dsss_higgs_k2.py
```

Support thresholds are configured inside the script (range: 0.001 – 0.005). Edit the `SUPPORT_THRESHOLDS` list to adjust.

## Project Structure

```
distributed-single-scan-spark/
└── DS3/
    ├── scripts/
    │   └── run_dsss_higgs_k2.py    # Main DSSS script for HIGGS dataset, k=2 itemsets
    └── data/                        # Place dataset CSV files here
```

## Output & Results

For each support threshold, the script outputs:
- Count of frequent 1-itemsets found
- Count of frequent 2-itemsets found
- Execution time per threshold

Results demonstrate how support threshold affects the number of discovered frequent itemsets and runtime on large-scale data.

## Notes

- The HIGGS dataset must be downloaded separately from the [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets/HIGGS) and placed in the `DS3/data/` directory
- Running in Spark local mode (`local[*]`) works but is slower; a multi-node cluster or cloud Spark instance is recommended for full dataset runs
- The algorithm is designed for binary/discretised feature data — continuous features should be binned before running
- Support threshold selection significantly affects runtime: lower thresholds produce more itemsets and take longer
