---
title: TiDB Dashboard Top SQL page
summary: Use Top SQL to identify queries that consume the most CPU, network, and logical I/O resources
---

# TiDB Dashboard Top SQL Page

On the Top SQL page of TiDB Dashboard, you can view and analyze the most resource-consuming SQL queries on a specified TiDB or TiKV node over a period of time.

- After you enable Top SQL, this feature continuously collects CPU workload data from existing TiDB and TiKV nodes and retains the data for up to 30 days.
<<<<<<< HEAD
- Starting from v8.5.7, you can also enable **TiKV Network IO collection (multi-dimensional)** in the Top SQL settings to further view metrics such as `Network Bytes` and `Logical IO Bytes` for specified TiKV nodes, and perform aggregation analysis in dimensions of `By Query`, `By Table`, `By DB`, and `By Region`.
=======
- Starting from v8.5.7 and v9.0.0, you can also enable **TiKV Network IO collection (multi-dimensional)** in the Top SQL settings to further view metrics such as `Network Bytes` and `Logical IO Bytes` for specified TiKV nodes, and perform aggregation analysis in dimensions of `By Query`, `By Table`, `By DB`, and `By Region`.
- Starting from v8.5.9 and v9.0.0, after you enable **TiKV Network IO collection (multi-dimensional)**, you can enable **detailed TiKV IO dimensions** to analyze logical read, logical write, and Read IOPS hotspots separately.
>>>>>>> ae78c0f7d3 (topsql: document detailed TiKV I/O dimensions (#23532))

Top SQL provides the following features:

* Visualize the top `5`, `20`, or `100` SQL queries with the most resource consumption in the current time range through charts and tables, with the remaining records automatically summarized as `Others`.
<<<<<<< HEAD
* Display resource consumption hotspots sorted by CPU time or network bytes. When selecting a TiKV node, you can also sort by logical I/O bytes.
=======
* Display resource consumption hotspots sorted by CPU time or network bytes. When you select a TiKV node, you can also sort by logical I/O bytes. If you enable **detailed TiKV IO dimensions**, the sort options `Order By Logical Read`, `Order By Logical Write`, and `Order By Read IOPS` replace `Order By Logical IO`.
>>>>>>> ae78c0f7d3 (topsql: document detailed TiKV I/O dimensions (#23532))
* Display SQL and execution plan details by query. When selecting a TiKV node, you can also aggregate analysis in dimensions of `By Table`, `By DB`, and `By Region`.
* Zoom in on a selected time range in the chart, manually refresh data, enable auto refresh, and export table data to CSV.
* Collect all SQL statements that are executed, including those that are still running.
* Display data of a specific TiDB or TiKV node.

## Recommended scenarios

Top SQL is suitable for analyzing performance issues. The following are some typical Top SQL scenarios:

* You discovered that an individual TiDB or TiKV node in the cluster has a very high CPU usage. You want to quickly locate which type of SQL is consuming a lot of CPU resources.
* The overall cluster queries become slow. You want to find out which SQL is currently consuming the most resources, or compare the main query differences before and after the workload changes.
* You need to locate hotspots from a higher dimension and want to aggregate and view resource consumption on the TiKV side by `Table`, `DB`, or `Region`.
<<<<<<< HEAD
* You need to troubleshoot TiKV hotspots from the perspective of network traffic or logical I/O, not just limited to the CPU dimension.
=======
* You need to troubleshoot TiKV hotspots based on network traffic, logical reads, logical writes, or Read IOPS, rather than only CPU usage.
>>>>>>> ae78c0f7d3 (topsql: document detailed TiKV I/O dimensions (#23532))

Top SQL cannot be used in the following scenarios:

- Top SQL cannot be used to pinpoint non-performance issues, such as incorrect data or abnormal crashes.
- Top SQL is not suitable for directly analyzing lock conflicts, transaction semantic errors, or other issues not caused by resource consumption.

## Access the page

You can access the Top SQL page using either of the following methods:

* After logging in to TiDB Dashboard, click **Top SQL** in the left navigation menu.

  ![Top SQL](/media/dashboard/v8.5-top-sql-access.png)

* Visit <http://127.0.0.1:2379/dashboard/#/topsql> in your browser. Replace `127.0.0.1:2379` with the actual PD node address and port.

## Enable Top SQL

> **Note:**
>
> To use Top SQL, your cluster should be deployed or upgraded with a recent version of TiUP (v1.9.0 or above) or TiDB Operator (v1.3.0 or above). If your cluster was upgraded using an earlier version of TiUP or TiDB Operator, see [FAQ](/dashboard/dashboard-faq.md#a-required-component-ngmonitoring-is-not-started-error-is-shown) for instructions.

Top SQL is not enabled by default as it has a slight impact on cluster performance (within 3% on average) when enabled. You can enable Top SQL by the following steps:

1. Visit the [Top SQL page](#access-the-page).
2. Click **Open Settings**. In the **Settings** area on the right side of the page, enable the **Enable Feature** switch.
3. Click **Save**.

After enabling Top SQL, you can only view data collected starting from this point in time, while historical data before enabling will not be backfilled. Data display usually has a delay of about 1 minute, so you need to wait a moment to see new data. After disabling Top SQL, if historical data has not expired, the Top SQL page still displays this historical data, but new data will no longer be collected or displayed.

In addition to the UI, you can also enable the Top SQL feature by setting the TiDB system variable [`tidb_enable_top_sql`](/system-variables.md#tidb_enable_top_sql-new-in-v540):

{{< copyable "sql" >}}

```sql
SET GLOBAL tidb_enable_top_sql = 1;
```

### (Optional) Enable TiKV Network IO collection <span class="version-mark">New in v8.5.7</span>

To view Top SQL by `Order By Network` or `Order By Logical IO` for TiKV nodes, or to use the `By Region` aggregation, you can enable the **Enable TiKV Network IO collection (multi-dimensional)** switch in Top SQL settings and save the changes.

- **Order By Network**: Sorts by the number of network bytes generated during TiKV request processing.
- **Order By Logical IO**: Sorts by the amount of logical data (in bytes) processed by TiKV at the storage layer for TiKV requests, such as the data scanned or processed during reads and the data written by write requests.

The right **Settings** panel displays the **Enable Feature** and **Enable TiKV Network IO collection (multi-dimensional)** switches.

**Enabling TiKV Network IO collection (multi-dimensional)** increases storage and query overhead. After enabling, the configuration is delivered to all current TiKV nodes; data display might also have a delay of about 1 minute. If some TiKV nodes fail to enable this feature, the page shows a warning, and new data might be incomplete.

For newly added TiKV nodes, this switch does not take effect automatically. You need to set the **Enable TiKV Network IO collection (multi-dimensional)** switch to all enabled in the Top SQL settings panel and save, so the configuration is delivered to all TiKV nodes again. If you want newly added TiKV nodes to automatically enable this feature, add the following configuration under `server_configs.tikv` in the TiUP cluster topology file and use TiUP to re-deliver the TiKV configuration:

```yaml
server_configs:
  tikv:
    resource-metering.enable-network-io-collection: true
```

For more information about TiUP topology configuration, see [TiUP cluster topology file configuration](/tiup/tiup-cluster-topology-reference.md).

#### (Optional) Enable detailed TiKV I/O dimensions <span class="version-mark">New in v8.5.9 and v9.0.0</span> {#optional-enable-detailed-tikv-io-dimensions}

After you enable **TiKV Network IO collection (multi-dimensional)**, the **Enable detailed TiKV IO dimensions** switch appears in the settings panel. After you enable this switch and save the settings, TiKV additionally collects RocksDB block read counts and selects Top N records independently based on logical read bytes, logical write bytes, and RocksDB block read counts. Top SQL displays the results for each dimension:

![Enable detailed TiKV IO dimensions](/media/dashboard/v8.5.9-top-sql-settings-enable-detailed-io.png)

- **Order By Logical Read**: Sorts by the number of logical bytes read or processed by TiKV requests at the storage layer.
- **Order By Logical Write**: Sorts by the number of logical bytes written by TiKV write requests.
- **Order By Read IOPS**: Sorts by the number of RocksDB block reads triggered by foreground TiKV requests.

After you enable detailed I/O dimensions, the three independent sort options replace `Order By Logical IO`. `Order By CPU` and `Order By Network` are unaffected.

`Read IOPS` counts only RocksDB block reads recorded in foreground TiKV request contexts. It is not the actual IOPS of the underlying storage device, so do not directly compare it with device-level metrics such as those reported by `iostat`.

Top SQL displays these independent sort options only when all TiKV nodes in the cluster have successfully enabled both TiKV Network IO collection and detailed I/O dimensions. If the cluster contains older TiKV nodes that do not support this configuration, or if the configuration is disabled on any node or a node is unreachable, Top SQL treats detailed I/O dimensions as disabled.

Enabling detailed I/O dimensions increases the amount of data reported and the storage overhead. Data display might be delayed by about 1 minute.

For newly added TiKV nodes, the detailed I/O setting does not take effect automatically. To automatically enable both network I/O collection and detailed I/O dimensions on TiKV nodes added later through TiUP scale-out, run `tiup cluster edit-config <cluster-name>` and add the following settings to the cluster configuration stored in TiUP:

```yaml
server_configs:
  tikv:
    resource-metering.enable-network-io-collection: true
    resource-metering.enable-detailed-io-collection: true
```

To also apply this configuration to existing TiKV nodes, run `tiup cluster reload <cluster-name> -R tikv`. This operation performs a rolling restart of the TiKV nodes. For more information, see [Modify the configuration](/maintain-tidb-using-tiup.md#modify-the-configuration).

## Use Top SQL

The following are the common steps to use Top SQL.

1. Visit the [Top SQL page](#access-the-page).

2. Select a particular TiDB or TiKV node that you want to observe the workload.

    ![Select a TiDB or TiKV node](/media/dashboard/v8.5-top-sql-usage-select-instance.png)

    If you are not sure which node to observe, you can first locate the node with abnormal workload from Grafana or the [TiDB Dashboard Overview page](/dashboard/dashboard-overview.md), and then return to the Top SQL page for further analysis.

3. Set the time range and refresh data as needed.

    You can adjust the time range in the time picker or zoom the observation window by selecting a time range in the chart. Setting a smaller time range displays more fine-grained data, with a precision of up to 1 second.

    ![Change time range](/media/dashboard/v8.5-top-sql-usage-change-timerange.png)

    If the chart is out of date, click **Refresh** to refresh once, or select the data auto-refresh frequency from the **Refresh** drop-down list.

    ![Refresh](/media/dashboard/v8.5-top-sql-usage-refresh.png)

4. Select the observation mode.

    - Use `Limit` to display the Top `5`, `20`, or `100` SQL queries.
    - The default aggregation dimension is `By Query`. If you select a TiKV node, you can also aggregate in dimensions of `By Table`, `By DB`, or `By Region`.

        ![Select aggregation dimension](/media/dashboard/v8.5.9-top-sql-usage-select-agg-by.png)

<<<<<<< HEAD
    - The default sort order is `Order By CPU` (sorted by CPU time). If you select a TiKV node and have [enabled TiKV Network IO collection (multi-dimensional)](#optional-enable-tikv-network-io-collection-new-in-v857), you can also select `Order By Network` (sorted by network bytes) or `Order By Logical IO` (sorted by logical IO bytes).
=======
    - The default sort order is `Order By CPU` (sorted by CPU time), and you can also select `Order By Network` (sorted by network bytes). When you select a TiKV node, you can also sort by logical I/O. If [detailed TiKV I/O dimensions](#optional-enable-detailed-tikv-io-dimensions) are disabled, `Order By Logical IO` (sorted by logical I/O bytes) is available. Once both network I/O collection and detailed I/O dimensions are enabled on all TiKV nodes, the sort options `Order By Logical Read`, `Order By Logical Write`, and `Order By Read IOPS` replace `Order By Logical IO`.
>>>>>>> ae78c0f7d3 (topsql: document detailed TiKV I/O dimensions (#23532))

        ![Select sort dimension](/media/dashboard/v8.5.9-top-sql-usage-select-order-by.png)

    > **Note:**
    >
<<<<<<< HEAD
    > `By Region`, `Order By Network`, and `Order By Logical IO` are only available when [TiKV Network IO collection (multi-dimensional)](#optional-enable-tikv-network-io-collection-new-in-v857) is enabled. If this feature is not enabled but historical data still exists, the page continues to display historical data and prompt that new data cannot be fully collected.
=======
    > On TiKV nodes, collecting new data for `By Region`, `Order By Network`, and `Order By Logical IO` requires [enabling TiKV Network IO collection (multi-dimensional)](#optional-enable-tikv-network-io-collection-new-in-v857-and-v900). After you disable TiKV Network IO collection, you can still select these views to inspect historical data that has not expired. The page displays a warning that new data cannot be fully collected. The sort options `Order By Logical Read`, `Order By Logical Write`, and `Order By Read IOPS` are displayed only when all TiKV nodes have enabled both network I/O collection and [detailed TiKV I/O dimensions](#optional-enable-detailed-tikv-io-dimensions).
>>>>>>> ae78c0f7d3 (topsql: document detailed TiKV I/O dimensions (#23532))

5. Observe the resource consumption hotspot records in the chart and table.

    ![Chart and Table](/media/dashboard/v8.5.9-top-sql-usage-chart.png)

    The bar chart shows resource consumption under the current sort dimension, with different colors representing different records. The table displays cumulative values according to the current sort dimension, and provides an `Others` row at the end to summarize all non-Top N records.

6. In the `By Query` view, click a row in the table to view the execution plan details for that type of SQL.

    ![Details](/media/dashboard/v8.5.9-top-sql-details.png)

    In the SQL statement details, you can view the corresponding SQL template, Query template ID, Plan template ID, and execution plan text. The SQL statement details table displays different metrics depending on the node type:

    - TiDB nodes usually show `Call/sec` and `Latency/call`.
    - TiKV nodes usually show `Call/sec`, `Scan Rows/sec`, and `Scan Indexes/sec`.

    > **Note**
    >
    > If you select the `By Table`, `By DB`, or `By Region` aggregation view, the page displays the aggregation results and does not show SQL statement details by SQL execution plan.

    In the `By Query` view, you can also click **Search in SQL Statements** in the Top SQL table to jump to the corresponding SQL Statement Analysis page. If you need to analyze the current table results offline, you can click **Download to CSV** above the table to export the current table data.

7. On TiKV nodes, if you need to locate hotspots from a higher dimension, you can switch to `By Table`, `By DB`, or `By Region` to view the aggregated results.

    ![Aggregated results at DB level](/media/dashboard/v8.5.9-top-sql-usage-agg-by-db-detail.png)

8. Based on these initial clues, you can further analyze the root cause using the [SQL Statement](/dashboard/dashboard-statement-list.md) or [Slow Queries](/dashboard/dashboard-slow-query.md) page.

## Disable Top SQL

You can disable this feature by following these steps:

1. Visit the [Top SQL page](#access-the-page).
2. Click the gear icon in the upper right corner to open the settings pane and disable the **Enable Feature** switch.
3. Click **Save**.
4. In the popped-up dialog box, click **Disable**.

After you disable Top SQL, Top SQL stops collecting new data, but you can still view historical data before it expires.

In addition to the UI, you can also disable the Top SQL feature by setting the TiDB system variable [`tidb_enable_top_sql`](/system-variables.md#tidb_enable_top_sql-new-in-v540):

{{< copyable "sql" >}}

```sql
SET GLOBAL tidb_enable_top_sql = 0;
```

### Disable TiKV Network IO collection

If you only want to stop collecting multi-dimensional data such as `Network Bytes` and `Logical IO Bytes` for TiKV, while retaining the CPU dimension analysis capability of Top SQL, disable the **Enable TiKV Network IO collection (multi-dimensional)** switch in the Top SQL settings panel.

After disabling:

- The Top SQL page can still display previously collected, unexpired historical network IO and logical IO data.
- New network IO and logical IO data, as well as `By Region` data, will no longer be collected.

### Disable detailed TiKV I/O dimensions

To continue using `Order By Network`, `Order By Logical IO`, and `By Region` while stopping collection of RocksDB block read counts, disable the **Enable detailed TiKV IO dimensions** switch and save the settings. After disabling, logical read and logical write bytes are still collected and reported separately, while Top N selection for the logical I/O dimension reverts to using their combined total. `Order By Logical Read`, `Order By Logical Write`, and `Order By Read IOPS` are hidden, and the combined `Order By Logical IO` option is restored.

Disabling the switch in TiDB Dashboard does not update the cluster configuration stored in TiUP. If you enabled detailed I/O dimensions in TiUP, run `tiup cluster edit-config <cluster-name>` and set `resource-metering.enable-detailed-io-collection` to `false` under `server_configs.tikv`. Otherwise, detailed I/O dimensions might be enabled automatically on newly added TiKV nodes, and a subsequent TiUP reload or upgrade might re-enable the feature on existing nodes.

## Frequently asked questions

**1. Top SQL cannot be enabled and the UI displays "required component NgMonitoring is not started"**.

See [TiDB Dashboard FAQ](/dashboard/dashboard-faq.md#a-required-component-ngmonitoring-is-not-started-error-is-shown).

**2. Will performance be affected after enabling Top SQL?**

Enabling Top SQL has a slight impact on cluster performance. According to measurements, the average performance impact is less than 3%. If you also enable TiKV Network IO collection (multi-dimensional), there will be additional storage and query overhead. Enabling detailed TiKV I/O dimensions further increases the amount of data reported and the storage overhead.

**3. What is the status of this feature?**

It is now a generally available (GA) feature and can be used in production environments.

**4. What does `Others` mean in the UI?**

`Others` represents the summary result of all non-Top N records under the current sort dimension. You can use it to understand how much of the total workload comes from the Top N records.

**5. What is the relationship between the CPU overhead displayed by Top SQL and the actual CPU usage of the process?**

Their correlation is strong but they are not exactly the same thing. For example, the cost of writing multiple replicas is not counted in the TiKV CPU overhead displayed by Top SQL. In general, SQL statements with higher CPU usage result in higher CPU overhead displayed in Top SQL.

**6. What does the Y-axis of the Top SQL chart mean?**

The Y-axis of the Top SQL chart represents the resource consumption under the current sort dimension.

- When `Order By CPU` is selected, the Y-axis represents CPU time.
- When `Order By Network` is selected, the Y-axis represents network bytes.
- When `Order By Logical IO` is selected, the Y-axis represents logical IO bytes.
- When `Order By Logical Read` is selected, the Y-axis represents logical read bytes.
- When `Order By Logical Write` is selected, the Y-axis represents logical write bytes.
- When `Order By Read IOPS` is selected, the Y-axis represents the number of RocksDB block reads triggered by foreground requests.

**7. Does Top SQL collect running (unfinished) SQL statements?**

Yes. After you enable Top SQL, TiDB Dashboard collects resource consumption for all running SQL statements, including unfinished ones.

**8. Why is there no new data for sort dimensions other than CPU or for `By Region` on TiKV nodes?**

TiDB nodes also support `Order By Network` and do not depend on TiKV Network IO collection. For TiKV nodes, new data in these views depends on TiKV Network IO collection (multi-dimensional). You can check the following items:

- You have selected a TiKV node.
- The **Enable TiKV Network IO collection (multi-dimensional)** switch in the Top SQL settings panel is enabled.
<<<<<<< HEAD
- The relevant TiKV nodes in the cluster have all successfully enabled this configuration. If only some nodes enable this configuration, the Top SQL page prompts that new data might be incomplete.
- For newly added TiKV nodes, you need to manually enable the **Enable TiKV Network IO collection (multi-dimensional)** switch in the Top SQL settings panel and save the changes again. To make this setting automatically enabled for newly added nodes, also enable `resource-metering.enable-network-io-collection` in the TiKV default configuration of TiUP.
=======
- The relevant TiKV nodes in the cluster have all successfully enabled this configuration. If only some nodes enable this configuration, the Top SQL page displays a warning that new data might be incomplete.
- To view `Order By Logical Read`, `Order By Logical Write`, and `Order By Read IOPS`, make sure that **Enable detailed TiKV IO dimensions** is enabled and that all TiKV nodes support and enable `resource-metering.enable-detailed-io-collection`.
- If you have added TiKV nodes, turn on **Enable TiKV Network IO collection (multi-dimensional)** for all nodes in the Top SQL settings panel. If you need detailed I/O dimensions, also turn **Enable detailed TiKV IO dimensions** back on. Save the settings to apply them to all TiKV nodes.
- To enable network I/O collection automatically on future TiKV nodes, run `tiup cluster edit-config <cluster-name>` and set `resource-metering.enable-network-io-collection` to `true` under `server_configs.tikv`. Set `resource-metering.enable-detailed-io-collection` to `true` only if you also need detailed I/O dimensions.
>>>>>>> ae78c0f7d3 (topsql: document detailed TiKV I/O dimensions (#23532))
