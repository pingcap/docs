---
title: SET PASSWORD | TiDB SQL Statement Reference
summary: An overview of the usage of SET PASSWORD for the TiDB database.
aliases: ['/docs/dev/sql-statements/sql-statement-set-password/','/docs/dev/reference/sql/statements/set-password/']
---

# SET PASSWORD

This statement changes the user password for a user account in the TiDB system database.

## Synopsis

```ebnf+diagram
SetPasswordStmt ::=
    "SET" "PASSWORD" ( "FOR" Username )? "=" ( stringLit | "PASSWORD" "(" stringLit ")" ) ( "RETAIN" "CURRENT" "PASSWORD" )?
```

### Dual passwords

Dual passwords let applications switch to a new password while the old password remains valid. Append `RETAIN CURRENT PASSWORD` when setting a new password to keep the current password as a secondary password. After all applications have switched to the new password, use [`ALTER USER ... DISCARD OLD PASSWORD`](/sql-statements/sql-statement-alter-user.md#dual-passwords) to remove the secondary password. If a secondary password already exists, `RETAIN CURRENT PASSWORD` replaces it with the current primary password.

To use `RETAIN CURRENT PASSWORD`, both the current primary password and the new password must be non-empty. The account must use `mysql_native_password`, `caching_sha2_password`, or `tidb_sm3_password`.

The required privileges depend on whose account you modify:

- To retain a secondary password for your own account, you need at least one of these privileges: `APPLICATION_PASSWORD_ADMIN`, `CREATE USER`, or `UPDATE` on `mysql.user`.
- To change another account's password, you need `SUPER`, whether or not you use `RETAIN CURRENT PASSWORD`.

## Examples

```sql
mysql> SET PASSWORD='test'; -- change my password
Query OK, 0 rows affected (0.01 sec)

mysql> CREATE USER 'newuser' IDENTIFIED BY 'test';
Query OK, 1 row affected (0.00 sec)

mysql> SHOW CREATE USER 'newuser';
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER for newuser@%                                                                                                                                            |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER 'newuser'@'%' IDENTIFIED WITH 'mysql_native_password' AS '*94BDCEBE19083CE2A1F959FD02F964C7AF4CFC29' REQUIRE NONE PASSWORD EXPIRE DEFAULT ACCOUNT UNLOCK |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)

mysql> SET PASSWORD FOR newuser = 'test';
Query OK, 0 rows affected (0.01 sec)

mysql> SHOW CREATE USER 'newuser';
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER for newuser@%                                                                                                                                            |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER 'newuser'@'%' IDENTIFIED WITH 'mysql_native_password' AS '*94BDCEBE19083CE2A1F959FD02F964C7AF4CFC29' REQUIRE NONE PASSWORD EXPIRE DEFAULT ACCOUNT UNLOCK |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)

mysql> SET PASSWORD FOR newuser = PASSWORD('test'); -- deprecated syntax from earlier MySQL releases
Query OK, 0 rows affected (0.00 sec)

mysql> SHOW CREATE USER 'newuser';
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER for newuser@%                                                                                                                                            |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER 'newuser'@'%' IDENTIFIED WITH 'mysql_native_password' AS '*94BDCEBE19083CE2A1F959FD02F964C7AF4CFC29' REQUIRE NONE PASSWORD EXPIRE DEFAULT ACCOUNT UNLOCK |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)
```

Retain the current password for `newuser` as a secondary password while setting a new password:

```sql
SET PASSWORD FOR newuser = 'test-2' RETAIN CURRENT PASSWORD;
```

Both `test` and `test-2` can now be used to connect as `newuser`. [`SHOW CREATE USER`](/sql-statements/sql-statement-show-create-user.md) displays only the primary password hash; it does not show the retained secondary password.

## MySQL compatibility

Unlike MySQL, TiDB requires `SUPER` to change another account's password with `SET PASSWORD`. The `UPDATE` privilege on the `mysql` system schema alone is insufficient.

If you find other compatibility differences, [report a bug](https://docs.pingcap.com/tidb/stable/support).

## See also

* [CREATE USER](/sql-statements/sql-statement-create-user.md)
* [ALTER USER](/sql-statements/sql-statement-alter-user.md)
* [SHOW CREATE USER](/sql-statements/sql-statement-show-create-user.md)

<CustomContent platform="tidb">

* [Privilege Management](/privilege-management.md)

</CustomContent>
