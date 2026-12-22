---
title: Masking Policies
summary: Learn how to use column masking policies in TiDB to control sensitive query results, manage masking rules, and restrict data copying.
---

# Masking Policies <span class="version-mark">New in v8.5.9 and v9.0.0</span>

Masking policies control how sensitive column values appear in query results. You can replace a value with a fully masked value, preserve selected characters, return `NULL`, or mask date components. A policy can use the current user or active roles to decide whether to return the original value.

Masking does not change stored data. TiDB applies policies when producing query results, while ordinary filtering, joins, grouping, and sorting use original values. Use masking policies to limit exposure of phone numbers, identifiers, and other sensitive fields in applications that share a database.

> **Warning**
>
> Masking policies do not replace access privileges or encrypt data. Users can still filter and sort by original values, and some write statements can copy original values. To restrict reads of protected columns in `INSERT ... SELECT`, `UPDATE`, and `DELETE` statements, configure [`RESTRICT ON`](#restrict-operations-that-read-protected-columns). Grant only the privileges each user needs.

## Prerequisites and privileges

Policies apply to columns in persistent base tables. Temporary tables, system tables, views, sequences, and generated columns cannot be policy targets. You can query a view over a table with masking policies; the policies on the underlying columns still apply.

To manage a policy, you need `ALTER` on the target table and the corresponding global [dynamic privilege](/privilege-management.md#dynamic-privileges):

| Operation | Dynamic privilege |
| --- | --- |
| Create a policy with `CREATE MASKING POLICY` or `ALTER TABLE ... ADD MASKING POLICY` | `CREATE MASKING POLICY` |
| Replace a policy with `CREATE OR REPLACE MASKING POLICY` | Both `CREATE MASKING POLICY` and `ALTER MASKING POLICY` |
| Change an expression or restrictions, or enable or disable a policy | `ALTER MASKING POLICY` |
| Drop a policy | `DROP MASKING POLICY` |

For example, grant policy management privileges to an existing administrator account:

```sql
GRANT CREATE MASKING POLICY ON *.* TO 'security_admin'@'%';
GRANT ALTER MASKING POLICY ON *.* TO 'security_admin'@'%';
GRANT DROP MASKING POLICY ON *.* TO 'security_admin'@'%';
GRANT ALTER ON app.contacts TO 'security_admin'@'%';
```

The `SUPER` privilege also satisfies these dynamic privilege checks. Policy management privileges do not exempt a user from masking when querying data. The policy expression determines which values the user sees. Ordinary query privileges, such as `SELECT`, are still required.

## Create and use a masking policy

The following example lets an auditor read full phone numbers and masks the middle digits for other users.

1. As an administrator, create a table and two accounts. Replace the password placeholders before running the statements.

    ```sql
    CREATE DATABASE masking_demo;
    CREATE TABLE masking_demo.contacts (
        id INT PRIMARY KEY,
        name VARCHAR(50),
        phone VARCHAR(20)
    );
    INSERT INTO masking_demo.contacts VALUES
        (1, 'Alice', '13812345678'),
        (2, 'Bob', '13987654321');

    CREATE USER 'masking_reader'@'%' IDENTIFIED BY '<reader-password>';
    CREATE USER 'masking_auditor'@'%' IDENTIFIED BY '<auditor-password>';
    GRANT SELECT ON masking_demo.contacts TO 'masking_reader'@'%';
    GRANT SELECT ON masking_demo.contacts TO 'masking_auditor'@'%';
    ```

2. Use [`CREATE MASKING POLICY`](/sql-statements/sql-statement-create-masking-policy.md) to create a policy on the `phone` column.

    ```sql
    CREATE MASKING POLICY mask_phone
      ON masking_demo.contacts (phone)
      AS CASE
           WHEN CURRENT_USER() = 'masking_auditor@%' THEN phone
           ELSE MASK_PARTIAL(phone, 3, 4, '*')
         END
      RESTRICT ON (INSERT_INTO_SELECT, UPDATE_SELECT, DELETE_SELECT)
      ENABLE;
    ```

    `CURRENT_USER()` identifies the authenticated account, including its host component. To let an account read original values, first connect as that account and run `SELECT CURRENT_USER()`. In the policy expression, replace `'...'` in `WHEN CURRENT_USER() = '...'` with the returned value. This policy also masks results for administrators unless the expression explicitly exempts them.

3. Connect as `masking_reader` and query the protected column:

    ```sql
    SELECT id, phone
    FROM masking_demo.contacts
    ORDER BY id;
    ```

    ```text
    +----+-------------+
    | id | phone       |
    +----+-------------+
    |  1 | 138****5678 |
    |  2 | 139****4321 |
    +----+-------------+
    ```

    A predicate still matches the original phone number, while a result expression uses its masked value:

    ```sql
    SELECT phone, CONCAT(phone, '!') AS phone_with_suffix
    FROM masking_demo.contacts
    WHERE phone = '13812345678';
    ```

    ```text
    +-------------+-------------------+
    | phone       | phone_with_suffix |
    +-------------+-------------------+
    | 138****5678 | 138****5678!      |
    +-------------+-------------------+
    ```

4. Connect as `masking_auditor` and run the same queries. The `phone` column returns its original values, such as `13812345678`.

For role-based conditions, use [`CURRENT_ROLE()`](/functions-and-operators/information-functions.md#current_role) in the expression and activate the intended roles with [`SET ROLE`](/sql-statements/sql-statement-set-role.md). The function reports active roles, rather than all granted roles. Successful role changes take effect for subsequent queries, including prepared statements.

## Manage masking policies

### Create or replace a masking policy

Use [`CREATE MASKING POLICY`](/sql-statements/sql-statement-create-masking-policy.md) or [`ALTER TABLE ... ADD MASKING POLICY`](/sql-statements/sql-statement-alter-table-masking-policy.md) to create a policy. To replace the full definition of an existing policy, use `CREATE OR REPLACE MASKING POLICY` for the same policy name and column.

### Modify a masking policy

Use [`ALTER TABLE ... MASKING POLICY`](/sql-statements/sql-statement-alter-table-masking-policy.md) to change the expression, change the restrictions, or enable or disable a policy. For example, to fully mask the phone number for users other than `masking_auditor`, change the expression as follows.

```sql
ALTER TABLE masking_demo.contacts
  MODIFY MASKING POLICY mask_phone
  SET EXPRESSION = CASE
    WHEN CURRENT_USER() = 'masking_auditor@%' THEN phone
    ELSE MASK_FULL(phone)
  END;
```

To remove the operation restrictions while keeping result masking enabled, use `SET RESTRICT ON NONE`.

```sql
ALTER TABLE masking_demo.contacts
  MODIFY MASKING POLICY mask_phone SET RESTRICT ON NONE;
```

### Inspect or drop a masking policy

Use [`SHOW MASKING POLICIES`](/sql-statements/sql-statement-show-masking-policies.md) to inspect the definition. [`SHOW CREATE TABLE`](/sql-statements/sql-statement-show-create-table.md#masking-policy-annotations) also displays the policy name and state as a comment on the column.

```sql
SHOW MASKING POLICIES FOR masking_demo.contacts;
SHOW MASKING POLICIES FOR masking_demo.contacts WHERE column_name = 'phone';
SHOW CREATE TABLE masking_demo.contacts;
```

To remove the policy and stop masking the column, use `ALTER TABLE ... DROP MASKING POLICY`.

```sql
ALTER TABLE masking_demo.contacts DROP MASKING POLICY mask_phone;
```

Dropping a protected column, table, or database removes the associated policies. Renaming a table or column preserves its policy binding and updates the stored names and column references. `TRUNCATE TABLE` preserves the policy for the truncated table.

## Masking functions

Use `MASK_FULL()` to replace an entire value, `MASK_PARTIAL()` to keep part of a string, `MASK_NULL()` to return `NULL`, or `MASK_DATE()` to replace date components. For syntax and supported input types, see [Masking Functions](/functions-and-operators/masking-functions.md).

## Restrict operations that read protected columns

`RESTRICT ON` prevents selected operations from using protected source values when the current session is not exempt from masking. Without `UPDATE_SELECT`, direct assignments such as `UPDATE t SET other_column = protected_column` can copy original values. For a non-exempt session with an enabled policy, an ordinary `INSERT INTO dst SELECT protected_column FROM src` writes masked values; `INSERT_INTO_SELECT` rejects the protected source read instead.

| Operation | Scope |
| --- | --- |
| `INSERT_INTO_SELECT` | Reads of protected source columns in `INSERT ... SELECT` |
| `UPDATE_SELECT` | Outputs of subqueries, derived tables, views, or CTEs in `UPDATE` that reference protected source columns, and assignments that copy or compute values from protected source columns |
| `DELETE_SELECT` | Outputs of subqueries, derived tables, views, or CTEs in `DELETE` that reference protected source columns |
| `CTAS` | Reserved for `CREATE TABLE ... SELECT`. TiDB does not support this SQL statement. |
| `NONE` | No operation restrictions; the default |

Specify one or more operation names in parentheses, or use `RESTRICT ON NONE` to clear them.

To try `INSERT_INTO_SELECT` with the policy from [Create and use a masking policy](#create-and-use-a-masking-policy), first create a destination table and grant the reader permission to write to it. Run these statements as an administrator:

```sql
CREATE TABLE masking_demo.phone_copy (phone VARCHAR(20));
GRANT INSERT ON masking_demo.phone_copy TO 'masking_reader'@'%';
```

With `mask_phone` enabled and restricting `INSERT_INTO_SELECT`, connect as `masking_reader` and attempt to copy the protected column:

```sql
INSERT INTO masking_demo.phone_copy (phone)
SELECT phone FROM masking_demo.contacts;
```

```text
ERROR 8278 (HY000): Access to masked column 'phone' is blocked by the masking policy RESTRICT ON setting. Contact the policy administrator to check the expression and current user or role.
```

For a restricted operation, TiDB evaluates session-constant user or role conditions and permits access only if the resulting policy expression is the original column. A data-dependent expression, or another expression that TiDB cannot establish as returning the original column, does not authorize the operation.

`UPDATE_SELECT` also covers direct assignments such as `UPDATE t SET other_column = phone`, assignments in joined updates, and `INSERT ... ON DUPLICATE KEY UPDATE` assignments that read a protected column of the existing row. Assigning a column directly to itself, such as `SET phone = phone`, is allowed. Computing a new value from it, such as `SET phone = UPPER(phone)`, is restricted.

For direct base-table reads, the assignment check does not block comparisons in `WHERE` or `JOIN ... ON`. TiDB checks the outputs of subqueries, derived tables, views, and CTEs separately under `UPDATE_SELECT` or `DELETE_SELECT`.

## Query behavior and limitations

Masking policies use **AT RESULT** semantics:

- Ordinary `WHERE`, `JOIN`, `GROUP BY`, `HAVING`, and `ORDER BY` processing uses original values. Grouping and deduplication happen before result masking, so different original values can appear as identical masked values in separate result rows.
- Result expressions such as `CONCAT(phone, '!')` are evaluated using the masked column value after filtering and sorting.
- A scalar, `IN`, or quantified-comparison subquery used in a predicate can expose a masked output to the outer comparison. This differs from a direct predicate on a base column. `MIN` and `MAX` outputs in predicate subqueries retain their original aggregate values. If TiDB cannot preserve masking for the output of a predicate subquery, that output can also retain original values. Do not use predicate subqueries as an access-control boundary.
- Snapshot and stale reads use the policy state at the read timestamp. A read from before a policy was created is not protected by that policy.

The following limitations apply:

- Supported policy target types include character and binary strings, the `TEXT` and `BLOB` families, integer, floating-point, and decimal types, and `DATE`, `TIME`, `DATETIME`, `TIMESTAMP`, and `YEAR`. Other types, such as `JSON`, are not supported. For the input types of individual functions, see [Masking Functions](/functions-and-operators/masking-functions.md).
- You cannot change the type, length, or precision of a column that has a policy, even if the policy is disabled. Before dropping the policy, block access by non-exempt sessions. Change the column, then recreate the policy with an expression appropriate for the new type. Restore access only after verifying masking and operation restrictions with a non-exempt account and confirming that the GC safe point has passed the policy recreation timestamp. Otherwise, historical reads whose timestamps fall between dropping and recreating the policy can return original values.
- TiDB rejects result shapes when it cannot preserve a policy, with an error starting with `masking policy cannot be preserved through`. Examples include scalar subqueries that return a protected column in the result list, window functions over protected values, recursive CTE outputs that require masking, and `UNION` outputs with incompatible protected sources.
- `MIN` and `MAX` over a directly protected column can return a masked result. Other aggregates over protected values, such as `GROUP_CONCAT`, are rejected when their result cannot preserve the policy. `COUNT(*)` can still return row counts.
- Result expressions over protected columns that contain functions such as `RAND()`, variable assignments, or advisory lock functions are rejected because TiDB cannot safely rebuild them for result masking. These query-shape restrictions also apply to exempt users while the policy is enabled.
- Outside result fields, expressions that store original protected values in session state, such as `WHERE LENGTH(@v := phone) > 0`, are rejected unless the policy resolves to the original column for the current session. This check applies even with `RESTRICT ON NONE`.
- Non-transactional DML (`BATCH`) cannot use a shard column that is masked for the current session, even with `RESTRICT ON NONE`. This also applies to `DRY RUN` and `DRY RUN QUERY`.
- Whether a query can use a cached plan depends on the policy expression. Queries whose policy expressions use masking built-ins or supported conditions based on the current user or active roles can use cached plans. However, a policy containing `CONCAT`, for example, bypasses plan caches with the warning `masking policy contains a function that cannot be safely cached`. Do not assume all protected queries can use a cached plan.

## Backup, restore, and replication

BR backs up `mysql.tidb_masking_policy` with other system tables when the table filter selects it. A full backup includes it by default. However, BR does not restore masking policies:

- Snapshot restore skips the policy system table, including when `--with-sys-table` is specified. It does not create or change policies, and preserves policies already present on the target cluster.
- Incremental restore does not replay `CREATE`, `ALTER`, or `DROP` masking-policy DDL. You must apply policy changes made after the base backup manually on the target cluster.
- Point-in-time recovery does not rebuild source-cluster masking policies on the target cluster.

The masking policy records reference table and column IDs, which can change during restore. Directly copying rows from `mysql.tidb_masking_policy` does not preserve the bindings.

Before each backup, use `SHOW MASKING POLICIES FOR table_name` to save a timestamped copy of the policy definitions for each table outside the source cluster, including policy names, target columns, expressions, restrictions, and status. Save a new copy whenever policies change, and retain earlier copies.

Keep access by non-exempt sessions blocked throughout the restore and the following steps:

1. Recreate the policies on the target tables using policy DDL and the saved definitions for the target recovery point, and configure the accounts and roles referenced by the expressions.
2. Verify query results and restricted operations using both exempt and non-exempt accounts.
3. Restore access only after confirming that the GC safe point has passed the recreation timestamp of the last required policy.

Log-backup files can contain policy metadata because log backup records changes across the data key range. Masking does not redact stored backup data.

For TiCDC deployments, configure and verify policies, accounts, and roles on the downstream cluster separately. Do not assume that source policies are transferred automatically. SQL-based export and validation tools can receive masked values when they run as a non-exempt account.

## See also

- [Privilege Management](/privilege-management.md)
- [Role-Based Access Control](/role-based-access-control.md)
- [BR Overview](/br/backup-and-restore-overview.md)
