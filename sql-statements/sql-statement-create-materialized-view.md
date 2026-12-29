---
title: CREATE MATERIALIZED VIEW | TiDB SQL Statement Reference
summary: Learn how to use CREATE MATERIALIZED VIEW to define a materialized view in TiDB.
---

# CREATE MATERIALIZED VIEW

The `CREATE MATERIALIZED VIEW` statement defines a materialized view from a `SELECT` statement. You can specify table options, refresh scheduling, and attributes for the materialized view.

## Synopsis

```ebnf+diagram
CreateMaterializedViewStmt ::=
    'CREATE' 'MATERIALIZED' 'VIEW' IfNotExists MViewName '(' ColumnList ')' MViewTableOptionListOpt MViewRefreshClauseOpt MViewAttributesOpt 'AS' CreateViewSelectOpt

IfNotExists ::=
    ( 'IF' 'NOT' 'EXISTS' )?

MViewName ::= TableName

MViewTableOptionListOpt ::=
    MViewTableOptionList?

MViewTableOptionList ::=
    MViewTableOption+

MViewTableOption ::=
    'COMMENT' EqOpt stringLit
|   'SHARD_ROW_ID_BITS' EqOpt LengthNum
|   'PRE_SPLIT_REGIONS' EqOpt LengthNum

MViewRefreshClauseOpt ::=
    MViewRefreshClause?

MViewRefreshClause ::=
    'REFRESH' 'FAST' MViewStartWithOrNextOpt

MViewStartWithOrNextOpt ::=
    MViewStartWithOrNext?

MViewStartWithOrNext ::=
    'START' 'WITH' Expression 'NEXT' Expression
|   'NEXT' Expression

MViewAttributesOpt ::=
    ( 'ATTRIBUTES' EqOpt stringLit )?
```

The maximum length of `COMMENT` is 2048 bytes. If a comment exceeds this limit, TiDB returns error `1628` in strict SQL mode. In non-strict SQL mode, TiDB truncates the comment to 2048 bytes and issues warning `1628`.

To set a recurring schedule, specify `NEXT` with or without `START WITH`. Specifying `START WITH` alone returns syntax error `1064`.

`START WITH` and `NEXT` expressions must have a result type of `DATE`, `DATETIME`, or `TIMESTAMP`. They cannot reference user-defined variables, system variables, or session-dependent functions such as `DATABASE()` and `SCHEMA()`. TiDB also rejects `SLEEP()` and `BENCHMARK()`.

TiDB evaluates each specified expression before submitting the DDL job. It evaluates `NEXT` even if `START WITH` specifies a future time or evaluates to `NULL`. If either expression raises an error, TiDB rejects the statement.

TiDB accepts a `NULL` result. If `NEXT` returns `NULL` when TiDB calculates the next refresh time, TiDB stops scheduling automatic refreshes and writes an `ERROR` entry to the server log. For more information, see [Troubleshooting](/materialized-views.md#automatic-refresh-or-log-purge-stops).

> **Important:**
>
> TiDB evaluates `START WITH` and `NEXT` expressions in UTC. TiDB also interprets their resulting values in UTC when calculating the schedule time, regardless of the current session `time_zone` setting.

The clauses in `CREATE MATERIALIZED VIEW` must appear in the following order:

1. The materialized view name and column list.
2. Table options, if any.
3. The `REFRESH` clause, if any.
4. The `ATTRIBUTES` clause, if any.
5. The `AS` clause and the `SELECT` statement.

### IF NOT EXISTS

Place `IF NOT EXISTS` before the materialized view name. If an object with that name already exists, TiDB skips creation and returns `Note 1050`, which you can view with `SHOW WARNINGS`. The existing object's definition, data, and maintenance settings remain unchanged, and TiDB does not rebuild or refresh it. Without `IF NOT EXISTS`, duplicate creation returns error 1050.

## Index restrictions

TiDB automatically creates an index on the materialized view's grouping columns for refresh operations. You cannot drop or rename this index or make it invisible. This restriction also applies when the index is a primary key.

You can add non-unique indexes to the materialized view and rename, drop, or change the visibility of these user-created indexes.

## Examples

Create a table and its log, then create a materialized view that counts rows in each group.

```sql
CREATE TABLE t (a INT, b INT);
CREATE MATERIALIZED VIEW LOG ON t (a, b);
CREATE MATERIALIZED VIEW mv (a, cnt)
    AS SELECT a, COUNT(*) FROM t GROUP BY a;
```

Create a materialized view only if the name is not already in use. In this example, `t` has a materialized view log that includes column `a`:

```sql
CREATE MATERIALIZED VIEW IF NOT EXISTS mv (a, cnt)
    AS SELECT a, COUNT(*) FROM t GROUP BY a;
SHOW WARNINGS;
```

If `mv` already exists, `SHOW WARNINGS` reports a note with code `1050`.

Create a materialized view with table options, refresh scheduling, and attributes:

```sql
CREATE MATERIALIZED VIEW mv_hourly (a, cnt)
    COMMENT = 'example'
    SHARD_ROW_ID_BITS = 2
    PRE_SPLIT_REGIONS = 3
    REFRESH FAST NEXT DATE_ADD(NOW(), INTERVAL 1 HOUR)
    ATTRIBUTES = 'mview_alert_refresh_failed=yes'
    AS SELECT a, COUNT(*) FROM t GROUP BY a;
```

## See also

- [Materialized Views](/materialized-views.md)
- [`ALTER MATERIALIZED VIEW`](/sql-statements/sql-statement-alter-materialized-view.md)
- [`DROP MATERIALIZED VIEW`](/sql-statements/sql-statement-drop-materialized-view.md)
