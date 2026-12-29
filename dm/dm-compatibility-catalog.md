---
title: Compatibility Catalog of TiDB Data Migration
summary: This document describes the compatibility of TiDB Data Migration (DM) with upstream and downstream databases.
---

# Compatibility Catalog of TiDB Data Migration

DM supports migrating data from different sources to TiDB clusters. Based on the data source type, DM has four compatibility levels:

- **Generally available (GA)**: The application scenario has been verified and passed GA testing.
- **Experimental**: Common application scenarios have been verified, but coverage is limited or involves only a small number of users. Occasional issues are possible, so you need to verify compatibility in your specific scenario.
- **Not tested**: DM aims to be compatible with the MySQL protocol and binlog. However, not all MySQL forks or versions are included in the DM test matrix. If a fork or version uses MySQL-compatible protocols and binlog formats, it is expected to work, but you must verify compatibility in your own environment before use.
- **Incompatible**: DM has known blocking issues, so production use is not recommended.

These compatibility levels describe validation maturity. They do not specify support response times or bug-fix commitments. If you encounter an issue, you can report it on [GitHub](https://github.com/pingcap/tiflow/issues).

## Data sources

| Data source              | Compatibility level | Note |
| ------------------------ | ------------------- | ---- |
| MySQL ≤ 5.5              | Not tested          |      |
| MySQL 5.6                | GA                  |      |
| MySQL 5.7                | GA                  |      |
| MySQL 8.0                | GA                  | Does not support [binlog transaction compression (`Transaction_payload_event`)](https://dev.mysql.com/doc/refman/8.0/en/binary-log-transaction-compression.html). |
| MySQL 8.1 ~ 8.3          | Not tested          | Does not support [binlog transaction compression (`Transaction_payload_event`)](https://dev.mysql.com/doc/refman/8.0/en/binary-log-transaction-compression.html). |
| MySQL 8.4                | Experimental (supported starting from TiDB v8.5.6) | Does not support [binlog transaction compression (`Transaction_payload_event`)](https://dev.mysql.com/doc/refman/8.4/en/binary-log-transaction-compression.html). See [MySQL 8.4 notes](#mysql-84-notes). |
| MySQL 9.x                | Not tested          |      |
| MariaDB < 10.1.2         | Incompatible        | Incompatible with binlog of the time type. |
| MariaDB 10.1.2 ~ 10.5.10 | Experimental        |      |
| MariaDB > 10.5.10        | Not tested          | Expected to work in most cases after bypassing the [precheck](/dm/dm-precheck.md). See [MariaDB notes](#mariadb-notes). |

### MySQL 8.4 notes

MySQL 8.4 source support is **experimental**, not GA. Before production use, verify compatibility with your exact source version, DM version, and migration configuration. Validate the migration modes you plan to use and check data consistency.

- For incremental replication, set `binlog_transaction_compression=OFF`. DM does not support compressed binlog transaction events.
- If your source uses tagged GTIDs, verify compatibility with your DM version before migration. Tagged GTIDs require further compatibility testing. For details, see [the tagged GTID issue](https://github.com/pingcap/tiflow/issues/12629) and [the compatibility testing tracker](https://github.com/pingcap/tiflow/issues/12412).

### Foreign key `CASCADE` operations

> **Warning:**
>
> This feature is experimental. Common foreign key replication scenarios have been verified, but test coverage is limited. Before production use, validate your migration scenario against the limitations in this section and check data consistency. The behavior and limitations of this feature might change in later releases. The experimental label describes validation maturity, not support response times or bug-fix commitments. If you find a bug, you can report an [issue](https://github.com/pingcap/tiflow/issues) on GitHub.

Starting from v8.5.6, DM provides **experimental** support for replicating tables that use foreign key constraints. This support includes the following improvements:

- **Safe mode**: during safe mode execution, DM sets `foreign_key_checks=0` for each batch and skips the redundant `DELETE` step for `UPDATE` statements that do not modify primary key or unique key values. This prevents `REPLACE INTO` (which internally performs `DELETE` + `INSERT`) from triggering unintended `ON DELETE CASCADE` effects on child rows. For more information, see [DM safe mode](/dm/dm-safe-mode.md#foreign-key-handling-new-in-v856).
- **Multi-worker causality**: when `foreign_key_checks=1` and `worker-count > 1`, DM reads foreign key relationships from the downstream schema at task start and injects causality keys. This ensures that DML operations on parent rows complete before operations on dependent child rows, preserving binlog order across workers. Starting from v8.5.7, in this mode, DM supports static one-to-one table routing, such as schema or table renaming.

> **Note:**
>
> Before you migrate tables with foreign keys, make sure that the upstream schema uses standard foreign key definitions. For example, a child foreign key should reference a complete primary key or unique key in the parent table. Non-standard definitions, such as referencing only part of a composite primary key, can cause inconsistent cascade behavior in the upstream database. DM does not correct such schema issues during replication.

The following limitations apply to foreign key replication:

- When you enable `foreign_key_checks=1` in safe mode, DM does not support `UPDATE` statements that modify primary key or unique key values. DM pauses the task with the error `safe-mode update with foreign_key_checks=1 and PK/UK changes is not supported`. To replicate such statements, set `safe-mode` to `false`.
- When `foreign_key_checks=1`, DM does not support DDL statements that create, modify, or drop foreign key constraints during replication.
- Starting from v8.5.7, when `foreign_key_checks=1` and `worker-count > 1`, DM supports only static one-to-one routing rules for tables with foreign keys. In this mode, DM still rejects routing rules that map multiple source tables in the task to the same target table. For non-one-to-one routing, set `worker-count` to `1` or modify the routing rules.
- When `foreign_key_checks=1`, DM does not support `syncer.compact` or `syncer.multiple-rows`, because these options can change DML statement boundaries and foreign key execution semantics.
- When `foreign_key_checks=1` and `worker-count > 1`, DM rejects hot configuration updates that can change foreign key causality semantics, including updates to `worker-count`, `case-sensitive`, routing rules, `block-allow-list` or `black-white-list` rules, binlog event filtering rules, and `foreign_key_checks`. To change these settings, stop the task and restart it with the modified configuration.
- When `foreign_key_checks=1`, the `block-allow-list` must include all ancestor tables in the foreign key dependency chain. If you filter out ancestor tables, DM pauses the task with an error during incremental replication.
- When `foreign_key_checks=1`, foreign key metadata must be consistent between the source and downstream. If DM detects inconsistencies, run `binlog-schema update --from-target` to resynchronize the metadata.
- When you enable `foreign_key_checks=1` in safe mode, DM does not correctly replicate `ON UPDATE CASCADE` if an `UPDATE` modifies primary key or unique key values. DM rewrites such statements as `DELETE` + `REPLACE`, which triggers `ON DELETE` actions instead of `ON UPDATE` actions. In this case, DM rejects the statement and pauses the task. DM correctly replicates `UPDATE` statements that do not modify key values.

In versions earlier than v8.5.6, DM creates foreign key constraints in the downstream but does not enforce them because it sets the session variable [`foreign_key_checks=OFF`](/system-variables.md#foreign_key_checks). As a result, cascading operations are not replicated to the downstream.

### MariaDB notes

- For MariaDB **10.5.11 and later**, the DM **precheck fails** due to privilege name changes (for example, `BINLOG MONITOR`, `REPLICATION SLAVE ADMIN`, `REPLICATION MASTER ADMIN`). The error appears as `[code=26005] fail to check synchronization configuration` in the replication privilege, dump privilege, and dump connection number checkers.
- You can **bypass the precheck** by adding `ignore-checking-items: ["all"]` in the DM task. See [DM precheck](/dm/dm-precheck.md) for details.
- For MariaDB 11.4 and later, you must set the [`binlog_legacy_event_pos`](https://mariadb.com/docs/server/ha-and-performance/standard-replication/replication-and-binary-log-system-variables#binlog_legacy_event_pos) variable to `ON`.
- Before you start DM on a new MariaDB instance, verify that `gtid_binlog_pos` is not empty. If it is empty, execute at least one transaction to initialize it. Otherwise, DM might fail to track MariaDB GTIDs. For details, see [pingcap/tiflow#12423](https://github.com/pingcap/tiflow/issues/12423).

## Target databases

> **Warning:**
>
> DM v5.3.0 is not recommended. Enabling GTID replication without relay log in DM v5.3.0 might cause data replication to fail, although the probability is low.

| Target database | Compatibility level | DM version |
| - | - | - |
| TiDB 8.x | GA | ≥ 5.3.1 |
| TiDB 7.x | GA | ≥ 5.3.1 |
| TiDB 6.x | GA | ≥ 5.3.1 |
| TiDB 5.4 | GA | ≥ 5.3.1 |
| TiDB 5.3 | GA | ≥ 5.3.1 |
| TiDB 5.2 | GA | ≥ 2.0.7, recommended: 5.4 |
| TiDB 5.1 | GA | ≥ 2.0.4, recommended: 5.4 |
| TiDB 5.0 | GA | ≥ 2.0.4, recommended: 5.4 |
| TiDB 4.x | GA | ≥ 2.0.1, recommended: 2.0.7 |
| TiDB 3.x | GA | ≥ 2.0.1, recommended: 2.0.7 |
| MySQL | Experimental | |
| MariaDB | Experimental | |
