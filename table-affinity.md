---
title: Table-Level Data Affinity
summary: Learn how to configure affinity constraints for tables or partitions to control Region replica distribution and how to view the scheduling status.
---

# Table-Level Data Affinity <span class="version-mark">New in v8.5.5 and v9.0.0</span>

> **Warning:**
>
> This feature is experimental. It is not recommended that you use it in the production environment. It might be changed or removed without prior notice. If you find a bug, you can report an [issue](https://github.com/pingcap/tidb/issues) on GitHub.

Table-level data affinity is a PD mechanism for scheduling data distribution at the table level. This mechanism controls how Leader and Voter replicas for Regions of the same table or partition are distributed across a TiKV cluster.

When you enable PD affinity scheduling and set the `AFFINITY` option of a table to `table` or `partition`, PD groups Regions belonging to the same table or partition into the same affinity group. During scheduling, PD prioritizes placing the Leader and Voter replicas of these Regions on the same subset of a few TiKV nodes. This reduces network latency caused by cross-node access during queries, thereby improving query performance.

## Limitations

Before using table-level data affinity, note the following limitations:

- If PD is deployed in [Microservices Mode](/pd-microservices.md), use TiDB v8.5.7 or later for this feature. Earlier versions have limitations in this deployment mode.
- This feature does not work with [Temporary tables](/temporary-tables.md) and [views](/views.md).
- After data affinity is configured for a [partitioned table](/partitioned-table.md), **modifying the table partitioning scheme is not supported**, including adding, dropping, reorganizing, or swapping partitions. To change the partitioning scheme, you must first remove the affinity configuration for that table.
- **Evaluate disk capacity in advance for large data volumes**: after affinity is enabled, PD prioritizes scheduling Regions of a table or partition to the same subset of a few TiKV nodes. For tables or partitions with large data volumes, this might significantly increase disk usage on these nodes. It is recommended to evaluate disk capacity and monitor it in advance.
- Data affinity affects only the distribution of Leader and Voter replicas. If a table has Learner replicas (such as TiFlash), their distribution is not affected by affinity settings.

## Prerequisites

PD affinity scheduling is disabled by default. Before setting affinity for tables or partitions, you must enable and configure this feature.

1. Set the PD configuration item [`schedule.affinity-schedule-limit`](/pd-configuration-file.md#affinity-schedule-limit-new-in-v855-and-v900) to a value greater than `0` to enable affinity scheduling.

    For example, the following command sets the value to `4`, allowing PD to run up to four affinity scheduling tasks concurrently:

    ```bash
    pd-ctl config set schedule.affinity-schedule-limit 4
    ```

2. (Optional) Modify the PD configuration item [`schedule.max-affinity-merge-region-size`](/pd-configuration-file.md#max-affinity-merge-region-size-new-in-v855-and-v900) as needed. It controls the size threshold for automatically merging adjacent small Regions within the same affinity group and derives the automatic Region split-suppression threshold:

    - Classic TiDB architecture: defaults to `256` MiB (`10,000` keys/MiB), deriving an automatic split-suppression threshold of `(256 + 10) * 4 = 1064` MiB (`10,640,000` keys).
    - TiDB X (NextGen) architecture: defaults to `1024` MiB (`100,000` keys/MiB), deriving an automatic split-suppression threshold of `(1024 + 10) * 4 = 4136` MiB (`413,600,000` keys).
    - Setting `schedule.max-affinity-merge-region-size` to `0` disables both automatic affinity Region merges and automatic split suppression.

## Usage

This section describes how to configure affinity for tables or partitions, configure the affinity balance policy, and view affinity scheduling status.

### Configure table or partition affinity

You can configure table or partition affinity using the `AFFINITY` option in `CREATE TABLE` or `ALTER TABLE` statements.

| Affinity level | Scope | Effect |
|---|---|---|
| `AFFINITY='table'` | Non-partitioned table | Enables affinity for the table. PD creates a single affinity group for all Regions of the table. |
| `AFFINITY='partition'` | Partitioned table | Enables affinity for each partition in the table. PD creates a separate affinity group for the Regions of each partition. For example, for a table with four partitions, PD creates four independent affinity groups. |
| `AFFINITY=''` or `AFFINITY='none'` | Tables configured with `AFFINITY='table'` or `AFFINITY='partition'` | Disables affinity for the table or partitions. When you disable affinity, PD deletes the corresponding affinity group for the target table or partition, so Regions of that table or partition are no longer subject to affinity scheduling constraints. Automatic Region splitting in TiKV reverts to the default behavior within a maximum of 10 minutes. |

**Examples**

Enable affinity when creating a non-partitioned table:

```sql
CREATE TABLE t1 (a INT) AFFINITY = 'table';
```

Enable affinity for each partition when creating a partitioned table:

```sql
CREATE TABLE tp1 (a INT)
  AFFINITY = 'partition'
  PARTITION BY HASH(a) PARTITIONS 4;
```

Enable affinity for an existing non-partitioned table:

```sql
CREATE TABLE t2 (a INT);
ALTER TABLE t2 AFFINITY = 'table';
```

Disable table affinity:

```sql
ALTER TABLE t1 AFFINITY = '';
```

### Configure affinity balance policy <span class="version-mark">New in v9.0.0</span>

Starting from v9.0.0, after affinity is enabled for a table or partition, you can use the `AFFINITY_POLICY` option in an `ALTER TABLE` statement to configure the balance policy of affinity groups and control whether PD automatically adjusts their target stores in the background:

- Table-level syntax (applies to all affinity groups of the table; supported for tables with `AFFINITY = 'table'` or `AFFINITY = 'partition'` enabled):

    ```sql
    ALTER TABLE <table_name> AFFINITY_POLICY = '<auto|fixed>';
    ```

- Partition-level syntax (supported only for partitioned tables with `AFFINITY = 'partition'` enabled; executing it on a table without affinity or without partition-level affinity returns an error):

    ```sql
    ALTER TABLE <table_name> PARTITION <partition_name> AFFINITY_POLICY = '<auto|fixed>';
    ```

The `=` sign in the statement is optional, and policy values are case-insensitive. Valid values are as follows:

| Policy value | Effect |
|---|---|
| `'auto'` (default) | Allows PD to automatically adjust the target stores of the affinity group in the background according to the table-level balance policy to balance distribution across nodes. |
| `'fixed'` | Pins the current target stores of the affinity group so that it does not participate in background affinity group rebalancing by PD (except when nodes become unavailable, such as due to node failure or decommissioning). |

> **Note:**
>
> - `AFFINITY_POLICY` must be executed as the sole operation in an `ALTER TABLE` statement and cannot be combined with other `ALTER TABLE` changes in the same statement (a leading `ALGORITHM = ...` clause is supported).
> - When you execute a table-level `ALTER TABLE <table_name> AFFINITY_POLICY = '<auto|fixed>'` statement on a partitioned table, TiDB submits policy updates to PD in batches. If a PD error occurs mid-batch, the statement fails in a partially succeeded state: partitions in committed batches keep the new policy, while remaining partitions retain the previous policy. In this case, run [`SHOW AFFINITY`](/sql-statements/sql-statement-show-affinity.md) to inspect the `Balance_policy` of each partition, and re-execute the same idempotent `ALTER TABLE ... AFFINITY_POLICY` statement after troubleshooting so all partitions converge to the target policy.

**Examples**

Set the affinity balance policy of a non-partitioned table `t2` to `'fixed'`:

```sql
ALTER TABLE t2 AFFINITY_POLICY = 'fixed';
```

Set the affinity balance policy of partition `p0` in partitioned table `tp1` to `'fixed'`:

```sql
ALTER TABLE tp1 PARTITION p0 AFFINITY_POLICY = 'fixed';
```

Reset the affinity balance policy of all affinity groups in partitioned table `tp1` to `'auto'`:

```sql
ALTER TABLE tp1 AFFINITY_POLICY = 'auto';
```

### View affinity information

You can view table or partition affinity information in the following ways:

- Execute the [`SHOW AFFINITY`](/sql-statements/sql-statement-show-affinity.md) statement to view the scheduling status (`Status` column) and affinity balance policy (`Balance_policy` column, introduced in v9.0.0, with values `auto`, `fixed`, or `NULL` when the corresponding PD affinity group does not exist or is unavailable; in versions earlier than v9.0.0 such as v8.5.5, `SHOW AFFINITY` returns only the first 8 columns without `Balance_policy`) for tables or partitions with affinity enabled. The meanings of the values in the `Status` column are as follows:

    - `Pending`: PD has not started affinity scheduling for the table or partition, such as when Leaders or Voters are not yet determined.
    - `Preparing`: PD is scheduling Regions to meet affinity requirements.
    - `Stable`: all Regions have reached the target distribution.

- Query the [`INFORMATION_SCHEMA.TABLES`](/information-schema/information-schema-tables.md) table and check the `TIDB_AFFINITY` column for the affinity level of a table.
- Query the [`INFORMATION_SCHEMA.PARTITIONS`](/information-schema/information-schema-partitions.md) table and check the `TIDB_AFFINITY` column for the affinity level of a partition.

## Notes

- **Automatic splitting and split suppression of Regions**: when a Region belongs to an affinity group and affinity is in effect, PD automatically derives a split-suppression threshold from [`schedule.max-affinity-merge-region-size`](/pd-configuration-file.md#max-affinity-merge-region-size-new-in-v855-and-v900) using the formula `(max-affinity-merge-region-size + 10) * 4` MiB, suppressing automatic Region splitting by default to avoid creating too many Regions that could weaken the affinity effect:

    - Classic TiDB architecture: `schedule.max-affinity-merge-region-size` defaults to `256` MiB (`10,000` keys/MiB), deriving an automatic split-suppression threshold of `(256 + 10) * 4 = 1064` MiB (`10,640,000` keys).
    - TiDB X (NextGen) architecture: `schedule.max-affinity-merge-region-size` defaults to `1024` MiB (`100,000` keys/MiB), deriving an automatic split-suppression threshold of `(1024 + 10) * 4 = 4136` MiB (`413,600,000` keys).
    - Automatic splitting is triggered only when a Region exceeds the derived size or key-count threshold. Setting `schedule.max-affinity-merge-region-size` to `0` disables both automatic affinity Region merges and automatic split suppression. Note that splits triggered by components other than TiKV or PD (such as manual splits triggered by [`SPLIT TABLE`](/sql-statements/sql-statement-split-region.md)) are not subject to this restriction.

- **Degradation and expiration mechanism**: if the TiKV nodes hosting the target Leaders or Voters in an affinity group become unavailable (for example, due to node failure or insufficient disk space), if a Leader is evicted, or if there is a conflict with existing placement rules, PD marks the affinity group as degraded. During degradation, affinity scheduling for the corresponding table or partition is paused.

    - If the affected nodes recover within 10 minutes, PD resumes scheduling based on the original affinity settings.
    - If the affected nodes do not recover within 10 minutes, the affinity group is marked as expired. At this point, PD restores normal scheduling behavior (the status in [`SHOW AFFINITY`](/sql-statements/sql-statement-show-affinity.md) returns to `Pending`), and automatically updates Leaders and Voters in the affinity group to re-enable affinity scheduling.

- **Lifecycle and compatibility of affinity balance policy**:

    - The affinity balance policy is stored in PD runtime affinity group metadata rather than persisted in TiDB table schema definitions. Therefore, [`SHOW CREATE TABLE`](/sql-statements/sql-statement-show-create-table.md), `CREATE TABLE ... LIKE`, and [Dumpling](/dumpling-overview.md) do not include or copy this runtime policy.
    - When an affinity group is recreated by `TRUNCATE TABLE` or `TRUNCATE PARTITION`, the new affinity group inherits the `Balance_policy` of the original affinity group.
    - When you disable affinity with `ALTER TABLE ... AFFINITY = ''` (or `'none'`) and re-enable it later, the `Balance_policy` of the new affinity group resets to `'auto'`.
    - **[`FLASHBACK CLUSTER`](/sql-statements/sql-statement-flashback-cluster.md)**: in the classic TiDB architecture, `FLASHBACK CLUSTER` does not roll back PD runtime `Balance_policy` changes (for example, flashing back to a point before `'fixed'` was configured does not automatically revert the policy to `'auto'`). After flashback completes, check `Balance_policy` for each table or partition using `SHOW AFFINITY` and re-adjust it with `ALTER TABLE ... AFFINITY_POLICY` as needed. In the TiDB X (NextGen) architecture, `FLASHBACK CLUSTER` is not supported and returns MySQL error `1235`.
    - **Backup and restore (BR, PITR, and snapshot backup)**:
        - TiDB Cloud NextGen (TiDB X) snapshot backup and restore automatically preserve PD affinity groups, balance policies, and key-range rules.
        - Classic [BR](/br/backup-and-restore-overview.md) and [PITR](/br/br-pitr-guide.md) restore table `AFFINITY` schema definitions, while PD runtime affinity groups are automatically recreated within 5 to 10 minutes by the TiDB DDL Owner background reconciler using the default `'auto'` policy. To retain `'fixed'` policies across backup or migration, record the policies of tables and partitions with `SHOW AFFINITY` before backup and track any subsequent policy changes with their timestamps during log backup. After restore completes, first run `SHOW AFFINITY` to confirm that the affinity groups for the target tables or partitions have been recreated, then re-apply `ALTER TABLE ... AFFINITY_POLICY = 'fixed'` on the target tables or partitions according to the recorded policies at the target restore point, and verify with `SHOW AFFINITY`.
    - **Data replication and migration ([DM](/dm/dm-overview.md) and [TiCDC](/ticdc/ticdc-overview.md))**:
        - **TiCDC**: According to the [TiCDC DDL replication allowlist](/ticdc/ticdc-ddl.md) in v8.5.5 and v9.0.0, `CREATE TABLE` is included in the allowlist. For tables eligible for replication whose `CREATE TABLE` events are not excluded by event filters, when both TiCDC (v8.5.5 or v9.0.0 and later) and the downstream TiDB cluster (v8.5.5 or v9.0.0 and later) support `AFFINITY`, the `AFFINITY` table option in `CREATE TABLE` is replicated with the DDL statement, and newly created downstream groups use the default `'auto'` policy. `ALTER TABLE ... AFFINITY` and `ALTER TABLE ... AFFINITY_POLICY` (introduced in TiDB v9.0.0) are not in the TiCDC DDL allowlist in v8.5.5 or v9.0.0, so TiCDC does not replicate those `ALTER TABLE` changes downstream in these versions.
        - **DM**: DM primarily migrates data from upstream MySQL or MariaDB instances (which do not natively support `AFFINITY` or `AFFINITY_POLICY`). For `CREATE TABLE` statements containing TiDB-specific `AFFINITY` syntax, DM (v8.5.5 or v9.0.0 and later) can parse and forward the `AFFINITY` table option when replicating to downstream TiDB v8.5.5 or v9.0.0 and later (newly created downstream groups use the default `'auto'` policy). However, DM's built-in TiDB parser and schema tracker in current releases (including v8.5.5 and v9.0.0) do not yet support tracking `ALTER TABLE ... AFFINITY` or parsing `ALTER TABLE ... AFFINITY_POLICY`, even when the downstream TiDB cluster is v9.0.0 or later. After migration or during replication, check downstream tables using `SHOW AFFINITY` and execute `ALTER TABLE ... AFFINITY` or `ALTER TABLE ... AFFINITY_POLICY` directly on the downstream TiDB cluster as needed.
    - When upgrading a cluster to use the `AFFINITY_POLICY` feature, upgrade PD first and then upgrade TiDB.

## Related statements and configurations

- `AFFINITY` option in [`CREATE TABLE`](/sql-statements/sql-statement-create-table.md), and `AFFINITY` and `AFFINITY_POLICY` options in [`ALTER TABLE`](/sql-statements/sql-statement-alter-table.md)
- [`SHOW AFFINITY`](/sql-statements/sql-statement-show-affinity.md)
- PD configuration items: [`schedule.affinity-schedule-limit`](/pd-configuration-file.md#affinity-schedule-limit-new-in-v855-and-v900) and [`schedule.max-affinity-merge-region-size`](/pd-configuration-file.md#max-affinity-merge-region-size-new-in-v855-and-v900)