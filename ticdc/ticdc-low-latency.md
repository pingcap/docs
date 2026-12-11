---
title: TiCDC Low-Latency Mode
summary: Learn how to enable low-latency mode for TiCDC changefeeds, including usage limits, expected latency benefits, and configuration examples.
---

# TiCDC Low-Latency Mode

Starting from v8.5.9, the [TiCDC new architecture](/ticdc/ticdc-architecture.md) supports low-latency mode as an experimental feature. It reduces replication latency without changing replication correctness. The latency improvement depends on your environment and workload.

## Usage limits

Use low-latency mode within the following limits:

- No more than 300,000 Regions per table.
- No more than 200,000 replicated tables across the TiCDC cluster.
- No more than 100,000 replicated tables per TiCDC node.
- No more than 150 MB/s of total replication traffic across the TiCDC cluster.

## Expected benefits

Under typical conditions, low-latency mode can reduce the changefeed checkpoint lag by 50% to 60% compared with the default throughput mode. The actual improvement depends on the number of replicated tables, the number of Regions, and replication traffic. As these increase, the latency benefit decreases.

Test low-latency mode with your actual workload before using it, and use the measured results to evaluate its benefits.

## Configure low-latency mode

Set the top-level [`performance-mode`](/ticdc/ticdc-changefeed-config.md#performance-mode) option to `"low-latency"` in the changefeed configuration file. For example, save the following configuration as `changefeed.toml`:

```toml
performance-mode = "low-latency"

[filter]
rules = ["test.*"]
```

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
