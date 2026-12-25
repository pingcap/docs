---
title: ALTER TABLE ... MASKING POLICY
summary: An overview of the usage of ALTER TABLE ... MASKING POLICY for the TiDB database.
---

# ALTER TABLE ... MASKING POLICY <span class="version-mark">New in v8.5.9 and v9.0.0</span>

Use `ALTER TABLE` to add, modify, enable, disable, or drop a [masking policy](/column-masking-policy.md) on a table.

## Synopsis

```ebnf+diagram
AlterTableMaskingPolicyStmt ::= 'ALTER' 'TABLE' TableName MaskingPolicyAlterSpec

TableName ::= ( DatabaseName '.' )? Identifier

MaskingPolicyAlterSpec ::=
    'ADD' 'MASKING' 'POLICY' PolicyName 'ON' '(' ColumnName ')' 'AS' Expression
        ( 'RESTRICT' 'ON' Restriction )? ( 'ENABLE' | 'DISABLE' )?
|   'MODIFY' 'MASKING' 'POLICY' PolicyName 'SET' ( 'EXPRESSION' '=' Expression | 'RESTRICT' 'ON' Restriction )
|   ( 'ENABLE' | 'DISABLE' | 'DROP' ) 'MASKING' 'POLICY' PolicyName

Restriction ::= '(' Operation ( ',' Operation )* ')' | 'NONE'

Operation ::= 'INSERT_INTO_SELECT' | 'UPDATE_SELECT' | 'DELETE_SELECT' | 'CTAS'
```

## Operations and privileges

Each operation requires `ALTER` on the target table and the corresponding global dynamic privilege. `SUPER` satisfies the dynamic privilege requirement. Run each masking policy operation in a separate `ALTER TABLE` statement.

| Operation | Behavior | Dynamic privilege |
| --- | --- | --- |
| `ADD MASKING POLICY` | Adds a policy to the specified column. The policy is enabled by default and has no operation restrictions unless you specify them. | `CREATE MASKING POLICY` |
| `MODIFY MASKING POLICY ... SET EXPRESSION` | Changes the expression and keeps the policy state and restrictions. | `ALTER MASKING POLICY` |
| `MODIFY MASKING POLICY ... SET RESTRICT ON` | Replaces the restriction list and keeps the expression and state. Use `SET RESTRICT ON NONE` to clear the restrictions. | `ALTER MASKING POLICY` |
| `ENABLE MASKING POLICY` | Activates result masking and the configured operation restrictions. | `ALTER MASKING POLICY` |
| `DISABLE MASKING POLICY` | Stops result masking and operation restrictions while retaining the policy definition. | `ALTER MASKING POLICY` |
| `DROP MASKING POLICY` | Removes the definition and stops result masking and operation restrictions. | `DROP MASKING POLICY` |

`ADD MASKING POLICY` follows the same [rules for policy names, target columns, expressions, and defaults](/sql-statements/sql-statement-create-masking-policy.md#options-and-behavior) as `CREATE MASKING POLICY`. For `OR REPLACE` or `IF NOT EXISTS`, use [`CREATE MASKING POLICY`](/sql-statements/sql-statement-create-masking-policy.md).

For the scope of each restriction, see [Restrict operations that read protected columns](/column-masking-policy.md#restrict-operations-that-read-protected-columns).

## Examples

In the current database, create a table, add a masking policy, change its expression, and configure a restriction.

```sql
CREATE TABLE masking_alter_demo (phone VARCHAR(20));

ALTER TABLE masking_alter_demo
    ADD MASKING POLICY mask_phone ON (phone) AS MASK_FULL(phone);

ALTER TABLE masking_alter_demo
    MODIFY MASKING POLICY mask_phone SET EXPRESSION = MASK_PARTIAL(phone, 3, 4, '*');

ALTER TABLE masking_alter_demo
    MODIFY MASKING POLICY mask_phone SET RESTRICT ON (INSERT_INTO_SELECT);
```

Disable the policy, re-enable it, and then inspect its definition.

```sql
ALTER TABLE masking_alter_demo DISABLE MASKING POLICY mask_phone;
ALTER TABLE masking_alter_demo ENABLE MASKING POLICY mask_phone;
SHOW MASKING POLICIES FOR masking_alter_demo;
```

To remove the policy, use `ALTER TABLE ... DROP MASKING POLICY`.

```sql
ALTER TABLE masking_alter_demo DROP MASKING POLICY mask_phone;
```

## MySQL compatibility

The `ALTER TABLE` masking policy clauses are TiDB extensions to MySQL syntax.

## See also

- [ALTER TABLE](/sql-statements/sql-statement-alter-table.md)
- [CREATE MASKING POLICY](/sql-statements/sql-statement-create-masking-policy.md)
- [SHOW MASKING POLICIES](/sql-statements/sql-statement-show-masking-policies.md)
