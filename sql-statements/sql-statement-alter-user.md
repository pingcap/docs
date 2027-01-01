---
title: ALTER USER | TiDB SQL Statement Reference
summary: An overview of the usage of ALTER USER for the TiDB database.
aliases: ['/docs/dev/sql-statements/sql-statement-alter-user/','/docs/dev/reference/sql/statements/alter-user/']
---

# ALTER USER

This statement changes an existing user inside the TiDB privilege system. In the MySQL privilege system, a user is the combination of a username and the host from which they are connecting from. Thus, it is possible to create a user `'newuser2'@'192.168.1.1'` who is only able to connect from the IP address `192.168.1.1`. It is also possible to have two users have the same user-portion, and different permissions as they login from different hosts.

## Synopsis

```ebnf+diagram
AlterUserStmt ::=
    'ALTER' 'USER' IfExists (UserSpecList RequireClauseOpt ConnectionOptions PasswordOption LockOption AttributeOption ResourceGroupNameOption | 'USER' '(' ')' ( 'IDENTIFIED' 'BY' AuthString RetainCurrentPassword? | 'DISCARD' 'OLD' 'PASSWORD' ))

UserSpecList ::=
    UserSpec ( ',' UserSpec )*

UserSpec ::=
    Username ( AuthOption | AuthOptionWithPassword RetainCurrentPassword | 'DISCARD' 'OLD' 'PASSWORD' )

Username ::=
    StringName ('@' StringName | singleAtIdentifier)? | 'CURRENT_USER' OptionalBraces

AuthOption ::=
    ( 'IDENTIFIED' ( 'BY' ( AuthString | 'PASSWORD' HashString ) | 'WITH' StringName ( 'BY' AuthString | 'AS' HashString )? ) )?

AuthOptionWithPassword ::=
    'IDENTIFIED' ( 'BY' AuthString | 'WITH' StringName 'BY' AuthString )

RetainCurrentPassword ::=
    'RETAIN' 'CURRENT' 'PASSWORD'

ConnectionOptions ::=
    ( 'WITH' 'MAX_USER_CONNECTIONS' N )?

PasswordOption ::= ( 'PASSWORD' 'EXPIRE' ( 'DEFAULT' | 'NEVER' | 'INTERVAL' N 'DAY' )? | 'PASSWORD' 'HISTORY' ( 'DEFAULT' | N ) | 'PASSWORD' 'REUSE' 'INTERVAL' ( 'DEFAULT' | N 'DAY' ) | 'FAILED_LOGIN_ATTEMPTS' N | 'PASSWORD_LOCK_TIME' ( N | 'UNBOUNDED' ) )*

LockOption ::= ( 'ACCOUNT' 'LOCK' | 'ACCOUNT' 'UNLOCK' )?

AttributeOption ::= ( 'COMMENT' CommentString | 'ATTRIBUTE' AttributeString )?

ResourceGroupNameOption::= ( 'RESOURCE' 'GROUP' Identifier)?

RequireClauseOpt ::= ('REQUIRE' ('NONE' | 'SSL' | 'X509' | RequireListElement ('AND'? RequireListElement)*))?

RequireListElement ::= 'ISSUER' Issuer | 'SUBJECT' Subject | 'CIPHER' Cipher | 'SAN' SAN | 'TOKEN_ISSUER' TokenIssuer
```

### Dual passwords

Dual passwords let applications switch to a new password while the old password remains valid. Use `RETAIN CURRENT PASSWORD` when setting a new password to keep the current password as a secondary password. After all applications have switched to the new password, use `DISCARD OLD PASSWORD` to remove the secondary password. If a secondary password already exists, `RETAIN CURRENT PASSWORD` replaces it with the current primary password.

To use `RETAIN CURRENT PASSWORD`:

- Specify the new password in cleartext using `IDENTIFIED BY` or `IDENTIFIED WITH ... BY`. Both the current primary password and the new password must be non-empty.
- The account must use `mysql_native_password`, `caching_sha2_password`, or `tidb_sm3_password`. You cannot change the authentication plugin in the same statement.

Changing an account's authentication plugin removes its secondary password. Before changing the plugin, make sure applications no longer rely on the secondary password for new connections.

The privileges required to retain or discard a secondary password depend on whose account you modify:

- For your own account, you need at least one of these privileges: `APPLICATION_PASSWORD_ADMIN`, `CREATE USER`, or `UPDATE` on `mysql.user`.
- For another account, you need `CREATE USER` or `UPDATE` on `mysql.user`. `APPLICATION_PASSWORD_ADMIN` alone is insufficient.

## Examples

```sql
mysql> CREATE USER 'newuser' IDENTIFIED BY 'newuserpassword';
Query OK, 1 row affected (0.01 sec)

mysql> SHOW CREATE USER 'newuser';
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER for newuser@%                                                                                                                                            |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER 'newuser'@'%' IDENTIFIED WITH 'mysql_native_password' AS '*5806E04BBEE79E1899964C6A04D68BCA69B1A879' REQUIRE NONE PASSWORD EXPIRE DEFAULT ACCOUNT UNLOCK |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)
```

### Modify basic user information

Change the password for user `newuser`:

```
mysql> ALTER USER 'newuser' IDENTIFIED BY 'newnewpassword';
Query OK, 0 rows affected (0.02 sec)

mysql> SHOW CREATE USER 'newuser';
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER for newuser@%                                                                                                                                            |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| CREATE USER 'newuser'@'%' IDENTIFIED WITH 'mysql_native_password' AS '*FB8A1EA1353E8775CA836233E367FBDFCB37BE73' REQUIRE NONE PASSWORD EXPIRE DEFAULT ACCOUNT UNLOCK |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)
```

Retain the current password for `newuser` as a secondary password while setting a new password:

```sql
ALTER USER 'newuser' IDENTIFIED BY 'newnewpassword-2' RETAIN CURRENT PASSWORD;
```

Both `newnewpassword` and `newnewpassword-2` can now be used to connect as `newuser`. [`SHOW CREATE USER`](/sql-statements/sql-statement-show-create-user.md) displays only the primary password hash; it does not show the secondary password.

After all applications have switched to `newnewpassword-2`, remove the secondary password:

```sql
ALTER USER 'newuser' DISCARD OLD PASSWORD;
```

```
Query OK, 0 rows affected (0.02 sec)
```

The old password, `newnewpassword`, can no longer be used for new connections.

Lock the user `newuser`:

```sql
ALTER USER 'newuser' ACCOUNT LOCK;
```

```
Query OK, 0 rows affected (0.02 sec)
```

Modify the attributes of `newuser`:

```sql
ALTER USER 'newuser' ATTRIBUTE '{"newAttr": "value", "deprecatedAttr": null}';
SELECT * FROM information_schema.user_attributes;
```

```sql
+-----------+------+--------------------------+
| USER      | HOST | ATTRIBUTE                |
+-----------+------+--------------------------+
| newuser   | %    | {"newAttr": "value"}     |
+-----------+------+--------------------------+
1 rows in set (0.00 sec)
```

Modify the comment of `newuser` using `ALTER USER ... COMMENT`:

```sql
ALTER USER 'newuser' COMMENT 'Here is the comment';
SELECT * FROM information_schema.user_attributes;
```

```sql
+-----------+------+--------------------------------------------------------+
| USER      | HOST | ATTRIBUTE                                              |
+-----------+------+--------------------------------------------------------+
| newuser   | %    | {"comment": "Here is the comment", "newAttr": "value"} |
+-----------+------+--------------------------------------------------------+
1 rows in set (0.00 sec)
```

Remove the comment of `newuser` using `ALTER USER ... ATTRIBUTE`:

```sql
ALTER USER 'newuser' ATTRIBUTE '{"comment": null}';
SELECT * FROM information_schema.user_attributes;
```

```sql
+-----------+------+---------------------------+
| USER      | HOST | ATTRIBUTE                 |
+-----------+------+---------------------------+
| newuser   | %    | {"newAttr": "value"}      |
+-----------+------+---------------------------+
1 rows in set (0.00 sec)
```

Change the automatic password expiration policy for `newuser` to never expire via `ALTER USER ... PASSWORD EXPIRE NEVER`:

```sql
ALTER USER 'newuser' PASSWORD EXPIRE NEVER;
```

```
Query OK, 0 rows affected (0.02 sec)
```

Modify the password reuse policy for `newuser` to disallow the reuse of any password used within the last 90 days using `ALTER USER ... PASSWORD REUSE INTERVAL ... DAY`:

```sql
ALTER USER 'newuser' PASSWORD REUSE INTERVAL 90 DAY;
```

```
Query OK, 0 rows affected (0.02 sec)
```

Use `ALTER USER ... WITH MAX_USER_CONNECTIONS N` to modify the maximum connection limit for `newuser`:

```sql
ALTER USER 'newuser' WITH MAX_USER_CONNECTIONS 3;
SELECT User, Host, max_user_connections FROM mysql.user WHERE User='newuser';
```

```
+---------+------+----------------------+
| User    | Host | max_user_connections |
+---------+------+----------------------+
| newuser | %    |                    3 |
+---------+------+----------------------+
1 row in set (0.01 sec)
```

### Modify the resource group bound to the user

Use `ALTER USER ... RESOURCE GROUP` to modify the resource group of the user `newuser` to `rg1`.

```sql
ALTER USER 'newuser' RESOURCE GROUP rg1;
```

```
Query OK, 0 rows affected (0.02 sec)
```

View the resource group bound to the current user:

```sql
SELECT USER, JSON_EXTRACT(User_attributes, "$.resource_group") FROM mysql.user WHERE user = "newuser";
```

```
+---------+---------------------------------------------------+
| USER    | JSON_EXTRACT(User_attributes, "$.resource_group") |
+---------+---------------------------------------------------+
| newuser | "rg1"                                             |
+---------+---------------------------------------------------+
1 row in set (0.02 sec)
```

Unbind the user to a resource group, that is, bind the user to the `default` resource group.

```sql
ALTER USER 'newuser' RESOURCE GROUP `default`;
SELECT USER, JSON_EXTRACT(User_attributes, "$.resource_group") FROM mysql.user WHERE user = "newuser";
```

```
+---------+---------------------------------------------------+
| USER    | JSON_EXTRACT(User_attributes, "$.resource_group") |
+---------+---------------------------------------------------+
| newuser | "default"                                         |
+---------+---------------------------------------------------+
1 row in set (0.02 sec)
```

## See also

<CustomContent platform="tidb">

* [TiDB User Account Management](/user-account-management.md)
* [Security Compatibility with MySQL](/security-compatibility-with-mysql.md)

</CustomContent>

* [CREATE USER](/sql-statements/sql-statement-create-user.md)
* [DROP USER](/sql-statements/sql-statement-drop-user.md)
* [SET PASSWORD](/sql-statements/sql-statement-set-password.md)
* [SHOW CREATE USER](/sql-statements/sql-statement-show-create-user.md)
