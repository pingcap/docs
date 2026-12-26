---
title: Back Up and Restore {{{ .starter }}} or Essential Data
summary: Learn how to back up and restore your {{{ .starter }}} or {{{ .essential }}} instances.
aliases: ['/tidbcloud/restore-deleted-tidb-cluster']
---

# Back Up and Restore {{{ .starter }}} or Essential Data

This document describes how to back up and restore your data on {{{ .starter }}} or {{{ .essential }}} instances.

> **Tip:**
>
> To learn how to back up and restore data on TiDB Cloud Dedicated clusters, see [Back Up and Restore TiDB Cloud Dedicated Data](/tidb-cloud/backup-and-restore.md).

## View the Backup page

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click the name of your target {{{ .starter }}} or Essential instance to go to its overview page.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. In the left navigation pane, click **Data** > **Backup**.

## Automatic backups

TiDB Cloud automatically backs up your data, allowing you to restore data from a backup snapshot to minimize data loss in the event of a disaster.

### Learn about the backup setting

Automatic backup settings vary between {{{ .starter }}} instances and {{{ .essential }}} instances, as shown in the following table:

| Backup setting   | {{{ .starter }}} (free) | {{{ .starter }}} (with spending limit > 0) | {{{ .essential }}} |
|------------------|----------------------------|----------------------------|----------------------------|
| Backup Cycle     | Daily                      | Daily                      | Daily                      |
| Backup Retention | 1 day                      | Up to 30 days              | Up to 30 days              |
| Backup Time      | Fixed time                 | Configurable               | Configurable               |

> **Note:**
>
> PostgreSQL-compatible {{{ .starter }}} instances are currently free during the public preview, but their automatic backup settings are the same as those of {{{ .starter }}} instances with a spending limit greater than 0:
>
> - Backup retention is configurable from 1 to 30 days.
> - Backup time is configurable.

- **Backup Cycle** is the frequency at which backups are taken.

- **Backup Retention** is the duration for which backups are retained. Expired backups cannot be restored.

    - For a free MySQL-compatible {{{ .starter }}} instance, the backup retention is 1 day.
    - For a {{{ .starter }}} (with spending limit > 0) or {{{ .essential }}} instance, you can configure the backup retention to any value between 1 and 30 days. The default retention is 14 days.

- **Backup Time** is the time when the backup starts to be scheduled. Note that the final backup time might fall behind the configured backup time.

    - For a free MySQL-compatible {{{ .starter }}} instance, the backup time is a randomly fixed time.
    - For a {{{ .starter }}} (with spending limit > 0) or {{{ .essential }}} instance, you can configure the backup time to every half an hour. The default value is a randomly fixed time.

### Configure the backup setting

To set the backup time for a {{{ .essential }}} instance, perform the following steps:

1. Navigate to the [**Backup**](#view-the-backup-page) page of your {{{ .starter }}} or Essential instance.

2. Click **Backup Setting**. This will open the **Backup Setting** window, where you can configure the automatic backup settings according to your requirements.

3. In **Backup Time**, schedule a start time for the daily backup.

4. Click **Confirm**.

## Manual backups

For {{{ .essential }}} instances with TiDB version `CLOUD.202603.x` or later, you can create a manual backup before high-risk operations, such as critical data deletion or irreversible schema changes.

> **Note:**
>
> - You can check the TiDB version of an {{{ .essential }}} instance on its overview page in the TiDB Cloud console.
> - {{{ .essential }}} instances with TiDB version `v8.5.3` or earlier and {{{ .starter }}} do not support manual backups.

### Retention and deletion

Manual backups are retained until you explicitly delete them. The automatic backup retention setting does not apply to manual backups. If you delete an {{{ .essential }}} instance, its manual backups move to the Recycle Bin and remain there until you manually delete them. Backups in the Recycle Bin continue to incur charges until deleted. For more information, see [Delete a TiDB Cloud Resource](/tidb-cloud/delete-tidb-cluster.md).

### Create a manual backup in the console

1. Navigate to the [**Backup**](#view-the-backup-page) page of your {{{ .essential }}} instance.

2. In the upper-right corner, click **...**, and then click **Manual Backup**.

3. Confirm the operation. The backup appears in the **Backup List**.

4. Wait until the backup completes successfully before using it for a [snapshot restore](#restore-to-a-new-instance).

### Delete a manual backup

1. Navigate to the [**Backup**](#view-the-backup-page) page of your {{{ .essential }}} instance. If the instance has been deleted, locate its backups in the [Recycle Bin](#restore-from-recycle-bin).

2. Locate the manual backup you want to delete, click **...** in its row, and then click **Delete**.

3. Confirm the deletion. The deleted backup can no longer be used to restore your data.

## Restore

TiDB Cloud offer restore functionality to help recover data in case of accidental loss or corruption.

### Restore mode

TiDB Cloud supports snapshot restore and point-in-time restore for your {{{ .starter }}} or Essential instance.

- **Snapshot Restore**: restores data from a specific backup snapshot to a new {{{ .starter }}} or Essential instance. For {{{ .essential }}} instances with TiDB version `CLOUD.202603.x` or later, you can restore from either an automatic or a manual backup.

- **Point-in-Time Restore (PREVIEW)**: restores your {{{ .essential }}} instance to a specific time.

    - {{{ .starter }}} instances: not supported.
    - {{{ .essential }}} instances: restores to any time within the backup retention, but not earlier than the {{{ .essential }}} instance creation time or later than one minute before the current time.

    Point-in-time restore applies to automatic backups and is not supported for manual backups.

### Restore destination

TiDB Cloud supports restoring data to a new {{{ .starter }}} or Essential instance.

For an {{{ .essential }}} instance running TiDB version `CLOUD.202603.x` or later and hosted on AWS, you can also restore a backup snapshot to a new {{{ .premium }}} instance. For more information, see [Restore backups from a different plan type to Premium](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type).

### Restore timeout

The restore process typically completes within a few minutes. If the restore takes longer than three hours, it is automatically canceled and the new {{{ .starter }}} or Essential instance is deleted, while the source instance remains unchanged.

If the data is corrupted after a canceled restore and cannot be recovered, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) for assistance.

### Restore to a new {{{ .starter }}} or Essential instance {#restore-to-a-new-instance}

> **Note:**
>
> User credentials and permissions from the source {{{ .starter }}} or Essential instance will not be restored to the new {{{ .starter }}} or Essential instance.

To restore your data to a new {{{ .starter }}} or Essential instance, take the following steps:

1. Navigate to the [**Backup**](#view-the-backup-page) page of your {{{ .starter }}} or Essential instance.

2. Click **Restore**.

3. In **Restore Mode**, you can choose to restore from a specific backup or any point in time.

    <SimpleTab>
    <div label="Snapshot Restore">

    To restore from a selected backup snapshot, take the following steps:

    1. Click **Snapshot Restore**.
    2. Select the backup snapshot you want to restore from. To restore a manual backup of an {{{ .essential }}} instance, select the completed manual backup.

    </div>
    <div label="Point-in-Time Restore">

    To restore to a specific point in time for a {{{ .essential }}} instance, take the following steps:

    1. Click **Point-in-Time Restore**.
    2. Select the date and time you want to restore to.

    </div>
    </SimpleTab>

4. Enter a name for the new instance.
5. Update the capacity as needed.

    - For a MySQL-compatible {{{ .starter }}} instance, if you need more resources than the [free quota](/tidb-cloud/select-cluster-tier.md#usage-quota), set a monthly spending limit.
    - For a new {{{ .essential }}} instance, configure the following capacity settings based on the TiDB kernel version, and then configure advanced settings as needed.

        - For a new {{{ .essential }}} instance running on CLOUD.202603.x or later, **Elastic Mode** is selected by default and uses a fixed **Baseline RCU** of 2,000 RCUs. If you need to limit capacity, switch to **Limited Mode** and set the maximum RCU; the minimum billing RCU is calculated automatically.
        - For a new {{{ .essential }}} instance running on earlier TiDB versions, set the minimum RCU and maximum RCU.

6. Click **Restore** to begin the restore process.

Once the restore process begins, the {{{ .starter }}} or Essential instance status changes to **Restoring**. The {{{ .starter }}} or Essential instance will remain unavailable until the restore is complete and the status changes to **Available**.

### Restore from Recycle Bin

> **Note:**
>
> {{{ .starter }}} does not support restoring from Recycle Bin.

To restore a deleted {{{ .essential }}} instance from the Recycle Bin, take the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page of your organization, click **...** in the upper-right corner, and then click **Recycle Bin**.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. On the **Recycle Bin** page, click the **Essential** tab to go to the recycle bin of {{{ .essential }}} instances.

3. Locate the {{{ .essential }}} instance you want to restore, and then click the **>** button to expand the available backups of the instance. For instances with TiDB version `CLOUD.202603.x` or later, this list can include manual backups. Manual backups remain available until you explicitly delete them.

    > **Note:**
    >
    > If a {{{ .essential }}} instance **has no backup**, the deleted instance is not displayed in the Recycle Bin.

4. In the row of your desired backup, click **...**, and then select **Restore**.

5. On the **Restore** page, follow the same steps as [Restore to a new instance](#restore-to-a-new-instance) to restore the backup to a new instance.

<CustomContent plan="essential">

### Restore backups from a different plan type

You can use the **Cross Plan Restore** feature to restore a backup snapshot from an active or deleted {{{ .dedicated }}} cluster hosted on AWS to a new {{{ .essential }}} instance. The new instance must use the same cloud provider and region as the backup.

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click **...** in the upper-right corner, and then click **Cross Plan Restore**.

2. In the **Select Backup** step, configure the following fields, and then click **Next**:

    - **Plan**: select **Dedicated**.
    - **Status**: select **Active (From My TiDB)** for an existing cluster or **Deleted (From Recycle Bin)** for a deleted cluster.
    - **Cloud Provider**: this field is fixed to **AWS**.
    - **Project**: select the project that contains the source cluster. If the source backup is from a deleted {{{ .dedicated }}} cluster in the Recycle Bin, this field is optional and is used only to filter clusters based on the selected project.
    - **Cluster Name**: select the source cluster.
    - **Backup Snapshot**: select the snapshot to restore.

3. Review **Backup Information**, and then configure **Restore to New Instance**:

    - **Plan**: select **Essential**.
    - **Project** and **Instance Name**: select a destination project as needed and enter a name for the new instance. If your role is `Organization Owner`, selecting a project is optional. If your role is `Project Owner`, you must select a project you own.
    - **Cloud Provider** and **Region**: these fields are inherited from the backup and cannot be changed.
    - Configure capacity, encryption, and high availability as needed. For more information, see [Create a {{{ .starter }}} or Essential Instance](/tidb-cloud/create-tidb-cluster-serverless.md).

    > **Note:**
    >
    > If {{{ .essential }}} is unavailable in the selected backup region, you cannot proceed with the restore. Contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) to enable {{{ .essential }}} in that region, or click **Previous** and select another backup.

4. Review the estimated monthly price and configuration, and then click **Restore** to begin restoring the backup to a new instance.

> **Note:**
>
> You can also restore a backup snapshot from a {{{ .essential }}} instance running TiDB version `CLOUD.202603.x` or later and hosted on AWS to a new {{{ .premium }}} instance. For more information, see [Restore backups from a different plan type to Premium](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type).

</CustomContent>

## Limitations

- If a TiFlash replica is enabled, it will be unavailable for a period after the restore, because the data needs to be rebuilt in TiFlash.
- Manual backups are not supported for {{{ .starter }}} instances. For {{{ .essential }}} instances, manual backups require TiDB version `CLOUD.202603.x` or later.
- Manual backups do not support point-in-time restore or partial backups, such as table-level or database-level backups. Each restore creates a new instance; restoring a manual backup to an existing instance is not supported.
- A {{{ .starter }}} or {{{ .essential }}} instance with more than 1 TiB of data does not support restoring to a new instance by default. Contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) for assistance with larger datasets.
