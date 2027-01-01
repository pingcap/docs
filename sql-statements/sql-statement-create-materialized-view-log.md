---
title: CREATE MATERIALIZED VIEW LOG | TiDB SQL Statement Reference
summary: Learn how to use CREATE MATERIALIZED VIEW LOG to define a materialized view log in TiDB.
---

# CREATE MATERIALIZED VIEW LOG

The `CREATE MATERIALIZED VIEW LOG` statement creates a log on a base table or a parent materialized view. You can specify table options, purge scheduling, and an accumulation alert threshold.

## Synopsis

```ebnf+diagram
CreateMaterializedViewLogStmt ::=
    'CREATE' 'MATERIALIZED' 'VIEW' 'LOG' IfNotExists 'ON' TableName '(' ColumnList ')' MLogCreateOptionListOpt MLogPurgeClauseOpt MLogAccumulationAlertClauseOpt

IfNotExists ::=
    ( 'IF' 'NOT' 'EXISTS' )?

MLogCreateOptionListOpt ::=
    MLogCreateOptionList?

MLogCreateOptionList ::=
    MLogCreateOption+

MLogCreateOption ::=
    'SHARD_ROW_ID_BITS' EqOpt LengthNum
|   'PRE_SPLIT_REGIONS' EqOpt LengthNum

MLogPurgeClauseOpt ::=
    MLogPurgeClause?

MLogPurgeClause ::=
    'PURGE' 'IMMEDIATE'
|   'PURGE' MLogStartWithOpt 'NEXT' Expression

MLogStartWithOpt ::=
    ( 'START' 'WITH' Expression )?

MLogAccumulationAlertClauseOpt ::=
    ( 'ALERT' 'ROWS' SignedNum )?
```

To set a recurring schedule, specify `NEXT` with or without `START WITH`. Specifying `START WITH` alone returns syntax error `1064`. TiDB recognizes the `PURGE IMMEDIATE` syntax but rejects it with error `8200`.

`START WITH` and `NEXT` expressions must have a result type of `DATE`, `DATETIME`, or `TIMESTAMP`. They cannot reference user-defined variables, system variables, or session-dependent functions such as `DATABASE()` and `SCHEMA()`. TiDB also rejects `SLEEP()` and `BENCHMARK()`.

TiDB evaluates each specified expression before submitting the DDL job. It evaluates `NEXT` even if `START WITH` specifies a future time or evaluates to `NULL`. If either expression raises an error, TiDB rejects the statement.

TiDB accepts a `NULL` result. If `NEXT` returns `NULL` when TiDB calculates the next purge time, TiDB stops scheduling automatic purges and writes an `ERROR` entry to the server log. For more information, see [Troubleshooting](/materialized-views.md#automatic-refresh-or-log-purge-stops).

The clauses in `CREATE MATERIALIZED VIEW LOG` must appear in the following order:

1. The base table name and column list.
2. Table options, if any.
3. The `PURGE` clause, if any.
4. The `ALERT ROWS` clause, if any.

### IF NOT EXISTS

Place `IF NOT EXISTS` after `LOG` and before `ON`. If a materialized view log already exists on the base table, TiDB skips creation and returns `Note 1050`, which you can view with `SHOW WARNINGS`. The existing log's column list, data, purge schedule, and alert settings remain unchanged. Without `IF NOT EXISTS`, duplicate creation returns error 1050.

## Examples

Create a materialized view log with an accumulation alert.

```sql
CREATE MATERIALIZED VIEW LOG ON t (a, b)
    ALERT ROWS 10;
```

Create a materialized view log with scheduled purging:

```sql
CREATE MATERIALIZED VIEW LOG ON t (a)
    PURGE NEXT DATE_ADD(NOW(), INTERVAL 1 HOUR);
```

Create a materialized view log only if one does not already exist on the base table:

```sql
CREATE MATERIALIZED VIEW LOG IF NOT EXISTS ON t (a);
SHOW WARNINGS;
```

If the log already exists, `SHOW WARNINGS` reports a note with code `1050`.

## See also

- [Materialized Views](/materialized-views.md)
- [`ALTER MATERIALIZED VIEW LOG`](/sql-statements/sql-statement-alter-materialized-view-log.md)
- [`PURGE MATERIALIZED VIEW LOG`](/sql-statements/sql-statement-purge-materialized-view-log.md)
- [`DROP MATERIALIZED VIEW LOG`](/sql-statements/sql-statement-drop-materialized-view-log.md)
