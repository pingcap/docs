---
title: Masking Functions
summary: Learn how to use TiDB masking functions to replace entire values, preserve selected characters or date components, and return NULL.
---

# Masking Functions <span class="version-mark">New in v8.5.9 and v9.0.0</span>

Use masking functions in [masking policies](/column-masking-policy.md) or call them directly in SQL. When the argument types are valid for the function, a `NULL` argument produces `NULL`.

> **Note:**
>
> Calling a masking function directly in a SQL statement only transforms the expression result; it does not create or enforce a masking policy.

## `MASK_FULL()`

`MASK_FULL(value)` replaces the entire value according to its type.

| Input type | Result |
| --- | --- |
| Character strings | One `X` per character |
| Binary strings and `BLOB` values | One `X` per byte |
| `DATE` | `1970-01-01` |
| `DATETIME` and `TIMESTAMP` | `1970-01-01 00:00:00`, with the input type and fractional seconds precision |
| `TIME` | Zero duration, with the input precision |
| `YEAR`, floating-point types, and `DECIMAL` | Zero, with the input type |

For ordinary integer types, including `INT`, `BIGINT`, and their unsigned variants, use [`MASK_NULL()`](#mask_null) or a custom expression. `MASK_FULL()` takes one argument and uses `X` as the replacement character for strings.

```sql
SELECT MASK_FULL('secret');
```

The result is `XXXXXX`.

## `MASK_PARTIAL()`

`MASK_PARTIAL(value, preserve_left, preserve_right, mask_char)` keeps the specified number of characters at each end of a string and replaces the middle characters with `mask_char`.

- `value` must be a character or binary string. The function counts characters for character strings and bytes for binary strings.
- `preserve_left` and `preserve_right` must be non-negative integers. If the preserved portions cover the whole input, the function returns the original value. Choose counts that also mask short values in your data.
- `mask_char` must contain exactly one character for character strings or one byte for binary strings.

```sql
SELECT MASK_PARTIAL('13812345678', 3, 4, '*');
```

The result is `138****5678`.

## `MASK_NULL()`

`MASK_NULL(value)` returns SQL `NULL`. It accepts any [column type supported by masking policies](/column-masking-policy.md#query-behavior-and-limitations), including ordinary integers.

```sql
SELECT MASK_NULL(12345);
```

The result is `NULL`.

## `MASK_DATE()`

`MASK_DATE(value, date_template)` replaces components of a `DATE`, `DATETIME`, or `TIMESTAMP` value. For `DATETIME` and `TIMESTAMP`, the time portion becomes midnight and the result retains the input type and fractional seconds precision. `MASK_DATE()` does not accept `TIME` or `YEAR` values.

`date_template` has three components separated by hyphens. Use an uppercase `Y`, `M`, or `D` to preserve the year, month, or day, respectively. Use a fixed number to replace a component. Fixed numbers can omit leading zeroes. The resulting date must be valid.

```sql
SELECT MASK_DATE(CAST('1990-05-15' AS DATE), 'Y-01-01');
```

The result is `1990-01-01`.

| Template | Result for `1990-05-15` |
| --- | --- |
| `'1970-01-01'` | `1970-01-01` |
| `'Y-01-01'` | `1990-01-01` |
| `'Y-M-1'` | `1990-05-01` |
| `'2000-1-1'` | `2000-01-01` |

## See also

- [Masking Policies](/column-masking-policy.md)
- [CREATE MASKING POLICY](/sql-statements/sql-statement-create-masking-policy.md)
