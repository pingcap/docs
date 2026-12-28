---
title: FLUSH STATUS | TiDB SQL Statement Reference
summary: An overview of the usage of FLUSH STATUS for the TiDB database.
aliases: ['/docs/dev/sql-statements/sql-statement-flush-status/','/docs/dev/reference/sql/statements/flush-status/']
---

# FLUSH STATUS

Starting from v8.5.9 and v9.0.0, the `FLUSH STATUS` statement resets [`tidb_keys_examined`](/status-variables.md#tidb_keys_examined-new-in-v859-and-v900) to `0` for the current session. It leaves the [`tidb_max_keys_read`](/system-variables.md#tidb_max_keys_read-new-in-v859-and-v900) setting unchanged. Executing `FLUSH STATUS` requires the `RELOAD` privilege.

## Synopsis

```ebnf+diagram
FlushStmt ::=
    'FLUSH' NoWriteToBinLogAliasOpt FlushOption

NoWriteToBinLogAliasOpt ::=
    ( 'NO_WRITE_TO_BINLOG' | 'LOCAL' )?

FlushOption ::=
    'PRIVILEGES'
|   'STATUS'
|    'TIDB' 'PLUGINS' PluginNameList
|    'HOSTS'
|   LogTypeOpt 'LOGS'
|   TableOrTables TableNameListOpt WithReadLockOpt
```

## Examples

In the same session, create a table with three rows. Reset the counter to zero, then scan the entire table and check the counter.

```sql
CREATE TABLE flush_status_demo (id INT PRIMARY KEY);
INSERT INTO flush_status_demo VALUES (1), (2), (3);
FLUSH STATUS;
SELECT COUNT(*) FROM flush_status_demo;
```

```
+----------+
| COUNT(*) |
+----------+
|        3 |
+----------+
```

```sql
SHOW SESSION STATUS LIKE 'tidb_keys_examined';
```

```
+--------------------+-------+
| Variable_name      | Value |
+--------------------+-------+
| tidb_keys_examined | 3     |
+--------------------+-------+
```

Run `FLUSH STATUS` again to reset the counter for the current session from `3` to `0`.

```sql
FLUSH STATUS;
SHOW SESSION STATUS LIKE 'tidb_keys_examined';
```

```
+--------------------+-------+
| Variable_name      | Value |
+--------------------+-------+
| tidb_keys_examined | 0     |
+--------------------+-------+
```

Drop the example table.

```sql
DROP TABLE flush_status_demo;
```

## MySQL compatibility

* This statement is compatible with MySQL.

## See also

* [SHOW \[GLOBAL|SESSION\] STATUS](/sql-statements/sql-statement-show-status.md)
* [Server Status Variables](/status-variables.md)
