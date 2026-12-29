---
title: TiDB Cloud Premium Reserved Events
summary: Learn how to view the historical events for your TiDB Cloud Premium Reserved instances and understand the event types.
---

# TiDB Cloud Premium Reserved Events

For TiDB Cloud Premium Reserved instances, TiDB Cloud logs the historical events at the instance level. An *event* indicates a change in your TiDB Cloud Premium Reserved instance. You can view the logged events on the **Events** page, including the event type, status, message, trigger time, and trigger user.

> **Note:**
>
> TiDB Cloud Premium Reserved is currently in preview.

This document describes how to view the historical events using the **Events** page and lists the supported event types.

## View the Events page

To view the events on the **Events** page, take the following steps:

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click the name of your target TiDB Cloud Premium Reserved instance to go to its overview page.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. In the left navigation pane, click **Monitoring** > **Events**.

## Logged events

TiDB Cloud Premium Reserved logs the following types of events:

| Event Type | Description |
| :--- | :--- |
| CreateInstance | Create an instance |
| CreateDataMigration | Create a Data Migration task |
| DeleteDataMigration | Delete a Data Migration task |
| PauseDataMigration | Pause a Data Migration task |
| ResumeDataMigration | Resume a Data Migration task |
| ImportData | Import data |
| CreatePrivateEndpoint | Create an AWS Private Endpoint for external services |
| DeletePrivateEndpoint | Delete an AWS Private Endpoint for external services |
| CreateChangefeed | Create a changefeed |
| ScaleChangefeed | Scale a changefeed |
| PauseChangefeed | Pause a changefeed |
| ResumeChangefeed | Resume a changefeed |
| EditChangefeed | Edit a changefeed |
| DeleteChangefeed | Delete a changefeed |
| BackupCluster | Back up a cluster |
| DeleteBackup | Delete a backup |
| UpdateBackupSetting | Update a backup setting |
| RestoreFromBackup | Restore from backup |
| CreateExport | Create an export |
| CancelExport | Cancel an export |
| DeleteExport | Delete an export |
| RestoreInstance | Restore to an instance |
| UpdatePublicEndpoint | Update a public endpoint |
| UpdateClusterCapacity | Update an instance capacity |
| CreatePrivateLink | Create a PrivateLink endpoint |
| TiDBAutoScaling | Automatic scaling of TiDB nodes |
| TiProxyAutoScaling | Automatic scaling of TiProxy nodes |
| SupportAutoScaling | Automatic scaling of Support compute |
| DiskAutoScaling | Automatic expansion of TiKV node physical disks |

For each event, the following information is logged:

- Event Type
- Status
- Message
- Time
- Triggered By

## Event retention policy

Event data is kept for 7 days.
