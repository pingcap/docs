---
title: ti fs list-file-system-events
summary: Inspect file system change events by type, status, and author, and paginate through the change log with TiDB Cloud CLI.
---

# ti fs list-file-system-events

Lists recorded change events for one file system, newest first. The command requires TiDB Cloud API credentials and an explicit `--file-system-id`. A file system token cannot authorize this request. You do not need a locally stored token for the file system.

> **Note:**
>
> This command is pending release. Check `ti fs help` for support in your CLI build. TiDB Cloud CLI (`ti`) is currently in public preview, and its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs list-file-system-events
  --file-system-id <string>
  [--type <string>]
  [--status <string>]
  [--author <string>]
  [--author-contains <string>]
  [--limit <int32>]
  [--before-id <int64>]
  [--all]
  [--help]
  [--version]
```

## Options

- `--file-system-id <string>`: Specify the file system whose change log is read. This option is required; `TI_FS_FILE_SYSTEM_ID` does not replace it.
- `--type <string>`: Filter by event type. Repeat the flag or separate values with commas. If omitted, all types are included.
- `--status <string>`: Filter by `started`, `succeeded`, `failed`, `cancelled`, or `skipped`.
- `--author <string>`: Match the recorded author exactly, for example, `user@example.com`.
- `--author-contains <string>`: Match a case-insensitive substring of the recorded author.
- `--limit <int32>`: Set the page size from 0 through 200. The default is `0`, which uses the service default of 50 events.
- `--before-id <int64>`: Return events older than this event ID. The default is `0`, which starts at the newest page. Negative values are rejected.
- `--all`: Follow pagination cursors and return all matching events. `--limit` controls each page size.
- `--help`: Display help information.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Output

The JSON result contains `file_system_id`, `events`, `total`, and, when another page might be available, `next_before_id`. Each event includes `id`, `created_at`, `type`, `status`, and `summary`, with `author`, `resource`, and `detail` when available. `total` counts events matching the filters and is independent of the pagination cursor.

Pass `next_before_id` to `--before-id` and repeat the original filters to request older matching events, or use `--all` to follow the cursors automatically with the same filters. A full page can include a cursor even when the next page is empty.

Text output includes `TIME`, `TYPE`, `STATUS`, `AUTHOR`, and `SUMMARY` columns, the number of shown and matching events, and the next-page cursor when present.

The change log records state-changing operations. Reads and requests rejected before an event is started do not produce entries. An operation can have a `started` event and a separate terminal event, so event counts do not represent operation counts. Application journal entries are separate from this change log.

## Examples

- Inspect recent failed operations:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --status failed --limit 20 --output text
    ```

- Retrieve all matching events for an author:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --author user@example.com --all \
      --query 'events[].{type: type, status: status, summary: summary}'
    ```

- Read the next page of failed operations using the cursor from the first example:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --status failed --before-id <next-before-id> --limit 20 --output text
    ```

## Related documentation

- [Manage File Systems in TiDB Cloud Filesystem](/tidb-cloud-filesystem/manage-filesystem-resources.md)
- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
