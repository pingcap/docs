---
title: TiDB Cloud Premium Reserved Built-in Metrics
summary: Learn how to view TiDB Cloud Premium Reserved built-in metrics and understand the meanings of these metrics on the Metrics page.
---

# TiDB Cloud Premium Reserved Built-in Metrics

TiDB Cloud collects and displays a full set of standard metrics of your TiDB Cloud Premium Reserved instance on the Metrics page. By viewing these metrics, you can easily identify performance issues and determine whether your current database deployment meets your requirements.

> **Note:**
>
> TiDB Cloud Premium Reserved is currently in preview.

## View the Metrics page

To view the metrics on the **Metrics** page, take the following steps:

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click the name of your target TiDB Cloud Premium Reserved instance to go to its overview page.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. In the left navigation pane, click **Monitoring** > **Metrics**.

The Metrics page provides the following tabs: **Instance Overview**, **Server**, **Database Status**, and **Advanced**.

## Metrics retention policy

For TiDB Cloud Premium Reserved instances, the metrics data is kept for 7 days.

## Metrics for TiDB Cloud Premium Reserved instances

The following sections describe the metrics on the Metrics page for TiDB Cloud Premium Reserved instances.

### Instance Overview

| Metric name | Labels | Description |
| :------------ | :------ | :-------------------------------------------- |
| Used Storage Size | Row-based storage, Columnar storage | The size of the row-based and columnar storage. |
| Query Per Second | All, {SQL type} | The number of SQL statements executed per second, which are collected by SQL types, such as `SELECT`, `INSERT`, and `UPDATE`. |
| Query Duration | avg, 99, 999, avg-{SQL type}, 99-{SQL type}, 999-{SQL type} | The duration from receiving a request from the client to TiDB until TiDB executes the request and returns the result to the client. |
| Database Time by SQL Types | All, {SQL type} | All: total database time per second. <br/> {SQL type}: database time consumed by SQL statements per second, which are collected by SQL types, such as `SELECT`, `INSERT`, and `UPDATE`. |
| Failed Queries | All | The statistics of error types (such as syntax errors and primary key conflicts) according to the SQL statement execution errors per minute. |
| Command Per Second | {type} | The number of commands processed per second based on command types. |
| Queries Using Plan Cache OPS | hit, miss | hit: the number of queries using plan cache per second. <br/> miss: the number of queries missing plan cache per second. |
| Transaction Per Second | {types}-{transaction model} | The number of transactions executed per second. |
| Transaction Duration | avg-{transaction model}, 99-{transaction model} | The average or the 99th percentile duration of transactions. |
| Connection Count | All, active connection | All: the number of connections. <br/> Active connections: the number of active connections. |
| Disconnection Count | {result} | The number of clients disconnected. |
| Table Count by TTL Schedule Delay | `{name}` | Shows the number of TTL-enabled tables grouped by schedule delay. The `name` label is a delay bucket. Possible bucket values: `01 hour`, `02 hour`, `06 hour`, `12 hour`, `24 hour`, `72 hour`, `one week`, and `others`. |
| TTL Insert / Delete Rows by Day | `insert current day`, `delete current day`, `insert last day`, `delete last day`, `insert 2 days ago`, `delete 2 days ago` | Shows the number of rows inserted into TTL-managed tables and the number of rows deleted by TTL jobs for each calendar day. A sustained gap where inserts consistently exceed deletes indicates that TTL processing is falling behind data ingestion, which can lead to storage growth. Comparing values across multiple days helps distinguish normal workload fluctuations from a long-term backlog trend. |
| Changefeed Checkpoint Lag | {changefeed} | The checkpoint timestamp lag (in seconds) for the changefeed owner. |
| Replica rows Per Sec | {changefeed} | The number of replicated rows that a changefeed writes to the downstream per second. |
| The Status of Changefeeds | {changefeed} | The status of each changefeed. |
| DM CPU Usage | {task} | The CPU usage of the Data Migration worker. |
| DM Replication Lag (Gauge) | {task} | The replication lag (gauge) of Data Migration. |

> **Note:**
>
> The **Used Storage Size** chart also includes an **Estimated capacity** dashed line. This line shows the estimated logical storage capacity supported by the current TiKV topology. It is an estimate, not a quota.

### Server

The **Server** tab displays resource usage metrics for each core component and aggregated metrics for platform-managed services. It includes the following sections.

#### Core components

| Metric name | Labels | Description |
| :------------ | :------ | :-------------------------------------------- |
| TiDB CPU Usage | node, limit | The CPU usage statistics or upper limit of each TiDB node. |
| TiDB Memory Usage | node, limit | The memory usage statistics or upper limit of each TiDB node. |
| TiDB Node Count | Nodes | The number of TiDB nodes. Dashed lines mark the minimum and maximum set by Auto Scaling. |
| TiDB Uptime | node | The runtime of each TiDB node since last restart. |
| TiProxy CPU Usage | node, limit | The CPU usage statistics or upper limit of each TiProxy node. |
| TiProxy Memory Usage | node, limit | The memory usage statistics or upper limit of each TiProxy node. |
| TiProxy Node Count | Nodes | The number of TiProxy nodes. Dashed lines mark the minimum and maximum set by Auto Scaling. |
| TiProxy Uptime | node | The runtime of each TiProxy node since last restart. |
| TiKV CPU Usage | node, limit | The CPU usage statistics or upper limit of each TiKV node. |
| TiKV Memory Usage | node, limit | The memory usage statistics or upper limit of each TiKV node. |
| TiKV Node Count | Nodes | The number of TiKV nodes. TiKV keeps a fixed node count. |
| TiKV Uptime | node | The runtime of each TiKV node since last restart. |
| TiFlash CPU Usage | node, limit | The CPU usage statistics or upper limit of each TiFlash node. |
| TiFlash Memory Usage | node, limit | The memory usage statistics or upper limit of each TiFlash node. |
| TiFlash Node Count | Nodes | The number of TiFlash nodes. TiFlash keeps a fixed node count. |
| TiFlash Uptime | node | The runtime of each TiFlash node since last restart. |

#### Support compute

| Metric name | Labels | Description |
| :------------ | :------ | :-------------------------------------------- |
| CPU Usage (avg) | avg | The average CPU utilization across the platform-managed nodes. |
| CPU Usage (peak) | peak | The highest CPU utilization among the platform-managed nodes at each point in time. |
| Provisioned vCPU | Provisioned vCPU | The vCPU capacity provisioned for platform-managed services. It is elastic and has no baseline. |

### Database Status

| Metric name | Labels | Description |
| :------------ | :------ | :-------------------------------------------- |
| QPS Per DB | All, {database} | The number of SQL statements executed per second on every database, which are collected by SQL types, such as `SELECT`, `INSERT`, and `UPDATE`. |
| Query Duration Per DB | avg, avg-{database}, 99, 99-{database} | The duration from receiving a request from the client to a database until the database executes the request and returns the result to the client. |
| Failed Query Per DB | All, {database} | The statistics of error types according to the SQL statement execution errors per second on every database. |

### Advanced

| Metric name | Labels | Description |
| :------------ | :------ | :-------------------------------------------- |
| Average Idle Connection Duration | avg-in-txn, avg-not-in-txn | The connection idle duration indicates the duration of a connection being idle.<br/> avg-in-txn: The average connection idle duration when a connection is within a transaction. <br/>avg-not-in-txn: The average connection idle duration when a connection is not within a transaction. |
| Get Token Duration | avg, 99 | The average or the 99th percentile duration consumed in getting tokens of SQL statements. |
| Parse Duration | avg, 99 | The average or the 99th percentile duration consumed in parsing SQL statements. |
| Compile Duration | avg, 99 | The average or the 99th percentile duration consumed in compiling the parsed SQL AST to execution plans. |
| Execute Duration | avg, 99 | The average or the 99th percentile duration consumed in executing execution plans of SQL statements. |
| Average TiDB KV Request Duration | {Request Type} | The average time consumed in executing KV requests based on request types, such as `Get`, `Prewrite`, and `Commit`. |
| Average / P99 PD TSO Wait/RPC Duration | wait-avg/99, rpc-avg/99 | Wait: the average or the 99th percentile duration in waiting for PD to return TSO. <br/> RPC: the average time or the 99th percentile of duration from sending TSO requests to PD to receiving TSO. |

## FAQ

**1. Why are some panes empty on this page?**

If a pane does not provide any metrics, the possible reasons are as follows:

- The workload of the corresponding TiDB Cloud Premium Reserved instance does not trigger this metric. For example, the failed query metric is always empty in the case of no failed queries.
- The TiDB version of the TiDB Cloud Premium Reserved instance is low. You need to upgrade it to the latest version of TiDB to see these metrics.

If all these reasons are excluded, you can contact the [PingCAP support team](/tidb-cloud/tidb-cloud-support.md) for troubleshooting.

**2. Why might metrics be discontinuous in rare cases?**

In some rare cases, metrics might be lost, such as when the metrics system experiences high pressure.

If you encounter this problem, you can contact [PingCAP Support](/tidb-cloud/tidb-cloud-support.md) for troubleshooting.
