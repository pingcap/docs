---
title: Database-Level Read-Only Mode
summary: Learn how to set individual TiDB databases to read-only for migration and validation, and understand write restrictions and privileges.
---

# Database-Level Read-Only Mode

Starting from v8.5.9 and v9.0.0, TiDB supports database-level read-only mode, which restricts writes to an individual database while keeping ordinary queries available. Use it for migration cutover or validation while other databases remain writable.

Databases created with `CREATE DATABASE` are writable by default. The setting persists across TiDB nodes and restarts. For cluster-wide control, use [`tidb_super_read_only`](/system-variables.md#tidb_super_read_only-new-in-v531) or [`tidb_restricted_read_only`](/system-variables.md#tidb_restricted_read_only-new-in-v520).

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

Without the bypass privilege, writes fail:

```sql
INSERT INTO app.orders VALUES (2);
```

```text
ERROR 3989 (HY000): Schema 'app' is in read only mode.
```

Check [`INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS`](/information-schema/information-schema-schemata-extensions.md):

```sql
SELECT SCHEMA_NAME, OPTIONS
FROM INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS
WHERE SCHEMA_NAME = 'app';
```

`OPTIONS` is `READ ONLY=1` for a read-only database, or empty for a writable database. [`SHOW CREATE DATABASE app`](/sql-statements/sql-statement-show-create-database.md) also shows `/* READ ONLY = 1 */` for read-only databases.

To restore write access:

```sql
ALTER DATABASE app READ ONLY = 0;
```

`READ ONLY = DEFAULT` also restores write access. For complete syntax, see [`ALTER DATABASE`](/sql-statements/sql-statement-alter-database.md).

## Transaction behavior

When you enable read-only mode, TiDB waits for existing transactions that have accessed tables in the database to finish, including read transactions on other nodes. Once the read-only setting has propagated, TiDB rejects writes from new transactions unless the user has been explicitly granted `RESTRICTED_REPLICA_WRITER_ADMIN`, directly or through an active role. This restriction remains in effect after the transition completes. While TiDB waits, existing transactions may still perform ordinary writes to tables they accessed before the transition. Wait for `ALTER DATABASE ... READ ONLY = 1` to complete before treating the transition as finished.

If existing transactions prevent the statement from completing, wait for them to finish or cancel the DDL using [`ADMIN CANCEL DDL JOBS`](/sql-statements/sql-statement-admin-cancel-ddl.md). If the `ALTER DATABASE ... READ ONLY = 1` statement fails or is canceled, TiDB rolls back the read-only setting. Disabling read-only mode does not require TiDB to wait for existing transactions to finish.

A transaction that started before the state change but first accesses the database after the change can fail with error `8028`. Retry the transaction.

## SQL behavior and privileges

Without the bypass privilege, the following restrictions apply:

| Operation | Behavior |
| --- | --- |
| Ordinary `SELECT`, `SHOW`, and `USE` | Allowed. |
| `INSERT`, `REPLACE`, `UPDATE`, `DELETE`, `LOAD DATA`, and `IMPORT INTO` | Rejected for read-only write targets. |
| DDL that modifies a read-only database or its objects, including tables, views, indexes, and sequences | Rejected, except changing the database's `READ ONLY` setting or compacting TiFlash replicas. |
| Index maintenance | `ADMIN RECOVER INDEX` and `ADMIN CLEANUP INDEX` are rejected for indexes in a read-only database. |
| Locking reads | Rejected when the actual lock target is in a read-only database. |
| `NEXTVAL` and `SETVAL` | Rejected for sequences in a read-only database. |
| Temporary tables | Creation and writes are restricted, including writes to existing local temporary tables. |
| TTL deletion | Cannot delete rows in a read-only database. |

Cross-database checks cover write targets, foreign-key cascades, and both databases in table moves. Reading a read-only database while writing to a writable database is allowed.

Explicitly granting [`RESTRICTED_REPLICA_WRITER_ADMIN`](/privilege-management.md#dynamic-privileges) to a user or active role permits bypassing read-only restrictions. Operation-specific privileges are still required. `SUPER` alone is insufficient. Prepared execution rechecks current bypass privileges and roles.

## Compatibility and limitations

- `READ ONLY` is supported by `ALTER DATABASE`, but not `CREATE DATABASE`. Specify it separately from character set, collation, or placement options.
- Compared with MySQL 8.0, TiDB also restricts local temporary tables and can reject write statements during `PREPARE`. `EXPLAIN` of restricted writes can also return error `3989`.
- Cluster-wide read-only restrictions still apply. Setting a database to writable does not override them.
- `IMPORT INTO` checks read-only mode at statement entry. A physical import that already started can continue after the database becomes read-only. Finish or cancel such imports before relying on unchanged data.
- With the deprecated batch DML feature enabled (`tidb_enable_batch_dml = ON` and `tidb_dml_batch_size > 0`), batch DML statements outside an explicit transaction can commit some batches before the database becomes read-only and then fail on a subsequent batch. This applies to `INSERT` with `tidb_batch_insert = ON` and `DELETE` with `tidb_batch_delete = ON`. Previously committed batches are not rolled back. Let the statement finish before enabling read-only mode, and check for committed changes before retrying a failed statement.

### Tool compatibility

| Tool | Behavior |
| --- | --- |
| TiDB Lightning | If you use the `local` backend to import data into existing tables, TiDB Lightning can write directly to TiKV even when the database is read-only. You must finish or cancel these physical imports before relying on the database remaining unchanged. TiDB enforces SQL write restrictions for logical imports. |
| BR and SQL `BACKUP` / `RESTORE` | If you need to block ordinary writes during and after a restore into an existing database, you must enable read-only mode and wait for `ALTER DATABASE ... READ ONLY = 1` to complete before starting the restore. BR and SQL `RESTORE` can still restore tables and sequences into that read-only database. During a snapshot restore, a newly created database inherits the backed-up read-only setting, while an existing database keeps its current setting. PITR also keeps the current setting of an existing target database, which might differ from the source setting at the selected time. If the target database is writable, users can write to restored tables before read-only protection takes effect. You should check `INFORMATION_SCHEMA.SCHEMATA_EXTENSIONS` after restoring. |
| Dumpling | You can export read-only databases with Dumpling. If you replay the exported `CREATE DATABASE` statements, the `/* READ ONLY = 1 */` comment does not enable read-only mode. You must enable read-only mode separately if required. |
| TiCDC v8.5.8 | TiCDC does not replicate database read-only DDL to MySQL downstream databases. You need to manage the downstream read-only setting separately if required. |
| DM v8.5.8 | If DM encounters an upstream `ALTER DATABASE ... READ ONLY` statement, it pauses with a parsing error. You must explicitly skip the statement before DM can resume. If the downstream database is read-only, TiDB rejects writes from DM unless its replication user has the read-only bypass privilege. |

## See also

- [`ALTER DATABASE`](/sql-statements/sql-statement-alter-database.md)
- [`SCHEMATA_EXTENSIONS`](/information-schema/information-schema-schemata-extensions.md)
- [Privilege Management](/privilege-management.md)
