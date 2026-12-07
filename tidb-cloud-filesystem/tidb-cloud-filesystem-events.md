---
title: TiDB Cloud Filesystem Events
summary: Learn how to view TiDB Cloud Filesystem events, filter event history, and identify supported event types and retention policies.
---

# TiDB Cloud Filesystem Events

TiDB Cloud Filesystem logs historical events at the file system level. An *event* records a change in your file system, such as an update to its usage limits or access tokens. You can view the logged events on the **Events** page, including the event type, status, message, time, and trigger user.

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
| UpdateFilesystemObjectNamespace | Update an object namespace |
| DeleteFilesystemObjectNamespace | Delete an object namespace |
| GenerateFilesystemToken | Generate a file system token |
| RevokeFilesystemToken | Revoke a file system token |
| ActivateFilesystemToken | Activate a file system token |
| DeactivateFilesystemToken | Deactivate a file system token |
| UpdateMigrationFilesystemState | Update the migration state or reconcile usage limits for a file system |

For each event, the following information is logged:

- **Event Type**: the type of change.
- **Status**: the event status.
- **Message**: a summary of the change. Hover over a truncated message to view the full text.
- **Time**: the time the event was recorded.
- **Triggered by**: the user or actor that triggered the event, such as a user email address, an API key identifier, or a file system token actor.

## Event retention policy

Event data is kept for 90 days.
