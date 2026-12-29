---
title: Database-Level Read-Only Mode
summary: Learn how to set individual TiDB databases to read-only for migration and validation, and understand write restrictions and privileges.
---

# Database-Level Read-Only Mode

Starting from v8.5.9 and v9.0.0, TiDB supports database-level read-only mode. During a migration cutover or data validation, you can set a single database to read-only to restrict writes to it. Users can still run ordinary queries on that database, and other databases can remain writable.

Databases created with `CREATE DATABASE` are writable by default. The read-only setting applies across all TiDB nodes and persists after restarts. To restrict writes across the entire cluster, use [`tidb_super_read_only`](/system-variables.md#tidb_super_read_only-new-in-v531) or [`tidb_restricted_read_only`](/system-variables.md#tidb_restricted_read_only-new-in-v520).

## Prerequisites

- All TiDB nodes must support this feature before you enable it or restore read-only database metadata.
- Changing the setting requires the `ALTER` privilege on the database.
- System databases, including `mysql`, `sys`, `INFORMATION_SCHEMA`, `PERFORMANCE_SCHEMA`, and `METRICS_SCHEMA`, cannot be set to read-only.

## Set and check read-only mode

Create a database and enable read-only mode:

```sql
CREATE DATABASE app;
CREATE TABLE app.orders (id INT PRIMARY KEY);
INSERT INTO app.orders VALUES (1);
ALTER DATABASE app READ ONLY = 1;
```

Queries remain available:

```sql
SELECT * FROM app.orders;
```

If you lack the privilege to bypass read-only restrictions, the following write fails:

```sql
INSERT INTO app.orders VALUES (2);
```

```text
ERROR 3989 (HY000): Schema 'app' is in read only mode.
```

To check whether the database is read-only, query [`INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS`](/information-schema/information-schema-schemata-extensions.md):

```sql
SELECT SCHEMA_NAME, OPTIONS
FROM INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS
WHERE SCHEMA_NAME = 'app';
```

If the database is read-only, the `OPTIONS` column contains `READ ONLY=1`, and the output of [`SHOW CREATE DATABASE app`](/sql-statements/sql-statement-show-create-database.md) also includes `/* READ ONLY = 1 */`. If the database is writable, the `OPTIONS` column contains an empty string.

To restore write access:

```sql
ALTER DATABASE app READ ONLY = 0;
```

`READ ONLY = DEFAULT` also restores write access. For complete syntax, see [`ALTER DATABASE`](/sql-statements/sql-statement-alter-database.md).

## Transaction behavior

When you enable read-only mode, TiDB waits for existing transactions that have accessed tables in the database to finish, including read transactions on other nodes. Once the read-only setting has propagated, TiDB rejects writes to that database from new transactions unless the user issuing the write has been explicitly granted `RESTRICTED_REPLICA_WRITER_ADMIN`, directly or through an active role. This restriction remains in effect after the transition completes. While TiDB waits, existing transactions may still perform ordinary writes to tables they accessed before the transition. The transition is complete only when `ALTER DATABASE ... READ ONLY = 1` succeeds.

If existing transactions prevent the statement from completing, wait for them to finish or cancel the DDL using [`ADMIN CANCEL DDL JOBS`](/sql-statements/sql-statement-admin-cancel-ddl.md). If the `ALTER DATABASE ... READ ONLY = 1` statement fails or is canceled, TiDB rolls back the read-only setting. Disabling read-only mode does not require TiDB to wait for existing transactions to finish.

A transaction that starts before the read-only setting changes but first accesses the database after the change can fail with error `8028`. Retry the transaction.

## SQL behavior and privileges

Without the bypass privilege, the following restrictions apply:

| Operation | Behavior |
| --- | --- |
| Ordinary `SELECT`, `SHOW`, and `USE` | Allowed. |
| `INSERT`, `REPLACE`, `UPDATE`, `DELETE`, `LOAD DATA`, and `IMPORT INTO` | TiDB rejects writes to a read-only database. |
| DDL that modifies a read-only database or its objects, including tables, views, indexes, and sequences | TiDB rejects these statements except for two operations: changing the database's `READ ONLY` setting and using [`ALTER TABLE ... COMPACT`](/sql-statements/sql-statement-alter-table-compact.md) to compact TiFlash replicas. |
| Index maintenance | `ADMIN RECOVER INDEX` and `ADMIN CLEANUP INDEX` are rejected for indexes in a read-only database. |
| Locking reads | TiDB rejects the read if the object to be locked is in a read-only database. |
| `NEXTVAL` and `SETVAL` | You cannot call these functions on sequences in a read-only database. |
| Temporary tables | Creation and writes are restricted, including writes to existing local temporary tables. |
| TTL deletion | Cannot delete rows in a read-only database. |

For cross-database operations, TiDB checks write targets and cascading foreign key actions. When you move a table between databases, TiDB checks both the source and destination databases. You can read from a read-only database while writing to a writable database.

To bypass read-only restrictions, you must be explicitly granted [`RESTRICTED_REPLICA_WRITER_ADMIN`](/privilege-management.md#dynamic-privileges), either directly or through an active role. `SUPER` alone is insufficient. You still need the privileges required for the operation. When you execute a prepared statement, TiDB rechecks your current roles and whether you can bypass read-only restrictions.

## Compatibility and limitations

- `READ ONLY` is supported by `ALTER DATABASE`, but not `CREATE DATABASE`. Specify it separately from character set, collation, or placement options.
- Compared with MySQL 8.0, TiDB also restricts local temporary tables and can reject write statements during `PREPARE`. `EXPLAIN` of restricted writes can also return error `3989`.
- Cluster-wide read-only restrictions still apply even if you make an individual database writable.
- When you start an `IMPORT INTO` statement, TiDB checks whether the target database is read-only. A physical import that already started can continue after the database becomes read-only. If you need the data to remain unchanged, first wait for these imports to finish or cancel them.
- With the deprecated batch DML feature enabled (`tidb_enable_batch_dml = ON` and `tidb_dml_batch_size > 0`), batch DML statements outside an explicit transaction can commit some batches before the database becomes read-only and then fail on a subsequent batch. This applies to `INSERT` with `tidb_batch_insert = ON` and `DELETE` with `tidb_batch_delete = ON`. Previously committed batches are not rolled back. Let the statement finish before enabling read-only mode, and check for committed changes before retrying a failed statement.

### Tool compatibility

| Tool | Behavior |
| --- | --- |
| TiDB Lightning | If you use the `local` backend to import data into existing tables, TiDB Lightning can write directly to TiKV even when the database is read-only. If you need the data to remain unchanged, you must first wait for these physical imports to finish or cancel them. TiDB enforces SQL write restrictions for logical imports. |
| BR and SQL `BACKUP` / `RESTORE` | If you need to block ordinary writes during and after a restore into an existing database, you must enable read-only mode and wait for `ALTER DATABASE ... READ ONLY = 1` to succeed before starting the restore. BR and SQL `RESTORE` can still restore tables and sequences into that read-only database. During a snapshot restore, a newly created database inherits the backed-up read-only setting, while an existing database keeps its current setting. Point-in-time recovery (PITR) also preserves an existing target database's read-only setting, which might differ from the source database's setting at the selected time. If the target database is writable, users can write to restored tables before read-only protection takes effect. After the restore, query `INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS` to verify the target database's read-only setting. |
| Dumpling | You can export read-only databases with Dumpling. If you replay the exported `CREATE DATABASE` statements, the `/* READ ONLY = 1 */` comment does not enable read-only mode. You must enable read-only mode separately if required. |
| TiCDC | If the downstream database is MySQL, TiCDC does not replicate DDL statements that change a database's read-only setting. If needed, configure the downstream read-only setting separately. |
| DM | If DM pauses because it cannot parse an upstream `ALTER DATABASE ... READ ONLY` statement, you can skip the statement to resume replication. If the downstream database is read-only, TiDB rejects writes from DM unless its replication user has the read-only bypass privilege. |

## See also

- [`ALTER DATABASE`](/sql-statements/sql-statement-alter-database.md)
- [`SCHEMATA_EXTENSIONS`](/information-schema/information-schema-schemata-extensions.md)
- [Privilege Management](/privilege-management.md)
