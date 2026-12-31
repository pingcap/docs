---
title: ti fs list-file-system-events
summary: Inspect file system change events by time range, type, status, and author, and paginate through the change log with TiDB Cloud CLI.
---

# ti fs list-file-system-events

Lists recorded change events for one file system, newest first. Specify its ID with `--file-system-id` and authenticate with TiDB Cloud API credentials. File system tokens cannot authorize this command.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs list-file-system-events
  --file-system-id <string>
  [--type <string>]
  [--status <string>]
  [--author <string>]
  [--author-contains <string>]
  [--start-time <string>]
  [--end-time <string>]
  [--limit <int32>]
  [--before-id <int64>]
  [--all]
  [--help]
  [--version]
```

## Options

| Option | Required | Description |
| --- | --- | --- |
| `--file-system-id <string>` | Yes | File system whose change log is read. Specify this option explicitly; `TI_FS_FILE_SYSTEM_ID` does not replace it. |
| `--type <string>` | No | Filter by an [event type](#event-types). Repeat the flag or separate values with commas. If omitted, include all types. |
| `--status <string>` | No | Filter by `started`, `succeeded`, `failed`, `cancelled`, or `skipped`. |
| `--author <string>` | No | Match the recorded author exactly. Examples include `apikey-<public-key>` for API key authentication, an email address such as `user@example.com` for console users, and `workspace_token` for workspace tokens. |
| `--author-contains <string>` | No | Match a case-insensitive substring of the recorded author. |
| `--start-time <string>` | No | Include events recorded at or after this time (inclusive). Specify a date, time, and time zone, such as `2026-12-01T00:00:00Z`. If omitted, no start time filter is applied. |
| `--end-time <string>` | No | Include events recorded at or before this time (inclusive). Specify a date, time, and time zone, such as `2026-12-02T00:00:00Z`. If omitted, no end time filter is applied. |
| `--limit <int32>` | No | Page size from 0 through 200. The default is `0`, which uses the service default of 50 events. |
| `--before-id <int64>` | No | Return events older than this event ID. The default is `0`, which starts at the newest page. Negative values are rejected. |
| `--all` | No | Retrieve all matching events across pages. `--limit` controls each page size. |
| `--help` | No | Display help information. |
| `--version` | No | Display version information. |

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

In time values, `T` separates the date from the time, and `Z` means UTC. You can replace `Z` with a time zone offset: for example, `2026-12-01T08:00:00+08:00` represents the same time as `2026-12-01T00:00:00Z`.

Use `--start-time` alone to view events at or after a specific time, or `--end-time` alone to view events at or before a specific time. When you specify both, the start time must not be later than the end time. The CLI rejects invalid timestamps and reversed ranges before sending a request.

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
| `EventCreateBackup` | Creates a backup of the file system. |
| `EventDeleteBackup` | Deletes a backup. |
| `EventRestoreBackup` | Restores a backup. The `started` event is recorded on the source file system and the terminal event is recorded by the worker that runs the restore. |
| `EventUpdateBackupSetting` | Updates the backup setting. |
| `EventGenerateFilesystemToken` | Generates a file system token. |
| `EventRevokeFilesystemToken` | Revokes a file system token. |
| `EventActivateFilesystemToken` | Enables a file system token (`ti fs enable-file-system-token`). |
| `EventDeactivateFilesystemToken` | Disables a file system token (`ti fs disable-file-system-token`). |
| `EventUpdateMigrationFilesystemState` | Updates file system migration state. |

New event types can be added. To see which types your file system has recorded, omit `--type` and inspect `events[].type` across all pages. Events recorded under old type names appear with the summary `File system changed.` and cannot be filtered by type.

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

- Retrieve all events in a time range:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --start-time "2026-12-01T00:00:00Z" \
      --end-time "2026-12-02T00:00:00Z" \
      --all --output text
    ```

- Retrieve all events for operations performed with a specific TiDB Cloud API key pair. Replace `<public-key>` with the public key and keep the `apikey-` prefix.

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --author "apikey-<public-key>" --all \
      --query 'events[].{type: type, status: status, summary: summary}'
    ```

- Read the next page of failed operations using the cursor from the first example:

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --status failed --before-id <next-before-id> --limit 20 --output text
    ```

## Output

JSON output includes `file_system_id`, `events`, `total`, and an optional `next_before_id` cursor. Each event contains `id`, `created_at`, `type`, `status`, and `summary`, with `author`, `resource`, and `detail` when available.

When present, the `resource` object identifies the affected resource by its `kind` and, when available, its `id` and `name`.

`total` counts matching events across all pages. One operation can produce multiple events, such as `started` followed by `succeeded` or `failed`, so this count can exceed the number of operations. Use `detail.operation_id` to group events for the same operation.

Use `--all` to retrieve all matching events automatically. To paginate manually, pass `next_before_id` to `--before-id` and repeat your original filters. The service returns a cursor for a full page even if no older events remain, so the next page can be empty. Stop when `next_before_id` is omitted.

Text output shows `TIME`, `TYPE`, `STATUS`, `AUTHOR`, and `SUMMARY` columns, event counts, and the next-page cursor when present.

The log records the management operations listed above. Reads, token refresh, and requests rejected before an event starts are not recorded. [Application journals](/tidb-cloud-filesystem/use-filesystem-journals.md) contain entries written by your applications or agents and are separate from this log.

## Related documentation

- [Manage File Systems in TiDB Cloud Filesystem](/tidb-cloud-filesystem/manage-filesystem-resources.md)
- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
