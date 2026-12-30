---
title: 管理 TiDB Cloud Premium 中的 TiFlash 容量
summary: 了解如何在 TiDB Cloud Premium 中启用、调整和禁用 TiFlash，以及 TiFlash 容量的计费方式。
---

# 管理 TiDB Cloud Premium 中的 TiFlash 容量

[TiFlash](/tiflash/tiflash-overview.md) 是一种列式存储引擎，可加速分析型查询，例如大规模聚合和连接。它使你能够在同一个 TiDB 实例上，同时运行实时分析型工作负载和事务型工作负载。

在新的 TiDB Cloud Premium 实例中，TiFlash 默认处于禁用状态。你可以在创建实例时启用它，也可以在之后的任意时间启用。启用 TiFlash 后，你可以使用 SQL 语句指定将哪些表复制到 TiFlash。

如果你的工作负载主要是事务型的，可以保持 TiFlash 为禁用状态，以避免额外的计算费用。

## 选择容量 {#choose-a-capacity}

TiFlash 计算容量以 Capacity Unit（CU）为单位进行衡量。1 CU 对应 1 个 vCPU。

TiDB Cloud Premium 支持以下 TiFlash 容量选项：

| 预配置容量 | 计算容量 |
|---|---|
| 4 CU（默认） | 4 vCPUs |
| 8 CU | 8 vCPUs |
| 16 CU | 16 vCPUs |
| 32 CU | 32 vCPUs |
| 48 CU | 48 vCPUs |
| 64 CU | 64 vCPUs |
| 96 CU | 96 vCPUs |

你可以根据分析型工作负载的需求增加或减少 TiFlash 容量。已配置的 TiFlash 容量不会随着查询需求自动扩展。

关于费用的更多信息，请参见[计费](#billing)。

## 启用 TiFlash {#enable-tiflash}

你可以在创建 TiDB Cloud Premium 实例时启用 TiFlash，也可以通过修改现有实例的容量来启用它。

### 创建实例时 {#when-you-create-an-instance}

1. 按照[创建 TiDB Cloud Premium 实例](/tidb-cloud/premium/create-tidb-instance-premium.md)中的步骤进行操作。

2. 在 **Capacity** 部分，打开 **TiFlash (Columnar) Storage**。

3. 选择所需的 **Provisioned Capacity**。默认值为 **4 CU**。

4. 在 **Summary** 部分检查你的配置，然后点击 **Create**。

> **Note:**
>
> **Summary** 部分中显示的预估费用不包含 TiFlash 预配置容量费用。这部分费用会根据所选容量以及配置持续时间单独计费。

### 对于现有实例 {#for-an-existing-instance}

1. 登录 [TiDB Cloud console](https://tidbcloud.com/)。

2. 在 **My TiDB** 页面，点击目标实例名称，进入其实例的 **Overview** 页面。

3. 在 **Capacity** 部分，点击 **Update Capacity**。

4. 打开 **TiFlash (Columnar) Storage** 并选择所需的 **Provisioned Capacity**。

5. 检查你的配置，然后点击 **Update Capacity**。

6. 当实例状态变为 **Active** 后，在 **Overview** 页面验证 **TiFlash Capacity**。

> **Note:**
>
> 如果由于实例版本属于以下版本而无法配置 TiFlash，请联系 [TiDB Cloud 支持](/tidb-cloud/tidb-cloud-support.md) 申请升级。

## 创建并验证 TiFlash 副本 {#create-and-verify-tiflash-replicas}

启用 TiFlash 会配置计算容量，但不会自动开始数据复制。你需要为要分析的表创建 TiFlash 副本。

详细说明请参见[创建 TiFlash 副本](/tiflash/create-tiflash-replicas.md)。

要检查复制进度，请执行以下 SQL 语句：

```sql
SELECT TABLE_SCHEMA, TABLE_NAME, AVAILABLE, PROGRESS
FROM information_schema.tiflash_replica;
```

- `AVAILABLE` 表示表的 TiFlash 副本是否可用。`1` 表示可用，`0` 表示不可用。
- `PROGRESS` 表示复制进度，取值范围为 `0` 到 `1`。

当 TiFlash 副本可用后，你可以[从 TiFlash 读取数据](/tiflash/use-tidb-to-read-tiflash.md)。

## 修改 TiFlash 容量 {#change-tiflash-capacity}

你可以随着分析型工作负载的变化调整已配置的 TiFlash 容量。

1. 在 **My TiDB** 页面，点击目标实例名称。

2. 在 **Overview** 页面，找到 **Capacity** 部分并点击 **Update Capacity**。

3. 在 **TiFlash (Columnar) Storage** 下，选择不同的 **Provisioned Capacity**。

4. 检查你的配置，然后点击 **Update Capacity**。

5. 当实例状态变为 **Active** 后，在 **Overview** 页面验证更新后的 **TiFlash Capacity**。

## 禁用 TiFlash {#disable-tiflash}

如果你不再需要 TiFlash，可以将其禁用，以停止产生 TiFlash 预配置容量费用。

在禁用 TiFlash 之前，你必须先从实例中移除所有 TiFlash 副本。

1. 检查哪些表具有 TiFlash 副本。

    ```sql
    SELECT TABLE_SCHEMA, TABLE_NAME
    FROM information_schema.tiflash_replica;
    ```

2. 对于每个具有 TiFlash 副本的表，执行以下 SQL 语句。将 `db_name` 和 `table_name` 替换为你的数据库名和表名。

    ```sql
    ALTER TABLE db_name.table_name SET TIFLASH REPLICA 0;
    ```

3. 再次查询 `information_schema.tiflash_replica`，确认不再有 TiFlash 副本。

4. 在实例的 **Overview** 页面，找到 **Capacity** 部分并点击 **Update Capacity**。

5. 关闭 **TiFlash (Columnar) Storage**，然后点击 **Update Capacity**。

6. 当实例状态变为 **Active** 后，在 **Overview** 页面验证 **TiFlash Capacity** 显示为 **Disabled**。

> **Note:**
>
> 移除 TiFlash 副本不会影响存储在 TiKV 中的原始数据。你可以在需要时再次启用 TiFlash 并重新创建副本。

## 从快照恢复 {#restore-from-a-snapshot}

当你将快照恢复到新的 TiDB Cloud Premium 实例时，新实例中的 TiFlash 默认处于禁用状态，即使源实例已启用 TiFlash 也是如此。

你可以在恢复过程中单独启用 TiFlash 并选择预配置容量。

更多信息，请参见[备份和恢复 TiDB Cloud Premium 数据](/tidb-cloud/premium/backup-and-restore-premium.md)。

## 计费 {#billing}

### TiFlash 容量费用 {#tiflash-capacity-charges}

TiFlash 计算容量会根据预配置容量以及配置持续时间单独计费。

**TiFlash 计算费用 = Provisioned CUs × Hours provisioned × 每个 Region 的每 CU-hour 单价**

例如，如果你配置了 4 CU 持续 10 小时，然后配置了 8 CU 持续 2 小时，则总用量为 56 CU-hours（4 × 10 + 8 × 2）。

- 即使没有运行分析型查询，只要已配置容量，就会持续计费。
- 当你修改容量时，新容量会在变更生效后用于计费。
- 移除所有 TiFlash 副本不会停止容量费用。只有在禁用 TiFlash 生效后，费用才会停止。

列式存储会单独计费。有关定价详情，请参见 [TiDB Cloud Premium Pricing Details](https://www.pingcap.com/tidb-cloud-premium-pricing-details/)。

### 查看 TiFlash 费用 {#view-tiflash-charges}

1. 在 [TiDB Cloud console](https://tidbcloud.com) 中，使用左上角的下拉框切换到目标组织。

2. 在左侧导航栏中，点击 **Billing**。在 **Billing** 页面中，默认显示 **Bills** 标签页。

3. 在 **Bills** 标签页中，前往 **Summary by Service**。

4. 展开 **TiDB Cloud Premium** > **TiFlash**，查看 **TiFlash Capacity** 费用。

你也可以使用 [Cost Explorer](/tidb-cloud/tidb-cloud-billing.md#cost-explorer)，通过按 **Cluster** 和 **Service** 进行筛选，查看特定实例的 TiFlash 费用。