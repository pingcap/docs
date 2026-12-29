---
title: ALTER MATERIALIZED VIEW LOG | TiDB SQL Statement Reference
summary: Learn how to use ALTER MATERIALIZED VIEW LOG to modify a materialized view log in TiDB.
---

# ALTER MATERIALIZED VIEW LOG

The `ALTER MATERIALIZED VIEW LOG` statement changes the purge configuration or adds columns to a materialized view log. You can specify multiple actions in one statement by separating them with commas.

## Synopsis

```ebnf+diagram
AlterMaterializedViewLogStmt ::=
    'ALTER' 'MATERIALIZED' 'VIEW' 'LOG' 'ON' TableName AlterMaterializedViewLogActionList

AlterMaterializedViewLogActionList ::=
    AlterMaterializedViewLogAction ( ',' AlterMaterializedViewLogAction )*

AlterMaterializedViewLogAction ::=
    AlterMLogPurgeClause
|   'ADD' ColumnKeywordOpt '(' ColumnList ')'

AlterMLogPurgeClause ::=
    MLogPurgeClause
|   'PURGE'

MLogPurgeClause ::=
    'PURGE' 'IMMEDIATE'
|   'PURGE' MLogStartWithOpt 'NEXT' Expression

MLogStartWithOpt ::=
    ( 'START' 'WITH' Expression )?
```

The `PURGE` clause replaces the entire purge schedule. To change only the start time, repeat the existing `NEXT` expression after `START WITH`. Specifying `START WITH` alone returns syntax error `1064` and leaves the schedule unchanged. To disable automatic purge, specify `PURGE` alone. TiDB recognizes the `PURGE IMMEDIATE` syntax but rejects it with error `8200`.

`START WITH` and `NEXT` expressions must have a result type of `DATE`, `DATETIME`, or `TIMESTAMP`. They cannot reference user-defined variables, system variables, or session-dependent functions such as `DATABASE()` and `SCHEMA()`. TiDB also rejects `SLEEP()` and `BENCHMARK()`.

TiDB evaluates each specified expression before submitting the DDL job. It evaluates `NEXT` even if `START WITH` specifies a future time or evaluates to `NULL`. If either expression raises an error, TiDB rejects the statement.

TiDB accepts a `NULL` result. If `NEXT` returns `NULL` when TiDB calculates the next purge time, TiDB stops scheduling automatic purges and writes an `ERROR` entry to the server log. For more information, see [Troubleshooting](/materialized-views.md#automatic-refresh-or-log-purge-stops).

If TiDB saves the new purge schedule but cannot update the next purge time due to a lock conflict or another error, `ALTER MATERIALIZED VIEW LOG` succeeds with a warning. Run `SHOW WARNINGS` immediately after the statement to view the warning. TiDB retries the update in the background. If the retry is delayed, TiDB might skip the first purge scheduled by `START WITH`.

## Examples

Change the purge schedule:

```sql
ALTER MATERIALIZED VIEW LOG ON t PURGE NEXT DATE_ADD(NOW(), INTERVAL 1 HOUR);
```

Add columns to a materialized view log:

```sql
ALTER MATERIALIZED VIEW LOG ON t ADD COLUMN (b, c);
```

Specify multiple actions in one statement:

```sql
ALTER MATERIALIZED VIEW LOG ON t
    PURGE,
    ADD COLUMN (b, c);
```

## See also

- [Materialized Views](/materialized-views.md)
- [`CREATE MATERIALIZED VIEW LOG`](/sql-statements/sql-statement-create-materialized-view-log.md)
- [`PURGE MATERIALIZED VIEW LOG`](/sql-statements/sql-statement-purge-materialized-view-log.md)
- [`DROP MATERIALIZED VIEW LOG`](/sql-statements/sql-statement-drop-materialized-view-log.md)
