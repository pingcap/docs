---
title: SHOW MASKING POLICIES
summary: An overview of the usage of SHOW MASKING POLICIES for the TiDB database.
---

# SHOW MASKING POLICIES <span class="version-mark">New in v8.5.9 and v9.0.0</span>

The `SHOW MASKING POLICIES` statement lists the enabled and disabled [masking policies](/column-masking-policy.md) for a table.

## Synopsis

```ebnf+diagram
ShowMaskingPoliciesStmt ::= 'SHOW' 'MASKING' 'POLICIES' 'FOR' TableName ( 'WHERE' Expression )?

TableName ::= ( DatabaseName '.' )? Identifier
```

The optional `WHERE` clause filters rows using the output columns. If the table has no matching policies, the statement returns an empty result.

## Required privileges

You need at least one of `SELECT`, `INSERT`, `UPDATE`, or `REFERENCES` on the table.

## Output columns

| Column | Description |
| --- | --- |
| `Policy_name` | The name of the policy. |
| `Column_name` | The column bound to the policy. |
| `Expression` | The SQL expression that determines the masked result. |
| `Status` | `ENABLED` or `DISABLED`. |
| `Function_type` | If the outermost function in the expression is `MASK_FULL`, `MASK_PARTIAL`, `MASK_NULL`, or `MASK_DATE`, this column shows that function name. For other expressions, such as `CASE`, it shows `CUSTOM`. |
| `Restrict_on` | The configured restriction names, separated by commas, or `NONE` if the policy has no restrictions. |

## Examples

In the current database, create a table and a policy, then list the policies for the table.

```sql
CREATE TABLE masking_show_demo (phone VARCHAR(20));

CREATE MASKING POLICY mask_phone
    ON masking_show_demo (phone)
    AS MASK_FULL(phone)
    RESTRICT ON (INSERT_INTO_SELECT);

SHOW MASKING POLICIES FOR masking_show_demo;
```

```text
+-------------+-------------+--------------------+---------+---------------+--------------------+
| Policy_name | Column_name | Expression         | Status  | Function_type | Restrict_on        |
+-------------+-------------+--------------------+---------+---------------+--------------------+
| mask_phone  | phone       | MASK_FULL(`phone`) | ENABLED | MASK_FULL     | INSERT_INTO_SELECT |
+-------------+-------------+--------------------+---------+---------------+--------------------+
```

The following query returns only policies for the `phone` column.

```sql
SHOW MASKING POLICIES FOR masking_show_demo WHERE column_name = 'phone';
```

## MySQL compatibility

`SHOW MASKING POLICIES` is a TiDB extension to MySQL syntax.

## See also

- [CREATE MASKING POLICY](/sql-statements/sql-statement-create-masking-policy.md)
- [ALTER TABLE ... MASKING POLICY](/sql-statements/sql-statement-alter-table-masking-policy.md)
- [SHOW CREATE TABLE](/sql-statements/sql-statement-show-create-table.md#masking-policy-annotations)
