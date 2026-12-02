---
title: Back Up and Restore {{{ .premium }}} or {{{ .byoc }}} Data
summary: Learn how to back up and restore your {{{ .premium }}} or {{{ .byoc }}} instances.
aliases: ['/tidbcloud/restore-deleted-tidb-cluster']
---

# Back Up and Restore {{{ .premium }}} or {{{ .byoc }}} Data

This document describes how to back up and restore your data on {{{ .premium }}} or {{{ .byoc }}} instances. {{{ .premium }}} and {{{ .byoc }}} support both automatic backups and manual backups, and let you restore backup data to a new instance as needed.

Backup files can originate from the following sources:

- Active {{{ .premium }}} or {{{ .byoc }}} instances
- The Recycle Bin for backups from deleted {{{ .premium }}} or {{{ .byoc }}} instances

> **Tip:**
>
> - To learn how to back up and restore data on {{{ .dedicated }}} clusters, see [Back Up and Restore {{{ .dedicated }}} Data](/tidb-cloud/backup-and-restore.md).
> - To learn how to back up and restore data on {{{ .starter }}} or {{{ .essential }}} instances, see [Back Up and Restore {{{ .starter }}} or Essential Data](/tidb-cloud/backup-and-restore-serverless.md).

## View the Backup page

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click the name of your target {{{ .premium }}} or {{{ .byoc }}} instance to go to its overview page.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. In the left navigation pane, click **Data** > **Backup**.

## Automatic backups

{{{ .premium }}} and {{{ .byoc }}} provide enhanced automatic backup capabilities for production environments. They combine high-frequency snapshots with log backups to ensure data reliability.

### Automatic backup modes

You can choose an automatic backup mode in **Backup Settings**. The available backup types, retention periods, and pricing model depend on the selected mode.

<CustomContent plan="premium">

| Backup mode | Supported backup types | Retention and restore options | Pricing model |
| --- | --- | --- | --- |
| **Standard Bundle Mode** | <ul><li>PITR</li><li>Hourly backup snapshots</li><li>Daily backup snapshots</li></ul> | <ul><li>PITR: 7 days</li><li>Hourly snapshots: 7 days</li><li>Daily snapshots: 33 days</li><li>Daily snapshots are created at 00:00 UTC.</li></ul> | Based on incremental data volume. |
| **Custom Retention Mode** | <ul><li>PITR</li><li>Daily backup snapshots</li></ul> | You can set the retention period from 3 to 33 days. PITR and daily snapshots use the configured retention period. | Based on snapshot size multiplied by retention duration. Each backup is billed as a separate object. |

</CustomContent>

<CustomContent plan="byoc">

| Backup mode | Supported backup types | Retention and restore options |
| --- | --- | --- |
| **Standard Bundle Mode** | <ul><li>PITR</li><li>Hourly backup snapshots</li><li>Daily backup snapshots</li></ul> | <ul><li>PITR: 7 days</li><li>Hourly snapshots: 7 days</li><li>Daily snapshots: 33 days</li><li>Daily snapshots are created at 00:00 UTC.</li></ul> |
| **Custom Retention Mode** | <ul><li>PITR</li><li>Daily backup snapshots</li></ul> | You can set the retention period from 3 to 33 days. PITR and daily snapshots use the configured retention period. |

</CustomContent>

PITR lets you restore data to any point in time within the retention period. A snapshot lets you restore data from a specific hourly or daily snapshot that is still within the retention period.

### Configure automatic backups

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click the name of your target {{{ .premium }}} or {{{ .byoc }}} instance.

2. In the left navigation pane, click **Data** > **Backup**.

3. In the upper-right corner, click **...**, and then click **Backup Settings**.

4. Select an automatic backup mode:

    - **Standard Bundle Mode** uses predefined settings for PITR, hourly snapshots, and daily snapshots.
    - **Custom Retention Mode** lets you specify the automatic backup retention period and daily backup time.

5. If you select **Custom Retention Mode**, configure the following settings. Otherwise, skip this step.

    - **Backup Retention**: select a retention period from 3 to 33 days. The default value is 7 days.
    - **Daily Backup Time**: select the time of day for the daily snapshot. The time zone is displayed next to the setting.

6. Review the **Overview** section, and then click **Save**.

    The overview shows the backup types enabled by the selected backup mode, the corresponding retention periods, and the available restore options.

<CustomContent plan="byoc">

> **Note:**
>
> - For BYOC instances, TiDB Cloud does not charge for backup or restore operations. You are responsible for the storage and data transfer costs of backup files in your cloud account. A restore operation might provision nodes in your cloud account, and you are responsible for their provisioned vCPU costs.
> - If you [switch between backup modes](#switch-between-automatic-backup-modes) or reduce the retention period, TiDB Cloud might permanently delete existing automatic backups that are older than the new retention period. This action cannot be undone.

</CustomContent>

<CustomContent plan="premium">

> **Note:**
>
> - Custom Retention Mode pricing is based on snapshot size and retention duration. PITR is temporarily free during the public preview period. See [TiDB Cloud Premium Pricing Details](https://www.pingcap.com/tidb-cloud-premium-pricing-details) for more information.
> - If you [switch between backup modes](#switch-between-automatic-backup-modes) or reduce the retention period, TiDB Cloud might permanently delete existing automatic backups that are older than the new retention period. This action cannot be undone.

</CustomContent>

### Switch between automatic backup modes

To switch between **Standard Bundle Mode** and **Custom Retention Mode**, take the following steps:

1. Navigate to the [**Backup**](#view-the-backup-page) page of your instance.
2. In the upper-right corner, click **...**, and then click **Backup Settings**.
3. In the displayed dialog, select a new mode.

    - If you switch to **Custom Retention Mode**, you need to configure the backup retention period and daily backup time.
    - If you switch to **Standard Bundle Mode**, the retention periods and daily backup time are reset to the standard bundle defaults.

4. Review the retention settings in the **Overview** section, and then click **Save**.

<CustomContent plan="premium">

After you save the changes, future automatic backups are billed according to the pricing model of the selected mode.

</CustomContent>

If the new retention period is shorter than the current retention period, the confirmation dialog lists the automatic backups that are older than the new retention period and will be permanently deleted. Confirm the operation only after verifying that you no longer need those backups.

### Backup protection

To help prevent data loss and preserve a recovery point, TiDB Cloud protects **the latest successful automatic backup** of an instance until its retention period expires. Therefore, you cannot manually delete this protected latest backup, even after the instance is deleted. If you attempt to delete it, the console displays a message explaining that the backup is protected and cannot be deleted before it expires.

### Delete backup files

To delete an existing backup file for your {{{ .premium }}} or {{{ .byoc }}} instance, perform the following steps:

1. Navigate to the [**Backup**](#view-the-backup-page) page of your instance.

2. Locate the corresponding backup file you want to delete, and click **...** > **Delete** in the **Action** column.

    > **Note:**
    >
    > TiDB Cloud protects the **latest successful automatic backup** of your instance to help prevent data loss. If you attempt to delete it, the console displays a message explaining that the backup is protected and cannot be deleted before it expires.
    > If you have the `Organization Owner` or `Project Owner` role in TiDB Cloud, you can delete an automatic backup other than the latest successful one, or delete a manual backup.

## Manual backups

In addition to automatic backups, {{{ .premium }}} and {{{ .byoc }}} support manual backups. A manual backup provides a controlled, guaranteed restore point. It is highly recommended that you create a manual backup before you perform high-risk operations such as system upgrades, critical data deletion, or irreversible schema or configuration changes.

### Key characteristics

- **Retention and deletion**: unlike automatic backups, manual backups are not automatically deleted based on retention policies. They are retained until you explicitly delete them. If you delete the instance, its manual backups move to the recycle bin and remain there until you manually delete them.

<CustomContent plan="premium">

- **Storage location**: manual backups are stored in cloud storage managed by TiDB.

- **Cost**: manual backups incur additional charges because they are retained until you delete them.

</CustomContent>

<CustomContent plan="byoc">

- **Storage location**: manual backups are stored in your cloud account.

- **Cost**: TiDB Cloud does not charge for backup or restore operations. You are responsible for the storage and data transfer costs of backup files in your cloud account.

</CustomContent>

- **Limitations**: manual backups do not support point-in-time recovery (PITR) or partial backups (for example, table-level or database-level backups). You cannot restore a manual backup to an existing instance. Each restore operation creates a new instance.

- **Permissions**: both `Organization Owner` and `Instance Manager` can create manual backups. Only `Organization Owner` can restore system-managed manual backups.

### Create a manual backup

1. Navigate to the [**Backup**](#view-the-backup-page) page of your instance.

2. In the upper-right corner, click **...**, and then click **Manual Backup**.

3. Confirm the operation. After the backup is created, it appears in the **Backup List**.

You can restore a manual backup directly in the TiDB Cloud console without providing external storage credentials.

## Restore

TiDB Cloud provides restore functionality to help recover data in case of accidental loss or corruption. You can restore from backups of active instances or from deleted instances in the Recycle Bin.

### Restore mode

TiDB Cloud supports snapshot restore and point-in-time restore for your instance.

- **Snapshot Restore**: restores your instance from a specific backup snapshot. You can use this method to restore both automatic and manual backups. In the **Backup List**, manual backups are labeled with the **Manual** type and a **Permanent** expiration status.

- **Point-in-Time Restore**: restores your instance to a specific point in time.

    - Premium or BYOC instances: can be restored to any time within the last 7 days, but not earlier than the instance creation time or later than one minute before the current time. Note that PITR is not supported for manual backups.

### Restore destination

TiDB Cloud supports restoring data to a new instance.

### Restore to a new {{{ .premium }}} or {{{ .byoc }}} instance {#restore-to-a-new-instance}

To restore your data to a new {{{ .premium }}} or {{{ .byoc }}} instance, take the following steps:

1. Navigate to the [**Backup**](#view-the-backup-page) page of your instance.

2. Click **Restore**.

3. On the **Select Backup** page, choose the **Restore Mode** you want to use. You can restore from a specific backup snapshot or restore to a specific point in time.

    <SimpleTab>
    <div label="Snapshot Restore">

    To restore from a selected backup snapshot, take the following steps:

    1. Click **Snapshot Restore**.
    2. Select the backup snapshot you want to restore from.

    </div>
    <div label="Point-in-Time Restore">

    To restore to a specific point in time for a Premium or BYOC instance, take the following steps:

    1. Click **Point-in-Time Restore**.
    2. Select the date and time you want to restore to.

    </div>
    </SimpleTab>

4. Click **Next** to proceed to the **Restore to a New Instance** page.

    <CustomContent plan="premium">

    For a CMEK-protected {{{ .premium }}} backup, review the matched source key before configuring the new instance. The key must be registered and available in the original cloud provider and region. If it is not registered, an `Organization Owner` must register and authorize the original key before continuing. You cannot select another key or disable CMEK for the restored instance. For more information, see [Restore from an encrypted backup](/tidb-cloud/premium/enhanced-data-encryption-premium.md#restore-from-an-encrypted-backup).

    </CustomContent>

5. Configure your new {{{ .premium }}} or {{{ .byoc }}} instance for restoration. Follow the steps in <CustomContent plan="premium">[Create a {{{ .premium }}} Instance](/tidb-cloud/premium/create-tidb-instance-premium.md)</CustomContent><CustomContent plan="byoc">[Create a {{{ .byoc }}} Instance](/tidb-cloud/byoc/create-tidb-instance-byoc.md)</CustomContent>.

    <CustomContent plan="byoc">

    For {{{ .byoc }}}, select an active resource pool in the same cloud provider and region as the backup. The restored instance inherits the high availability mode of the selected resource pool. You can restore the same backup to a zonal or regional resource pool. If no suitable resource pool is available, an `Organization Owner` can create one before restoring the instance. Other roles cannot create resource pools. For more information, see [Create a Resource Pool](/tidb-cloud/byoc/create-resource-pool-byoc.md).

    If the selected resource pool has a Pool vCPU Limit and its current provisioned vCPU is greater than or equal to the limit, TiDB Cloud displays a warning and you cannot restore the instance to that resource pool. To continue, go to the Resource Pool details page to increase or turn off the Pool vCPU Limit, or select another resource pool.

    > **Note:**
    >
    > Even if the current provisioned vCPU is below the Pool vCPU Limit, restoring an instance might cause the total provisioned vCPU to exceed the limit. This might constrain resource scaling and degrade the performance of all instances in the resource pool. Before restoring the instance, make sure that the resource pool has sufficient vCPU capacity. If necessary, increase or turn off the Pool vCPU Limit, or select another resource pool.

    </CustomContent>

    > **Note:**
    >
    > The new instance uses the same cloud provider and region as the backup by default.

6. Click **Restore** to start the restore process.

    When the restore process starts, the instance status first changes to **Creating**. After the creation is complete, it changes to **Restoring**. The instance remains unavailable until the restore finishes and the status changes to **Available**.

### Restore from Recycle Bin

To restore a deleted {{{ .premium }}} or {{{ .byoc }}} instance from the Recycle Bin, take the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page of your organization, click **...** in the upper-right corner, and then click **Recycle Bin**.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. On the **Recycle Bin** page, click the <CustomContent plan="premium">**Premium**</CustomContent><CustomContent plan="byoc">**BYOC**</CustomContent> tab to go to the recycle bin of <CustomContent plan="premium">{{{ .premium }}}</CustomContent><CustomContent plan="byoc">{{{ .byoc }}}</CustomContent> instances.

3. Locate the <CustomContent plan="premium">{{{ .premium }}}</CustomContent><CustomContent plan="byoc">{{{ .byoc }}}</CustomContent> instance you want to restore, and then click the **>** button to expand the available backups of the instance.

4. In the row of your desired backup, click **...**, and then select **Restore**.

5. On the **Restore** page, follow the same steps as [Restore to a new instance](#restore-to-a-new-instance) to restore the backup to a new instance.

<CustomContent plan="premium">

### Restore backups from a different plan type

You can use the **Cross Plan Restore** feature to restore a backup snapshot from either of the following sources to a new {{{ .premium }}} instance:

- A backup snapshot from an active or deleted {{{ .dedicated }}} cluster hosted on AWS
- A backup snapshot from an active or deleted {{{ .essential }}} instance running TiDB version `CLOUD.202603.x` or later and hosted on AWS

The new instance must use the same cloud provider and region as the backup.

To restore a backup generated by a {{{ .dedicated }}} cluster or {{{ .essential }}} instance to a new {{{ .premium }}} instance, follow these steps:

1. On the [**My TiDB**](https://tidbcloud.com/tidbs) page, click **...** in the upper-right corner, and then click **Cross Plan Restore**.

2. In the **Select Backup** step, configure the following fields, and then click **Next**:

    - **Plan**: select **Dedicated** or **Essential** to match the source of the backup.
    - **Status**: select **Active (From My TiDB)** for an existing cluster or instance, or **Deleted (From Recycle Bin)** for a deleted cluster or instance.
    - **Cloud Provider**: this field is fixed to **AWS**.
    - **Project**: select the project that contains the source cluster or instance. Note the following:
        - If the source backup is from an active {{{ .essential }}} instance or a deleted {{{ .dedicated }}} cluster in the Recycle Bin, this field is optional and is used only to filter instances or clusters based on the selected project.
        - If the source backup is from a deleted {{{ .essential }}} instance in the Recycle Bin, this field is not required and is not displayed in the console.
    - **Cluster Name** or **Instance Name** (depending on the selected source plan): select the source cluster or instance.
    - **Backup Snapshot**: select the snapshot to restore.

3. Review **Backup Information**, and then configure **Restore to New Instance**:

    - **Plan**: select **Premium**.
    - **Project** and **Instance Name**: select a destination project as needed and enter a name for the new instance. If your role is `Organization Owner`, selecting a project is optional. If your role is `Project Owner`, you must select a project you own.
    - **Cloud Provider** and **Region**: these fields are inherited from the backup and cannot be changed.
    - Configure capacity and high availability as needed. For more information, see [Create a {{{ .premium }}} Instance](/tidb-cloud/premium/create-tidb-instance-premium.md).
    - Configure encryption for the new instance based on the source backup. For more information, see [Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md#restore-from-an-encrypted-backup).

        - **{{{ .essential }}} backup**: the new instance inherits the backup's database-layer encryption setting. If the backup uses a service-managed encryption key (SMEK), the new instance uses the same key. You cannot select a different key during restore, including a customer-managed encryption key (CMEK). If database-layer encryption was off, it stays off during restore.
        - **{{{ .dedicated }}} backup**: you can choose whether to enable database-layer encryption for the new instance, independently of the source backup's encryption setting. Leave Enhanced Data Encryption off to use only the default storage-layer encryption, or enable it to add database-layer encryption. To use CMEK, select a key registered for {{{ .premium }}} in the same AWS region. If the source backup uses a CMEK, keep the original key enabled and authorized so TiDB Cloud can read the backup, regardless of the encryption setting selected for the new instance.

    > **Note:**
    >
    > If {{{ .premium }}} is unavailable in the selected backup region, you cannot proceed with the restore. Contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) to enable {{{ .premium }}} in that region, or click **Previous** and select another backup.

4. Review the estimated monthly price and configuration, and then click **Restore** to begin restoring the backup to a new instance.

</CustomContent>

### Restore backups from cloud storage

<CustomContent plan="premium">

{{{ .premium }}} supports restoring backups from cloud storage (such as Amazon S3 and Alibaba Cloud Object Storage Service (OSS)) to a new instance. This feature is compatible with backups generated from {{{ .dedicated }}} clusters or TiDB Self-Managed clusters.

</CustomContent>

<CustomContent plan="byoc">

{{{ .premium }}} and {{{ .byoc }}} support restoring backups from cloud storage (such as Amazon S3) to a new instance. This feature is compatible with backups generated from {{{ .dedicated }}} clusters or TiDB Self-Managed clusters.

</CustomContent>

<CustomContent plan="premium">

> **Note:**
>
> - Currently, only backups located in **Amazon S3** and **Alibaba Cloud OSS** are supported for restore.
> - You can restore backups only to a new instance hosted by the same cloud provider as your storage bucket.
> - For a CMEK-protected {{{ .dedicated }}} backup, keep the original key active and authorized to decrypt the backup, and restore to a new {{{ .premium }}} instance in the original cloud provider and region using a registered {{{ .premium }}} key (the same key or another registered key in that region). For more information, see [Restore from an encrypted backup](/tidb-cloud/premium/enhanced-data-encryption-premium.md#restore-from-an-encrypted-backup).
> - For backups without database-layer encryption, additional cross-region data transfer fees might apply if the instance and the storage bucket are in different regions.

</CustomContent>

<CustomContent plan="byoc">

> **Note:**
>
> - Currently, only backups located in **Amazon S3** are supported for restore.
> - You can restore backups only to a new instance hosted by the same cloud provider as your storage bucket.
> - If the instance and the storage bucket are located in different regions, additional cross-region data transfer fees might apply.

</CustomContent>

#### Steps

Before you begin, ensure that you have an access key and secret key with sufficient permissions to access the backup files.

To restore backups from cloud storage, do the following:

1. Log in to the [TiDB Cloud console](https://tidbcloud.com), and then navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page. In the upper-right corner, click **...**, and then click <CustomContent plan="premium">**Restore from Cloud Storage to Premium**</CustomContent><CustomContent plan="byoc">**Restore from Cloud Storage to BYOC**</CustomContent>.

2. In the **Select Backup** section, provide the following information:

    <CustomContent plan="premium">

    - **Cloud Provider**: select the cloud provider where your backup files are stored.
    - **Region**: if your backup files are stored in Alibaba Cloud OSS, select or enter the bucket region.
    - **Backup Files URI**: enter the URI of the top-level folder that contains your backup files.
    - **Access Key ID**: enter your access key ID.
    - **Access Key Secret**: enter your access key secret.

    </CustomContent>

    <CustomContent plan="byoc">

    - **Cloud Provider**: this field is fixed to **Amazon S3**. Currently, BYOC supports restoring backups only from Amazon S3.
    - **Backup Files URI**: enter the URI of the top-level folder that contains your backup files.
    - **Access Key ID**: enter your access key ID.
    - **Access Key Secret**: enter your access key secret.

    </CustomContent>

    > **Tip:**
    >
    > To create an access key for your storage bucket, see [Configure Amazon S3 access using an AWS access key](#configure-amazon-s3-access-using-an-aws-access-key)<CustomContent plan="premium"> and [Configure Alibaba Cloud OSS access](#configure-alibaba-cloud-oss-access)</CustomContent>.

3. Click **Verify Backup**. After verification succeeds, review the backup region, backup time, and TiDB version in the summary on the right.

4. On the same page, configure the new instance in the <CustomContent plan="premium">**Restore to a New Premium Instance**</CustomContent><CustomContent plan="byoc">**Restore to a New BYOC Instance**</CustomContent> section. Select a destination project as needed, enter an instance name, and configure the region and capacity. The cloud provider must match the backup storage provider. For more information about the settings, see <CustomContent plan="premium">[Create a {{{ .premium }}} Instance](/tidb-cloud/premium/create-tidb-instance-premium.md)</CustomContent><CustomContent plan="byoc">[Create a {{{ .byoc }}} Instance](/tidb-cloud/byoc/create-tidb-instance-byoc.md)</CustomContent>.

    <CustomContent plan="byoc">

    For {{{ .byoc }}}, select an active resource pool that matches the target cloud provider and region. The restored instance inherits the high availability mode of the selected resource pool. You can restore the same backup to a zonal or regional resource pool. If no suitable resource pool is available, an `Organization Owner` can create one before restoring the instance. Other roles cannot create resource pools. For more information, see [Create a Resource Pool](/tidb-cloud/byoc/create-resource-pool-byoc.md).

    If the selected resource pool has a Pool vCPU Limit and its current provisioned vCPU is greater than or equal to the limit, TiDB Cloud displays a warning and you cannot restore the instance to that resource pool. To continue, go to the Resource Pool details page to increase or turn off the Pool vCPU Limit, or select another resource pool.

    > **Note:**
    >
    > Even if the current provisioned vCPU is below the Pool vCPU Limit, restoring an instance might cause the total provisioned vCPU to exceed the limit. This might restrict resource scaling and affect the performance of all instances in the resource pool. Before restoring the instance, make sure that the resource pool has sufficient vCPU capacity. If necessary, increase or turn off the Pool vCPU Limit, or select another resource pool.

    </CustomContent>

    If the backup information is incorrect, update the fields in **Select Backup**, and then click **Verify Backup** again before restoring.

5. Click **Restore** to restore the backup.

## References

This section describes how to configure access for Amazon S3<CustomContent plan="premium"> and Alibaba Cloud OSS</CustomContent>.

### Configure Amazon S3 access using an AWS access key

It is recommended that you use an IAM user, rather than the AWS account root user, to create an access key.

Take the following steps to configure an access key:

1. Create an IAM user and access key.

    1. Create an IAM user. For more information, see [Create an IAM user in your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html#id_users_create_console).
    2. Sign in to the [IAM console](https://console.aws.amazon.com/iam) using your AWS account ID or account alias, and your IAM user name and password.
    3. Create an access key. For more information, see [Manage access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_CreateAccessKey).

2. Grant permissions to the IAM user.

    Create a policy with only the permissions required for your task and attach it to the IAM user. To restore data to a {{{ .premium }}} or {{{ .byoc }}} instance, grant the `s3:GetObject`, `s3:GetBucketLocation`, and `s3:ListBucket` permissions.

    The following is an example policy that allows TiDB Cloud to restore data from a specific folder in your Amazon S3 bucket.

    ```json
    {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "AllowGetBucketLocation",
                "Effect": "Allow",
                "Action": "s3:GetBucketLocation",
                "Resource": "arn:aws:s3:::<Your S3 bucket name>"
            },
            {
                "Sid": "AllowListPrefix",
                "Effect": "Allow",
                "Action": "s3:ListBucket",
                "Resource": "arn:aws:s3:::<Your S3 bucket name>",
                "Condition": {
                    "StringLike": {
                        "s3:prefix": "<Your backup folder>/*"
                    }
                }
            },
            {
                "Sid": "AllowReadObjectsInPrefix",
                "Effect": "Allow",
                "Action": "s3:GetObject",
                "Resource": "arn:aws:s3:::<Your S3 bucket name>/<Your backup folder>/*"
            }
        ]
    }
    ```

    In the preceding policy, replace `<Your S3 bucket name>` and `<Your backup folder>` with your actual bucket name and backup directory. This configuration follows the principle of least privilege by limiting access to only the necessary backup files.

> **Note:**
>
> TiDB Cloud does not store your access keys. To maintain security, [delete the access key](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_CreateAccessKey) after the import or export task is complete.

<CustomContent plan="premium">

### Configure Alibaba Cloud OSS access

To grant TiDB Cloud access to your Alibaba Cloud OSS bucket, you need to create an AccessKey pair for the bucket.

Take the following steps to configure an AccessKey pair:

1. Create a RAM user and obtain the AccessKey pair. For more information, see [Create a RAM user](https://www.alibabacloud.com/help/en/ram/user-guide/create-a-ram-user).

    In the **Access Mode** section, select **Using permanent AccessKey to access**.

2. Create a custom policy with the required permissions. For more information, see [Create custom policies](https://www.alibabacloud.com/help/en/ram/user-guide/create-a-custom-policy).

    - In the **Effect** section, select **Allow**.
    - In the **Service** section, select **Object Storage Service**.
    - In the **Action** section, select the required permissions. To restore a backup to a {{{ .premium }}} instance, grant the `oss:ListObjects` and `oss:GetObject` permissions.

        > **Tip:**
        >
        > To enhance security for restore operations, you can restrict access to the specific folder (`oss:Prefix`) where your backup files are stored rather than granting access to the entire bucket.

        The following JSON example shows a policy for a restore task. This policy restricts access to a specific bucket and backup folder.

        ```json
        {
        "Version": "1",
        "Statement": [
            {
            "Effect": "Allow",
            "Action": "oss:ListObjects",
            "Resource": "acs:oss:*:*:<Your bucket name>",
            "Condition": {
                "StringLike": {
                "oss:Prefix": "<Your backup folder>/*"
                }
            }
            },
            {
            "Effect": "Allow",
            "Action": "oss:GetObject",
            "Resource": "acs:oss:*:*:<Your bucket name>/<Your backup folder>/*"
            }
        ]
        }
        ```

    - In the **Resource** section, select the bucket and the specific objects in the bucket.

3. Attach the custom policies to the RAM user.

    For more information, see [Grant permissions to a RAM user](https://www.alibabacloud.com/help/en/ram/user-guide/grant-permissions-to-the-ram-user).

</CustomContent>
