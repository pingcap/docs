---
title: TiCDC Low-Latency Mode
summary: Learn how to enable low-latency mode for TiCDC changefeeds, including usage limits, expected latency benefits, and configuration examples.
---

# TiCDC Low-Latency Mode

Starting from v8.5.9, the [TiCDC new architecture](/ticdc/ticdc-architecture.md) supports low-latency mode as an experimental feature. It reduces replication latency without changing replication correctness. The latency improvement depends on your environment and workload.

> **Warning:**
>
> This feature is experimental and is not recommended for use in the production environment. This feature might be changed or removed without prior notice. If you find a bug, report it by submitting an [issue](https://github.com/pingcap/ticdc/issues) on GitHub.

## Usage limits

Use low-latency mode within the following limits:

- No more than 300,000 Regions per table.
- No more than 200,000 replicated tables across the TiCDC cluster.
- No more than 100,000 replicated tables per TiCDC node.
- No more than 150 MiB/s of total replication traffic across the TiCDC cluster.

## Expected benefits

For suitable workloads, low-latency mode can reduce the changefeed checkpoint lag by approximately 40% to 60% compared with the default throughput mode. This range is for reference only. The actual improvement depends on the number of replicated tables, the number of Regions, and replication traffic. As these increase, the latency benefit tends to decrease.

For example, in a set of 10-minute tests with 3 TiCDC nodes and approximately 20 MiB/s of traffic, checkpoint lag decreased by approximately 62% when replicating 100,000 tables and by approximately 45% when replicating 200,000 tables.

Low-latency mode increases CPU usage. In the preceding tests, aggregate CPU usage across the TiCDC cluster increased by approximately 28% for 100,000 tables and 24% for 200,000 tables compared with throughput mode. Before using low-latency mode, test it with your actual workload, evaluate both checkpoint lag and CPU usage, ensure your cluster has enough CPU capacity to handle the additional overhead, and use the measured results to assess its benefits.

## Configure low-latency mode

Set the top-level [`performance-mode`](/ticdc/ticdc-changefeed-config.md#performance-mode) option to `"low-latency"` in the changefeed configuration file. For example, save the following configuration as `changefeed.toml`:

```toml
performance-mode = "low-latency"

[filter]
rules = ["test.*"]
```

The `rules = ["test.*"]` setting replicates only tables in the `test` database. Adjust the filter rules to match your replication needs. For more examples, see [Table Filter](/ticdc/ticdc-filter.md#table-filter).

Create a changefeed using this configuration file. Replace the server address and sink URI with your own values:

```shell
cdc cli changefeed create \
    --server="http://127.0.0.1:8300" \
    --changefeed-id="low-latency-example" \
    --sink-uri="mysql://root@127.0.0.1:4000/" \
    --config="changefeed.toml"
```

## Coexistence with throughput mode

Low-latency and throughput changefeeds can run in the same TiCDC cluster. The `performance-mode` option applies to each changefeed independently. Changefeeds that omit this option use the default `"throughput"` mode.
