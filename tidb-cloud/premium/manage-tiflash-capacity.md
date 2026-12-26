---
title: Manage TiFlash Capacity in TiDB Cloud Premium
summary: Learn how to enable, resize, and disable TiFlash on TiDB Cloud Premium and how TiFlash capacity is billed.
---

# Manage TiFlash Capacity in TiDB Cloud Premium

[TiFlash](/tiflash/tiflash-overview.md) is a columnar storage engine that accelerates analytical queries, such as large-scale aggregations and joins. It enables you to run real-time analytical workloads alongside transactional workloads on the same TiDB instance.

TiFlash is disabled by default on new TiDB Cloud Premium instances. You can enable it when creating an instance or at any time afterward. After enabling TiFlash, you can specify which tables to replicate to TiFlash using SQL statements.

If your workload is primarily transactional, you can leave TiFlash disabled to avoid additional compute charges.

## Choose a capacity

TiFlash compute capacity is measured in Capacity Units (CUs). One CU corresponds to one vCPU.

TiDB Cloud Premium supports the following TiFlash capacity options:

| Provisioned capacity | Compute capacity |
|---|---|
| 4 CU (default) | 4 vCPUs |
| 8 CU | 8 vCPUs |
| 16 CU | 16 vCPUs |
| 32 CU | 32 vCPUs |
| 48 CU | 48 vCPUs |
| 64 CU | 64 vCPUs |
| 96 CU | 96 vCPUs |

You can increase or decrease TiFlash capacity based on your analytical workload requirements. Provisioned TiFlash capacity does not automatically scale with query demand.

For more information about charges, see [Billing](#billing).

## Enable TiFlash

You can enable TiFlash when creating a TiDB Cloud Premium instance or by updating the capacity of an existing instance.

### When you create an instance

1. Follow the steps in [Create a TiDB Cloud Premium Instance](/tidb-cloud/premium/create-tidb-instance-premium.md).

2. In the **Capacity** section, turn on **TiFlash (Columnar) Storage**.

3. Select the desired **Provisioned Capacity**. The default value is **4 CU**.

4. Review your configuration in the **Summary** section and click **Create**.

> **Note:**
>
> The estimated cost displayed in the **Summary** section does not include TiFlash provisioned capacity charges. These charges are billed separately based on the selected capacity and the duration for which it is provisioned.

### For an existing instance

1. Log in to the [TiDB Cloud console](https://tidbcloud.com/).

2. On the **My TiDB** page, click the name of your target instance to go to its **Overview** page.

3. In the **Capacity** section, click **Update Capacity**.

4. Turn on **TiFlash (Columnar) Storage** and select the desired **Provisioned Capacity**.

5. Review your configuration and click **Update Capacity**.

6. When the instance status changes to **Active**, verify the **TiFlash Capacity** on the **Overview** page.

> **Note:**
>
> If the TiFlash configuration is unavailable for your instance due to an earlier version, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) to request an upgrade.

## Create and verify TiFlash replicas

Enabling TiFlash provisions compute capacity. Data replication does not start automatically. You need to create TiFlash replicas for the tables you want to analyze.

For detailed instructions, see [Create TiFlash Replicas](/tiflash/create-tiflash-replicas.md).

To check the replication progress, execute the following SQL statement:

```sql
SELECT TABLE_SCHEMA, TABLE_NAME, AVAILABLE, PROGRESS
FROM information_schema.tiflash_replica;
```

- `AVAILABLE` indicates whether the TiFlash replica of a table is available. `1` means available, and `0` means unavailable.
- `PROGRESS` indicates the replication progress, with a value between `0` and `1`.

When the TiFlash replicas are available, you can [read data from TiFlash](/tiflash/use-tidb-to-read-tiflash.md).

## Change TiFlash capacity

You can adjust the provisioned TiFlash capacity as your analytical workload changes.

1. On the **My TiDB** page, click the name of your target instance.

2. On the **Overview** page, locate the **Capacity** section and click **Update Capacity**.

3. Under **TiFlash (Columnar) Storage**, select a different **Provisioned Capacity**.

4. Review your configuration and click **Update Capacity**.

5. When the instance status changes to **Active**, verify the updated **TiFlash Capacity** on the **Overview** page.

## Disable TiFlash

If you no longer need TiFlash, you can disable it to stop incurring TiFlash provisioned capacity charges.

Before disabling TiFlash, you must remove all TiFlash replicas from your instance.

1. Check which tables have TiFlash replicas.

    ```sql
    SELECT TABLE_SCHEMA, TABLE_NAME
    FROM information_schema.tiflash_replica;
    ```

2. For each table with TiFlash replicas, execute the following SQL statement. Replace `db_name` and `table_name` with your database and table names.

    ```sql
    ALTER TABLE db_name.table_name SET TIFLASH REPLICA 0;
    ```

3. Query `information_schema.tiflash_replica` again to confirm that no TiFlash replicas remain.

4. On the instance's **Overview** page, locate the **Capacity** section and click **Update Capacity**.

5. Turn off **TiFlash (Columnar) Storage** and click **Update Capacity**.

6. When the instance status changes to **Active**, verify that **TiFlash Capacity** shows **Disabled** on the **Overview** page.

> **Note:**
>
> Removing TiFlash replicas does not affect the original data stored in TiKV. You can enable TiFlash again and recreate the replicas when needed.

## Restore from a snapshot

When you restore a snapshot to a new TiDB Cloud Premium instance, TiFlash is disabled by default on the new instance, even if TiFlash is enabled on the source instance.

You can enable TiFlash and select the provisioned capacity independently during the restore process.

For more information, see [Back Up and Restore TiDB Cloud Premium Data](/tidb-cloud/premium/backup-and-restore-premium.md).

## Billing

### TiFlash capacity charges

TiFlash compute capacity is billed separately based on the provisioned capacity and the duration for which it is provisioned.

**TiFlash compute charge = Provisioned CUs × Hours provisioned × Regional price per CU-hour**

For example, if you provision 4 CU for 10 hours and then 8 CU for 2 hours, your total usage is 56 CU-hours (4 × 10 + 8 × 2).

- Charges continue while capacity is provisioned, even when no analytical queries are running.
- When you change capacity, the new capacity applies to billing once the change takes effect.
- Removing all TiFlash replicas does not stop capacity charges. Charges stop when disabling TiFlash takes effect.

Columnar storage is billed separately. For pricing details, see [TiDB Cloud Premium Pricing Details](https://www.pingcap.com/tidb-cloud-premium-pricing-details/).

### View TiFlash charges

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.

2. In the left navigation pane, click **Billing**. On the **Billing** page, the **Bills** tab is displayed by default.

3. On the **Bills** tab, go to **Summary by Service**.

4. Expand **TiDB Cloud Premium** > **TiFlash** to view **TiFlash Capacity** charges.

You can also use [Cost Explorer](/tidb-cloud/tidb-cloud-billing.md#cost-explorer) to view TiFlash charges for a specific instance by filtering by **Cluster** and **Service**.
