---
title: TiDB 8.5.9 Release Notes
summary: Learn about the features, compatibility changes, improvements, and bug fixes in TiDB 8.5.9.
---

# TiDB 8.5.9 Release Notes

Release date: xx xx, 202x

TiDB version: 8.5.9

Quick access: [Quick start](https://docs.pingcap.com/tidb/v8.5/quick-start-with-tidb) | [Production deployment](https://docs.pingcap.com/tidb/v8.5/production-deployment-using-tiup)

## Features

### Performance

* Support automatic Region pre-splitting for index creation (experimental) [#69399](https://github.com/pingcap/tidb/issues/69399) @[expxiaoli](https://github.com/expxiaoli) **tw@qiancai** **fd@expxiaoli** <!--2401--> <!-- doc pr: https://github.com/pingcap/docs/pull/24591 -->

    Specify `PRE_SPLIT_REGIONS AUTO` in `CREATE INDEX` or `ALTER TABLE ... ADD INDEX` to let TiDB derive Region split boundaries from leading-column statistics. This feature is disabled by default and reduces manual configuration while helping reduce write hotspots during index creation, especially with concurrent DML writes.

    Automatic pre-splitting requires a non-partitioned table with at least one million rows according to statistics, a statistics health score of at least 80, and usable Version 2 statistics on the leading index column. With fast index creation enabled, it pre-splits temporary index Regions used by concurrent DML; without concurrent DML, it is not expected to improve backfill performance. If statistics are ineligible or pre-splitting fails or times out, index creation continues.

    For more information, see [Documentation](/sql-statements/sql-statement-add-index.md#automatic-region-pre-splitting).

* Add an opt-in changefeed-level low-latency performance mode (Experimental) [#5705](https://github.com/pingcap/ticdc/issues/5705) @[asddongmen](https://github.com/asddongmen) **tw@lilin90** **fd@ginkgoch** <!--2490-->

    TiCDC now supports `performance-mode = "low-latency"`, which coordinates higher-frequency scheduling across the replication pipeline to substantially reduce checkpoint-ts lag for latency-sensitive downstream consumers (tested 45–70% improvement). Set it in the changefeed replication config to enable; the default `throughput` mode is unchanged, at the cost of modestly higher CPU. This is an experimental switch and may change in future releases.

    For more information, see [Documentation](link).

### SQL

* Support database-level read-only mode for migration and validation [#62122](https://github.com/pingcap/tidb/issues/62122) @[expxiaoli](https://github.com/expxiaoli) **tw@qiancai** **fd@expxiaoli** <!--2259--> <!-- doc pr: https://github.com/pingcap/docs/pull/24769 -->

    TiDB supports setting individual databases to read-only using `ALTER DATABASE ... READ ONLY = 1`. This restricts SQL writes and most DDL operations while keeping ordinary queries available and other databases writable. During migration cutover, rollback, or data validation, you can pause application writes to a specific shard or tenant database without making the entire cluster read-only.

    Enabling read-only mode requires the `ALTER` privilege on the database and waits for existing transactions that accessed the database to finish across TiDB nodes. Wait for the statement to complete before proceeding with cutover or validation. You can check the setting through `INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS` or `SHOW CREATE DATABASE`, and restore write access using `ALTER DATABASE ... READ ONLY = 0`.

    All TiDB nodes must support this feature before you enable it. Users explicitly granted `RESTRICTED_REPLICA_WRITER_ADMIN` can bypass the restrictions. Physical imports through TiDB Lightning and physical `IMPORT INTO` operations that have already started can still modify data and require separate control.

    For more information, see [Documentation](/database-read-only.md).

### DB operations

* Support restoring backups to different database or table names [#51711](https://github.com/pingcap/tidb/issues/51711) @[LykxSassinator](https://github.com/LykxSassinator) **tw@qiancai** **fd@ginkgoch** <!--2007--> <!-- doc pr: https://github.com/pingcap/docs-cn/pull/21936 -->

    BR now supports restoring a backup to a different schema or table name, so a copy of a dataset can be restored under a new name without overwriting the tables that are currently in use. Existing tables are left untouched, and the restored data lands in the renamed schema or table directly.

    For more information, see [Documentation](/br/br-snapshot-manual.md).

* Introduce a repository storage layout for BR backups [#67964](https://github.com/pingcap/tidb/issues/67964) @[YuJuncen](https://github.com/YuJuncen) **tw@lilin90** **fd@ginkgoch** <!--2491-->

    Add repository layout (--storage-layout=repo) for BR and Log-Backup, restructuring S3 paths to use store-id-prefixed directories that enable S3 auto-partitioning and resolve 503 Slow Down rate-limiting in large clusters.

    For more information, see [Documentation](link).

* Support querying TiCDC changefeed configuration in TOML format [#4936](https://github.com/pingcap/ticdc/issues/4936) @[JesseZhuang](https://github.com/JesseZhuang) **tw@qiancai** **fd@ginkgoch** <!--2494--> <!-- doc pr: https://github.com/pingcap/docs/pull/24723 -->

    TiCDC now supports querying a changefeed's configuration as TOML from the API — add the Accept: application/toml header to GET /api/v2/changefeeds/{id}; without it the response stays JSON as before. The TOML output uses the same field names as changefeed create --config, so an exported config can be fed back directly to recreate an identical changefeed in another cluster.

    For more information, see [Documentation](/ticdc/ticdc-open-api-v2.md#return-toml).

### Observability

* Enhance statement summary aggregation and persistence [#67924](https://github.com/pingcap/tidb/issues/67924) @[nolouch](https://github.com/nolouch) **tw@lilin90** **fd@huoyao1125** <!--2470--> <!-- doc pr: https://github.com/pingcap/docs/pull/23001 -->

    <!-- WIP placeholder: Provide a concise overview of what the feature is, the value it offers to users, and include a brief sentence on how to use it effectively. If there are any particularly important aspects of this feature, be sure to mention them as well. -->

    For more information, see [Documentation](/statement-summary-tables.md#parameter-configuration).

* Add separate logical read, logical write, and RocksDB block read dimensions to Top SQL [#19867](https://github.com/tikv/tikv/issues/19867) @[jiong-nba](https://github.com/jiong-nba) **tw@qiancai** **fd@huoyao1125** <!--2506--> <!-- doc pr: https://github.com/pingcap/docs/pull/23532, https://github.com/pingcap/docs/pull/23539 -->

    <!-- WIP placeholder: Provide a concise overview of what the feature is, the value it offers to users, and include a brief sentence on how to use it effectively. If there are any particularly important aspects of this feature, be sure to mention them as well. -->

    For more information, see [Documentation](/dashboard/top-sql.md#optional-enable-detailed-tikv-io-dimensions-new-in-v859).

### Security

* Support server-side column-level masking policies [#65744](https://github.com/pingcap/tidb/issues/65744) @[tiancaiamao](https://github.com/tiancaiamao) **tw@qiancai** **fd@expxiaoli** <!--2423--> <!-- doc pr: https://github.com/pingcap/docs/pull/24770 -->

    Starting from v8.5.9, TiDB supports server-side column-level masking policies. You can define policies that return original or masked column values based on the current user or active roles. This lets you centrally control how sensitive information, such as phone numbers and card numbers, appears in query results when applications or roles share a database.

    You can use SQL to create, modify, enable, disable, and inspect masking policies. The built-in `MASK_FULL()`, `MASK_PARTIAL()`, `MASK_NULL()`, and `MASK_DATE()` functions support full masking, partial masking, `NULL` replacement, and masking of date components. Policy management privileges do not automatically exempt users from masking; the policy expression determines whether a user sees original values.

    Masking does not change stored data. Ordinary filtering, joins, grouping, and sorting still use original values. Operation restrictions are disabled by default. To block selected write operations from reading protected columns, configure `RESTRICT ON`.

    For more information, see [Documentation](/masking-policy.md).

### Data migration

* Changefeed Debezium protocol supports start_ts in output messages [#5904](https://github.com/pingcap/ticdc/issues/5904) @[ekexium](https://github.com/ekexium) **tw@lilin90** **fd@ginkgoch** <!--2483--> <!-- doc pr: https://github.com/pingcap/docs/pull/23614 -->

    TiCDC Debezium JSON DML messages can now carry the source transaction `start_ts` alongside `commit_ts`, giving downstream consumers a stable key to join change events with application-side attribution records. Enable it with the sink URI parameter `debezium-include-start-ts=true` or `[sink.debezium] include-start-ts = true`; it is disabled by default for compatibility.

    For more information, see [Documentation](/ticdc/ticdc-debezium.md#include-the-transaction-start-tso).

* Support exporting data to Parquet files with Dumpling [#68069](https://github.com/pingcap/tidb/issues/68069) @[D3Hunter](https://github.com/D3Hunter) **tw@qiancai** **fd@alastori** <!--2504--> <!-- doc pr: https://github.com/pingcap/docs/pull/23933 -->

    Support exporting table data directly in Apache Parquet format using Dumpling, avoiding an additional CSV-to-Parquet conversion step for downstream analytics.

    For more information, see [Documentation](/dumpling-overview.md#export-to-parquet-files).

* Decouple TiCDC Kafka batch size from the Kafka message size limit [#1405](https://github.com/pingcap/ticdc/issues/1405) @[3AceShowHand](https://github.com/3AceShowHand) **tw@qiancai** **fd@ginkgoch** <!--2484-->  <!-- doc pr: https://github.com/pingcap/docs-cn/pull/21832 -->

    Decouple the Kafka sink batch threshold from Kafka's message-size limit, so increasing the Kafka topic or broker limit can unblock a large row event without changing the TiCDC changefeed configuration

    For more information, see [Documentation](/ticdc/ticdc-sink-to-kafka.md#configure-sink-uri-for-kafka).

* Introduce the Debezium Avro protocol for the TiCDC Kafka sink [#5476](https://github.com/pingcap/ticdc/issues/5476) @[wk989898](https://github.com/wk989898) **tw@lilin90** **fd@ginkgoch** <!--2480-->

    Add the debezium-avro protocol for the Kafka sink, combining Debezium envelope fields (before, after, source, op, ts_ms) with Confluent Avro wire format and Schema Registry integration, enabling customers with Debezium-based Avro ecosystems to consume TiCDC data directly.

    For more information, see [Documentation](link).

* Support event-level and column-level filtering for TiCDC changefeeds [#5269](https://github.com/pingcap/ticdc/issues/5269) @[lidezhu](https://github.com/lidezhu) **tw@lilin90** **fd@ginkgoch** <!--2486--> <!-- doc pr: https://github.com/pingcap/docs/pull/23523 -->

    Add per-table column-selectors for TiCDC Kafka Sink changefeeds, supporting include/exclude patterns (e.g. a, *, !b, column*) to selectively replicate columns, preventing sensitive or unneeded data from reaching downstream. Unmatched tables retain current behavior.

    For more information, see [Documentation](/ticdc/ticdc-filter.md#event-filter-rules).

* Support opt-in single-table transaction ordering for TiCDC MySQL sinks [#12971](https://github.com/pingcap/tiflow/issues/12971) @[wk989898](https://github.com/wk989898) **tw@lilin90** **fd@ginkgoch** <!--2507-->

    TiCDC now supports an opt-in `txn-order-tables` option for MySQL-compatible sinks that guarantees transactions on the matched tables are written to the downstream in upstream commit order, so downstream readers get a consistent per-table history and no longer need their own sequencing or dedup logic. Set `sink.mysql-config.txn-order-tables` with the regular table-filter syntax to select the tables; it defaults to empty, so existing changefeeds keep their current behavior.

    For more information, see [Documentation](link).

## Compatibility changes

### Behavior changes

- BR v4.0.8 and earlier versions have a GCS path issue: when the backup address is `gcs://bucket/prefix` (without a trailing `/`), `backupmeta` is written to `gcs://bucket/prefixbackupmeta`, while SST files are located under `gcs://bucket/prefix/`. After this issue was fixed in [BR #647](https://github.com/pingcap/br/pull/647), BR added compatibility logic for old backup paths in [BR #677](https://github.com/pingcap/br/pull/677), falling back to looking up the old path during restore. For more information about the background of this issue, see [BR #675](https://github.com/pingcap/br/issues/675).

  Starting from v8.5.9, the `RESTORE` SQL statement only looks up `<prefix>/backupmeta` and no longer looks up the old path `<prefix>backupmeta`. Therefore, if the object name in an old backup is `<prefix>backupmeta`, executing the `RESTORE` statement reports `ERROR 8125` because `backupmeta` cannot be found. Here, `<prefix>` refers to the object prefix in the bucket, for example, `prefix` in the preceding address. For the related issue, see [TiDB #73047](https://github.com/pingcap/tidb/issues/73047).

  If you need to restore such old backups, it is recommended to use an earlier BR version that retains this workaround and is compatible with the target TiDB version to complete the restore. Alternatively, you can use a BR version with the preceding GCS path issue fixed to regenerate the backup from the source cluster, and then use the new version to restore it. If only the old backup is available, you can first use a compatible BR to restore it to a compatible TiDB cluster, and then use a BR version with the GCS path issue fixed to back it up again.

### MySQL compatibility

### System variables

| Variable name | Change type | Description |
|--------|------------------------------|------|
|  |  |  |
|  |  |  |
|  |  |  |

### Configuration parameters

| Configuration file or component | Configuration parameter | Change type | Description |
| -------- | -------- | -------- | -------- |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### System tables

### Other changes

## Improvements

+ TiDB

    - (WIP) Improve index selection and predicate pushdown [#58361](https://github.com/pingcap/tidb/issues/58361) @[time-and-fate](https://github.com/time-and-fate) **tw@qiancai** **fd@zhaoshangzi** <!--2334-->
    - (WIP) Remove redundant predicates from OR conditions [#58998](https://github.com/pingcap/tidb/issues/58998) @[time-and-fate](https://github.com/time-and-fate) **tw@qiancai** **fd@zhaoshangzi** <!--2333-->

## Bug fixes