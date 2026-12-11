---
title: TiDB Cloud Filesystem Events
summary: Learn how to view TiDB Cloud Filesystem events, filter event history, and identify supported event types and retention policies.
---

# TiDB Cloud Filesystem Events

TiDB Cloud Filesystem logs historical events for each file system. An *event* records a file system management operation, such as updating usage limits or generating an access token. You can use the **Events** page to see what happened, when it happened, and who triggered it.

## View the Events page

To view the events for a file system, take the following steps:

1. On the [**File Systems**](https://tidbcloud.com/filesystems) page, select the cloud provider and region, and then click the name of your target file system to go to its overview page.

    > **Tip:**
    >
    > If you are in multiple organizations, switch to your target organization first.

2. In the left navigation pane, click **Events**.

The page shows events from the last 2 days by default. You can filter events as needed.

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
| UpdateMigrationFilesystemState | Change the migration state of a file system during a cross-region migration |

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
