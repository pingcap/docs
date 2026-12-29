---
title: CREATE MASKING POLICY
summary: An overview of the usage of CREATE MASKING POLICY for the TiDB database.
---

# CREATE MASKING POLICY <span class="version-mark">New in v8.5.9 and v9.0.0</span>

The `CREATE MASKING POLICY` statement defines how a column appears in query results. The policy can also restrict selected write operations that read the column.

## Synopsis

```ebnf+diagram
CreateMaskingPolicyStmt ::=
    'CREATE' ( 'MASKING' 'POLICY' ( 'IF' 'NOT' 'EXISTS' )? | 'OR' 'REPLACE' 'MASKING' 'POLICY' )
    PolicyName 'ON' TableName '(' ColumnName ')' 'AS' Expression
    MaskingPolicyRestrictOn? ( 'ENABLE' | 'DISABLE' )?

TableName ::= ( DatabaseName '.' )? Identifier

MaskingPolicyRestrictOn ::= 'RESTRICT' 'ON' ( '(' Operation ( ',' Operation )* ')' | 'NONE' )

Operation ::= 'INSERT_INTO_SELECT' | 'UPDATE_SELECT' | 'DELETE_SELECT' | 'CTAS'
```

## Options and behavior

- The policy name must be unique within the table and cannot contain `*` or `/`, even when quoted. Each column can have at most one policy, including a disabled policy.
- Use `ON table_name (column_name)` to specify the target table and column. The table must be a persistent base table. The target column cannot be a generated column and must have a supported data type. For details, see [prerequisites](/column-masking-policy.md#prerequisites-and-privileges) and [supported types](/column-masking-policy.md#query-behavior-and-limitations).
- Use `AS expression` to define the result. The expression can use the target column, constants, and functions, including [masking functions](/functions-and-operators/masking-functions.md). References to other columns cause an error.
- Use `RESTRICT ON` to specify the [operations to restrict](/column-masking-policy.md#restrict-operations-that-read-protected-columns). The default is `NONE`.
- Use `ENABLE` or `DISABLE` to set the policy state. If you omit this option, TiDB enables the policy.
- `OR REPLACE` creates a policy or replaces an existing policy with the same name on the same column. The new definition uses the option values you specify. Any options you omit use their default values. To change one setting and keep the others, use [`ALTER TABLE ... MASKING POLICY`](/sql-statements/sql-statement-alter-table-masking-policy.md).
- With `IF NOT EXISTS`, if a policy with the same name already exists on the same column, TiDB keeps it and returns a warning. If the initial check finds the same name on another column in the table or a different name on the target column, TiDB returns an error. If another session concurrently creates a policy with the same name on another column, TiDB can return a warning without creating the requested policy. After concurrent policy creation, use [`SHOW MASKING POLICIES`](/sql-statements/sql-statement-show-masking-policies.md) to verify the binding.

`OR REPLACE` and `IF NOT EXISTS` are mutually exclusive.

## Required privileges

You need `ALTER` on the target table and the global `CREATE MASKING POLICY` dynamic privilege. `OR REPLACE` also requires the global `ALTER MASKING POLICY` dynamic privilege. `SUPER` satisfies both dynamic privilege requirements.

## Examples

In the current database, create a table and a policy that masks the middle digits of phone numbers. The policy also restricts reads of `phone` through `INSERT ... SELECT` for sessions subject to masking.

```sql
CREATE TABLE masking_create_demo (phone VARCHAR(20));

CREATE MASKING POLICY mask_phone
    ON masking_create_demo (phone)
    AS MASK_PARTIAL(phone, 3, 4, '*')
    RESTRICT ON (INSERT_INTO_SELECT);

SHOW MASKING POLICIES FOR masking_create_demo;
```

## MySQL compatibility

`CREATE MASKING POLICY` is a TiDB extension to MySQL syntax.

## See also

- [Masking Policies](/column-masking-policy.md)
- [ALTER TABLE ... MASKING POLICY](/sql-statements/sql-statement-alter-table-masking-policy.md)
- [SHOW MASKING POLICIES](/sql-statements/sql-statement-show-masking-policies.md)
