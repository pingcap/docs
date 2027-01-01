---
title: ALTER MATERIALIZED VIEW | TiDB SQL Statement Reference
summary: Learn how to use ALTER MATERIALIZED VIEW to modify a materialized view in TiDB.
---

# ALTER MATERIALIZED VIEW

The `ALTER MATERIALIZED VIEW` statement modifies the comment, refresh schedule, or attributes of a materialized view. You can specify multiple actions in one statement by separating them with commas.

## Synopsis

```ebnf+diagram
AlterMaterializedViewStmt ::=
    'ALTER' 'MATERIALIZED' 'VIEW' MViewName AlterMaterializedViewActionList

MViewName ::= TableName

AlterMaterializedViewActionList ::=
    AlterMaterializedViewAction ( ',' AlterMaterializedViewAction )*

AlterMaterializedViewAction ::=
    'COMMENT' EqOpt stringLit
|   'REFRESH' MViewStartWithOrNextOpt
|   'ATTRIBUTES' EqOpt stringLit

MViewStartWithOrNextOpt ::=
    MViewStartWithOrNext?

MViewStartWithOrNext ::=
    'START' 'WITH' Expression 'NEXT' Expression
|   'NEXT' Expression
```

The maximum length of `COMMENT` is 2048 bytes. If a comment exceeds this limit, TiDB returns error `1628` in strict SQL mode. In non-strict SQL mode, TiDB truncates the comment to 2048 bytes and issues warning `1628`.

The `REFRESH` clause replaces the entire refresh schedule. To change only the start time, repeat the existing `NEXT` expression after `START WITH`. Specifying `START WITH` alone returns syntax error `1064` and leaves the schedule unchanged. To disable automatic refresh, specify `REFRESH` alone.

`START WITH` and `NEXT` expressions must have a result type of `DATE`, `DATETIME`, or `TIMESTAMP`. They cannot reference user-defined variables, system variables, or session-dependent functions such as `DATABASE()` and `SCHEMA()`. TiDB also rejects `SLEEP()` and `BENCHMARK()`.

TiDB evaluates each specified expression before submitting the DDL job. It evaluates `NEXT` even if `START WITH` specifies a future time or evaluates to `NULL`. If either expression raises an error, TiDB rejects the statement.

TiDB accepts a `NULL` result. If `NEXT` returns `NULL` when TiDB calculates the next refresh time, TiDB stops scheduling automatic refreshes and writes an `ERROR` entry to the server log. For more information, see [Troubleshooting](/materialized-views.md#automatic-refresh-or-log-purge-stops).

> **Important:**
>
> TiDB evaluates `START WITH` and `NEXT` expressions in UTC. TiDB also interprets their resulting values in UTC when calculating the schedule time, regardless of the current session `time_zone` setting.

If TiDB saves the new refresh schedule but cannot update the next refresh time due to a lock conflict or another error, `ALTER MATERIALIZED VIEW` succeeds with a warning. Run `SHOW WARNINGS` immediately after the statement to view the warning. TiDB retries the update in the background. If the retry is delayed, TiDB might skip the first refresh scheduled by `START WITH`.

## Examples

Change the comment of a materialized view:

```sql
ALTER MATERIALIZED VIEW mv COMMENT = 'updated comment';
```

Change the refresh schedule:

```sql
ALTER MATERIALIZED VIEW mv
    REFRESH START WITH NOW() NEXT DATE_ADD(NOW(), INTERVAL 1 HOUR);
```

Change multiple properties in one statement:

```sql
ALTER MATERIALIZED VIEW mv
    COMMENT = 'updated comment',
    REFRESH NEXT DATE_ADD(NOW(), INTERVAL 1 HOUR),
    ATTRIBUTES = 'mview_alert_refresh_failed=yes';
```

## See also

- [Materialized Views](/materialized-views.md)
- [`CREATE MATERIALIZED VIEW`](/sql-statements/sql-statement-create-materialized-view.md)
- [`DROP MATERIALIZED VIEW`](/sql-statements/sql-statement-drop-materialized-view.md)
