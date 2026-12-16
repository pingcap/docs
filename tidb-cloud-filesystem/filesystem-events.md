---
title: TiDB Cloud Filesystem Events
summary: Learn how to view TiDB Cloud Filesystem events, filter event history, and identify supported event types and retention policies.
---

# TiDB Cloud Filesystem Events

TiDB Cloud Filesystem logs historical events for each file system. An *event* records a file system management operation (such as updating usage limits or generating an access token), along with when it occurred and who triggered it.

## View events

You can view these events using either the TiDB Cloud console or the TiDB Cloud CLI.

<SimpleTab groupId="console-cli">

<div label="Console" value="console">

To view the events for a file system, take the following steps:

1. On the [**File Systems**](https://tidbcloud.com/filesystems) page, select the cloud provider and region, and then click the name of your target file system to go to its overview page.

    > **Tip:**
    >
    > If you are in multiple organizations, switch to your target organization first.

2. In the left navigation pane, click **Events**.

The page shows events from the last 2 days by default. You can filter events by type, status, who triggered them, and time range.

To specify a custom time range, do the following:

1. Open the time range menu, which shows **Past 2 days** by default, and select **Custom**.
2. Set the **Start** and **End** dates and times. Check the time zone information shown at the bottom of the menu.
3. Click **Apply** to view events for that time range.

</div>

<div label="CLI" value="cli">

Before you begin, [install TiDB Cloud CLI](/tidb-cloud-filesystem/filesystem-quick-start.md#step-1-install-tidb-cloud-cli) and [configure it with your TiDB Cloud API keys](/tidb-cloud-filesystem/filesystem-quick-start.md#step-2-configure-tidb-cloud-cli). Viewing events requires API keys; a file system token does not grant access to the event history.

List recent events for your file system. Replace `<file-system-id>` with its ID. If you do not know the ID, run `ti fs list-file-systems` to find it.

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --output text
```

> **Note:**
>
> Both `list-file-systems` and `list-file-system-events` use the region configured in your CLI profile. If your file system is in a different region, you need to also specify the target region with `--region "<region-code>"` in these commands.

The `ti fs list-file-system-events` command returns up to 50 events, newest first. Each row shows when an event occurred, its type and status, who triggered it, and a summary of the change.

Always include `--file-system-id` with this command, even if you have set `TI_FS_FILE_SYSTEM_ID`.

To investigate failed operations, add `--status failed`:

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --status failed \
  --output text
```

You can narrow the results further by adding filters:

- To show a specific type of operation, use `--type` with an `Event` prefix before the type listed in [Logged events](#logged-events). For example, `--type EventGenerateFilesystemToken` shows token generation events.
- To show events triggered by a specific user, use `--author "user@example.com"` to match the recorded email address exactly, or `--author-contains "example.com"` to match part of it without regard to case.

To retrieve all matching events instead of only the first page, add `--all` to your command.

To view events for a specific time range, use `--start-time` and `--end-time`. For example:

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --start-time "2026-12-01T00:00:00Z" \
  --end-time "2026-12-02T00:00:00Z" \
  --all \
  --output text
```

Specify the date and time as shown in the example: `T` separates the date from the time, and `Z` means UTC. To use another time zone, replace `Z` with its offset. For example, `2026-12-01T08:00:00+08:00` represents the same time as `2026-12-01T00:00:00Z`.

Use `--start-time` alone to view events at or after a specific time, or `--end-time` alone to view events at or before a specific time. When you specify both, the start time must not be later than the end time.

For the full list of filters, page size options, and manual pagination instructions, see the [`list-file-system-events` reference](/ai/ti/reference/ti-fs-list-file-system-events.md).

</div>

</SimpleTab>

## Logged events

TiDB Cloud Filesystem logs the following types of events:

| Event Type | Description |
| :--- | :--- |
| CreateFilesystem | Create a file system |
| DeleteFilesystem | Delete a file system |
| UpdateFilesystem | Update file system metadata, such as its name or labels |
| UpdateFilesystemQuota | Update file system usage limits |
| UpdateFilesystemProject | Update the project label of a file system |
| UpdateFilesystemExtractConfig | Update the content extraction configuration |
| UpdateFilesystemEmbeddingConfig | Update the embedding configuration |
| UpdateFilesystemObjectNamespace | Set or change the object namespace that the file system uses |
| DeleteFilesystemObjectNamespace | Remove the object namespace binding from the file system |
| GenerateFilesystemToken | Generate a file system token |
| RevokeFilesystemToken | Revoke a file system token |
| ActivateFilesystemToken | Activate a file system token |
| DeactivateFilesystemToken | Deactivate a file system token |

> **Note:**
>
> Read operations and requests rejected before an operation starts are not logged.
>
> For token events, note the following:
>
> - The initial token issued when you create a file system does not have a separate `GenerateFilesystemToken` event.
> - Token refreshes are not logged.
> - Opening the **Files** page can automatically generate a read-only token for browsing files. This operation appears as a `GenerateFilesystemToken` event under your name, even if you did not manually create a token.

## Event details

For each event, the following information is logged:

- **Event Type**: the type of change.
- **Status**: the status of an operation: **Started**, **Succeeded**, **Failed**, **Cancelled**, or **Skipped**.

    An operation first appears as **Started**. When an operation finishes, a separate row shows the final status: **Succeeded**, **Failed**, **Cancelled**, or **Skipped** (Skipped means no change was made for that action, for example, when a request repeats the current configuration). The two rows describe the same operation. If you see only **Started**, no final status has been recorded yet.

- **Message**: a summary of the change. Hover over a truncated message to view the full text.
- **Time**: the time the event was recorded.
- **Triggered by**: who triggered the event, identified by a user email address, an API key identifier, or a caller type such as `workspace_token`. Events completed by a background job show `system`.

## Event retention policy

Event data for an existing file system is kept for 90 days. After you delete a file system, you can no longer view its **Events** page in the console.
