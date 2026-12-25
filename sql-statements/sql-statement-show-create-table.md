---
title: SHOW CREATE TABLE | TiDB SQL Statement Reference
summary: An overview of the usage of SHOW CREATE TABLE for the TiDB database.
aliases: ['/docs/dev/sql-statements/sql-statement-show-create-table/','/docs/dev/reference/sql/statements/show-create-table/']
---

# SHOW CREATE TABLE

This statement shows the `CREATE TABLE` statement for an existing table.

## Synopsis

```ebnf+diagram
ShowCreateTableStmt ::=
    "SHOW" "CREATE" "TABLE" (SchemaName ".")? TableName
```

## Examples

```sql
mysql> CREATE TABLE t1 (a INT);
Query OK, 0 rows affected (0.12 sec)

mysql> SHOW CREATE TABLE t1\G
*************************** 1. row ***************************
       Table: t1
Create Table: CREATE TABLE `t1` (
  `a` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin
1 row in set (0.00 sec)
```

## Masking policy annotations

Starting from TiDB v8.5.9 and v9.0.0, `SHOW CREATE TABLE` includes a SQL comment on each column with a [masking policy](/column-masking-policy.md). The comment shows the policy name and status, such as ``/* MASKING POLICY `mask_phone` ENABLED */``. Replaying the returned `CREATE TABLE` statement recreates the table without its masking policies.

Use [`SHOW MASKING POLICIES`](/sql-statements/sql-statement-show-masking-policies.md) to inspect the full policy definitions and [`CREATE MASKING POLICY`](/sql-statements/sql-statement-create-masking-policy.md) to recreate them.

## MySQL compatibility

`SHOW CREATE TABLE` uses MySQL-compatible syntax. TiDB adds masking policy annotations to the output for columns that have policies.

## See also

* [CREATE TABLE](/sql-statements/sql-statement-create-table.md)
* [DROP TABLE](/sql-statements/sql-statement-drop-table.md)
* [SHOW TABLES](/sql-statements/sql-statement-show-tables.md)
* [SHOW COLUMNS FROM](/sql-statements/sql-statement-show-columns-from.md)
