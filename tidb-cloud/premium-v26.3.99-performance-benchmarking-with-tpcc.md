---
title: TiDB Cloud Premium TPC-C Performance Report for TiDB-X-CLOUD.202603.1
summary: Explore the TPC-C test environment, procedures, and performance results for TiDB Cloud Premium running TiDB-X-CLOUD.202603.1.
---

# TiDB Cloud Premium TPC-C Performance Report for TiDB-X-CLOUD.202603.1

This document provides the TPC-C performance test steps and results for TiDB Cloud Premium running TiDB-X-CLOUD.202603.1.

## Test overview

These tests demonstrate the TPC-C performance of TiDB Cloud Premium running TiDB-X-CLOUD.202603.1 in online transaction processing (OLTP) scenarios.

## Test environment

### TiDB cluster

The tests were conducted on a TiDB Cloud Premium cluster with the following settings:

- Cluster version: TiDB-X-CLOUD.202603.1
- Cloud provider and region: AWS (us-west-2)
- initialRCU/Maximum RCU: 500000
- Cluster configuration:

    | Node type | Node size | Instance family | Node quantity | Node storage |
    | --- | --- | --- | --- | --- |
    | TiDB | 16 vCPU, 32 GB | m8g | 2 | N/A |
    | TiKV | 16 vCPU, 64 GB | m8g | 3 | 500 GB |
    | PD | 4 vCPU, 8 GB | c8g | 3 | N/A |

For the 400-thread test, the cluster used four TiDB nodes. The 100-thread and 200-thread tests used two TiDB nodes.

### Parameter configuration

For each workload, the system variable [`tidb_session_plan_cache_size`](/system-variables.md#tidb_session_plan_cache_size-new-in-v710) was set to `1000`:

```sql
SET GLOBAL tidb_session_plan_cache_size = 1000;
```

### Benchmark executor

The benchmark executor sends SQL queries to the TiDB cluster. The executor used in these tests was a single machine with 12 vCPUs and 24 GB of memory.

## Test steps

The tests used [go-tpc](https://github.com/pingcap/go-tpc) with 1,000 warehouses.

Before running the benchmark commands, use the following command in Bash on the benchmark executor to read the database password into the `PASSWORD` variable without shell interpretation. Run the benchmark commands in the same shell, keeping `"${PASSWORD}"` quoted.

```shell
IFS= read -r -s -p "Enter database password: " PASSWORD
printf '\n'
```

1. In the [TiDB Cloud console](https://tidbcloud.com/), create a TiDB Cloud Premium cluster that meets the [test environment](#test-environment) requirements.
2. On the benchmark executor, connect to the cluster and create an empty database named `tpcc`.

    ```sql
    CREATE DATABASE tpcc;
    ```

3. Install go-tpc on the benchmark executor:

    ```shell
    curl --proto '=https' --tlsv1.2 -sSf https://raw.githubusercontent.com/pingcap/go-tpc/master/install.sh | sh
    ```

4. Run the following command to generate 1,000 warehouses in the `tpcc` database. Set `${HOST}` to your cluster host and `${PREPARE_THREADS}` to the number of threads to use for loading data. Use the `PASSWORD` variable set earlier.

    ```shell
    go-tpc tpcc --host "${HOST}" -P 4000 --warehouses 1000 prepare -D tpcc -T "${PREPARE_THREADS}" -p "${PASSWORD}" --use-clustered-index=true
    ```

    The `--use-clustered-index=true` option explicitly creates clustered primary keys, matching the index type used in the reported tests. This option is enabled by default in go-tpc, so no additional `tidb_enable_clustered_index` setting is required. Let data preparation and its consistency checks complete before proceeding.

    The reported tests restored a pre-generated 1,000-warehouse dataset using BR in the internal benchmark environment. The `prepare` command provides a customer-accessible way to generate a dataset with the same warehouse count and clustered primary keys; it does not reproduce the original backup.

5. Collect statistics for the test tables, and warm up the cluster. In a SQL connection to the cluster, run:

    ```sql
    USE tpcc;
    ANALYZE TABLE customer;
    ANALYZE TABLE district;
    ANALYZE TABLE history;
    ANALYZE TABLE item;
    ANALYZE TABLE new_order;
    ANALYZE TABLE order_line;
    ANALYZE TABLE orders;
    ANALYZE TABLE stock;
    ANALYZE TABLE warehouse;
    ```

6. Run the following command to stress test the cluster. Set `${HOST}` to your actual host. Use the `PASSWORD` variable set earlier. Set `${THREAD}` to `100`, `200`, and `400` in separate tests. Each test at a given concurrency level lasts two hours.

    ```shell
    go-tpc tpcc --host ${HOST} -P 4000 --warehouses 1000 run -D tpcc -T ${THREAD} --time 2h0m0s -p "${PASSWORD}" --ignore-error
    ```

7. Extract the tpmC value for `NEW_ORDER` from the results.

    The tpmC metric measures the number of NewOrder transactions processed per minute.

## Test results

For the 400-thread test, the cluster was scaled out to four TiDB nodes because the workload saturated the resources of two TiDB nodes.

| Threads | tpmC |
| --- | --- |
| 100 | 81,495.90 |
| 200 | 132,529.40 |
| 400 (4 TiDB nodes) | 215,619.60 |

![TPC-C performance](/media/tidb-cloud/premium-v26.3.99-tpcc.png)
