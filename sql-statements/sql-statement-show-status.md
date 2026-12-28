---
title: SHOW [GLOBAL|SESSION] STATUS | TiDB SQL Statement Reference
summary: An overview of the usage of SHOW [GLOBAL|SESSION] STATUS for the TiDB database.
aliases: ['/docs/dev/sql-statements/sql-statement-show-status/','/docs/dev/reference/sql/statements/show-status/']
---

# SHOW [GLOBAL|SESSION] STATUS

This statement is included for compatibility with MySQL. TiDB uses Prometheus and Grafana for centralized metrics collection instead of `SHOW STATUS` for most metrics.

A full description of the variables can be found here: [status variables](/status-variables.md)

## Synopsis

```ebnf+diagram
ShowStatusStmt ::=
    'SHOW' Scope? 'STATUS' ShowLikeOrWhere?

Scope ::=
    ( 'GLOBAL' | 'SESSION' )

ShowLikeOrWhere ::=
    "LIKE" SimpleExpr
|   "WHERE" Expression
```

## Examples

The following example shows the status variables for the current session. To view only [`tidb_keys_examined`](/status-variables.md#tidb_keys_examined-new-in-v859-and-v900), run `SHOW SESSION STATUS LIKE 'tidb_keys_examined';`. `SHOW GLOBAL STATUS` omits this session status variable.

```sql
mysql> SHOW SESSION STATUS;
+-------------------------------------------------------+--------------------------------------+
| Variable_name                                         | Value                                |
+-------------------------------------------------------+--------------------------------------+
| Compression                                           | OFF                                  |
| Compression_algorithm                                 |                                      |
| Compression_level                                     | 0                                    |
| Performance_schema_session_connect_attrs_longest_seen | 103                                  |
| Performance_schema_session_connect_attrs_lost         | 0                                    |
| Ssl_cipher                                            |                                      |
| Ssl_cipher_list                                       |                                      |
| Ssl_server_not_after                                  |                                      |
| Ssl_server_not_before                                 |                                      |
| Ssl_verify_mode                                       | 0                                    |
| Ssl_version                                           |                                      |
| Uptime                                                | 1                                    |
| ddl_schema_version                                    | 64                                   |
| last_plan_binding_update_time                         | 0000-00-00 00:00:00                  |
| server_id                                             | a3c9b7a3-6a62-4a2c-9b86-07843cd1752f |
| tidb_keys_examined                                    | 3                                    |
+-------------------------------------------------------+--------------------------------------+
16 rows in set (0.00 sec)

mysql> SHOW GLOBAL STATUS;
+-------------------------------------------------------+--------------------------------------+
| Variable_name                                         | Value                                |
+-------------------------------------------------------+--------------------------------------+
| Performance_schema_session_connect_attrs_longest_seen | 103                                  |
| Performance_schema_session_connect_attrs_lost         | 0                                    |
| Ssl_cipher                                            |                                      |
| Ssl_cipher_list                                       |                                      |
| Ssl_server_not_after                                  |                                      |
| Ssl_server_not_before                                 |                                      |
| Ssl_verify_mode                                       | 0                                    |
| Ssl_version                                           |                                      |
| Uptime                                                | 1                                    |
| ddl_schema_version                                    | 64                                   |
| server_id                                             | a3c9b7a3-6a62-4a2c-9b86-07843cd1752f |
+-------------------------------------------------------+--------------------------------------+
11 rows in set (0.00 sec)
```

## MySQL compatibility

* This statement is compatible with MySQL.

## See also

* [FLUSH STATUS](/sql-statements/sql-statement-flush-status.md)
* [Server Status Variables](/status-variables.md)
