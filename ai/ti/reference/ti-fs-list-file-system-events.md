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
- `--type <string>`: Filter by an [event type](#event-types). Repeat the flag or separate values with commas. If omitted, all types are included.
- `--status <string>`: Filter by `started`, `succeeded`, `failed`, `cancelled`, or `skipped`.
- `--author <string>`: Match the recorded author exactly, for example, `user@example.com`.
- `--author-contains <string>`: Match a case-insensitive substring of the recorded author.
- `--limit <int32>`: Set the page size from 0 through 200. The default is `0`, which uses the service default of 50 events.
- `--before-id <int64>`: Return events older than this event ID. The default is `0`, which starts at the newest page. Negative values are rejected.
- `--all`: Follow pagination cursors and return all matching events. `--limit` controls each page size.
- `--help`: Display help information.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Event types

The service currently records the following event types. Use the exact value with `--type`.

| Event type | Operation |
| --- | --- |
| `EventCreateFilesystem` | Creates a file system. |
| `EventDeleteFilesystem` | Deletes a file system. |
| `EventUpdateFilesystem` | Updates file system metadata. |
| `EventUpdateFilesystemQuota` | Updates usage limits. |
| `EventUpdateFilesystemProject` | Changes the associated project. |
| `EventUpdateFilesystemExtractConfig` | Updates content extraction configuration. |
| `EventUpdateFilesystemEmbeddingConfig` | Updates embedding configuration. |
| `EventUpdateFilesystemObjectNamespace` | Updates the object-storage namespace binding. |
| `EventDeleteFilesystemObjectNamespace` | Clears the object-storage namespace binding. |
| `EventGenerateFilesystemToken` | Generates a file system token. |
| `EventRevokeFilesystemToken` | Revokes a file system token. |
| `EventActivateFilesystemToken` | Activates a file system token. |
| `EventDeactivateFilesystemToken` | Deactivates a file system token. |
| `EventUpdateMigrationFilesystemState` | Updates file system migration state. |

New event types can be added. To find types recorded for your file system, omit `--type` and inspect `events[].type` in the result.

## Output

JSON output includes `file_system_id`, `events`, `total`, and an optional `next_before_id` cursor. Each event contains `id`, `created_at`, `type`, `status`, and `summary`, with `author`, `resource`, and `detail` when available.

`total` counts matching events across all pages. One operation can produce multiple events, such as `started` followed by `succeeded` or `failed`, so this count can exceed the number of operations.

Use `--all` to retrieve all matching events automatically. To paginate manually, pass `next_before_id` to `--before-id` and repeat your original filters. The service returns a cursor for a full page even if no older events remain, so the next page can be empty. Stop when `next_before_id` is omitted.

Text output shows `TIME`, `TYPE`, `STATUS`, `AUTHOR`, and `SUMMARY` columns, event counts, and the next-page cursor when present.

The log records the management operations listed above. Reads, token refresh, and requests rejected before an event starts are not recorded. [Application journals](/tidb-cloud-filesystem/use-filesystem-journals.md) contain entries written by your applications or agents and are separate from this log.

## Examples

- Inspect recent failed operations:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --status failed --limit 20 --output text
    ```

- Inspect token generation and revocation events:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --type EventGenerateFilesystemToken,EventRevokeFilesystemToken \
      --output text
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
