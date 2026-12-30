---
title: 备份和恢复 TiDB Cloud Starter 或 Essential 数据
summary: 了解如何备份和恢复你的 TiDB Cloud Starter 或 TiDB Cloud Essential 集群。
aliases: ['/tidbcloud/restore-deleted-tidb-cluster']
---

# 备份和恢复 TiDB Cloud Starter 或 Essential 数据

本文档介绍如何在 TiDB Cloud Starter 或 TiDB Cloud Essential 集群上备份和恢复你的数据。

> **Tip:**
>
> 如果你想了解如何在 TiDB Cloud Dedicated 集群上备份和恢复数据，请参阅 [Back Up and Restore TiDB Cloud Dedicated Data](/tidb-cloud/backup-and-restore.md)。

## 查看备份页面

1. 在 [**My TiDB**](https://tidbcloud.com/tidbs) 页面，点击目标 TiDB Cloud Starter 或 Essential 实例的名称，进入其概览页面。

    > **Tip:**
    >
    > 如果你属于多个组织，请先使用左上角的下拉框切换到目标组织。

2. 在左侧导航栏，点击 **Data** > **Backup**。

## 自动备份

TiDB Cloud 会自动备份你的数据，使你能够从备份快照中恢复数据，以最大程度减少灾难发生时的数据丢失。

### 了解备份设置

TiDB Cloud Starter 实例和 TiDB Cloud Essential 实例的自动备份设置有所不同，具体如下表所示：

| Backup setting   | TiDB Cloud Starter (free) | TiDB Cloud Starter (with spending limit > 0) | TiDB Cloud Essential |
|------------------|----------------------------|----------------------------|----------------------------|
| Backup Cycle     | Daily                      | Daily                      | Daily                      |
| Backup Retention | 1 day                      | Up to 30 days              | Up to 30 days              |
| Backup Time      | Fixed time                 | Configurable               | Configurable               |

> **Note:**
>
> PostgreSQL 兼容的 {{{ .starter }}} 实例目前在公测期间免费，但其自动备份设置与设置了消费上限大于 0 的 {{{ .starter }}} 实例相同：
>
> - 备份保留时长可配置为 1 到 30 天。
> - 备份时间可配置。

- **Backup Cycle** 表示备份的频率。

- **Backup Retention** 表示备份的保留时长。过期的备份无法恢复。

    - 对于免费的 MySQL 兼容 {{{ .starter }}} 实例，备份保留时长为 1 天。
    - 对于 TiDB Cloud Starter（设置了消费上限 > 0）或 TiDB Cloud Essential 实例，你可以将备份保留时长配置为 1 到 30 天之间的任意值。默认保留时长为 14 天。

- **Backup Time** 表示备份开始调度的时间。请注意，最终的备份时间可能会滞后于配置的备份时间。

    - 对于免费的 MySQL 兼容 {{{ .starter }}} 实例，备份时间为随机固定时间。
    - 对于 TiDB Cloud Starter（设置了消费上限 > 0）或 TiDB Cloud Essential 实例，你可以将备份时间配置为每半小时一次。默认值为随机固定时间。

### 配置备份设置

要为 TiDB Cloud Essential 实例设置备份时间，请执行以下步骤：

1. 进入你的 TiDB Cloud Starter 或 Essential 实例的 [**Backup**](#view-the-backup-page) 页面。

2. 点击 **Backup Setting**。这将打开 **Backup Setting** 窗口，你可以根据需求配置自动备份设置。

3. 在 **Backup Time** 中，为每日备份安排一个开始时间。

4. 点击 **Confirm**。

## 手动备份 {#manual-backups}

对于 TiDB 版本为 `CLOUD.202603.x` 或更高版本的 {{{ .essential }}} 实例，你可以在高风险操作（例如关键数据删除或不可逆的数据库模式变更）之前创建手动备份。

> **注意：**
>
> - 你可以在 TiDB Cloud 控制台中 {{{ .essential }}} 实例的概览页面查看其 TiDB 版本。
> - TiDB 版本为 `v8.5.3` 或更早版本的 {{{ .essential }}} 实例以及 {{{ .starter }}} 不支持手动备份。

### 保留和删除 {#retention-and-deletion}

手动备份会一直保留，直到你显式删除它们。自动备份保留设置不适用于手动备份。如果你删除了一个 {{{ .essential }}} 实例，其手动备份会移至回收站，并一直保留在那里，直到你手动删除它们。回收站中的备份在删除前会持续产生费用。更多信息，请参见 [删除 TiDB Cloud 资源](/tidb-cloud/delete-tidb-cluster.md)。

### 在控制台中创建手动备份 {#create-a-manual-backup-in-the-console}

1. 进入你的 {{{ .essential }}} 实例的 [**Backup**](#view-the-backup-page) 页面。

2. 在右上角，点击 **...**，然后点击 **Manual Backup**。

3. 确认操作。备份会显示在 **Backup List** 中。

4. 等待备份成功完成后，再将其用于[快照恢复](#restore-to-a-new-instance)。

### 删除手动备份 {#delete-a-manual-backup}

1. 进入你的 {{{ .essential }}} 实例的 [**Backup**](#view-the-backup-page) 页面。如果该实例已被删除，请在[回收站](#restore-from-recycle-bin)中找到其备份。

2. 找到你要删除的手动备份，点击其所在行中的 **...**，然后点击 **Delete**。

3. 确认删除。已删除的备份将无法再用于恢复你的数据。

## 恢复

TiDB Cloud 提供恢复功能，帮助你在数据意外丢失或损坏时进行数据恢复。

### 恢复模式

TiDB Cloud 支持对你的 TiDB Cloud Starter 或 Essential 实例进行快照恢复和时间点恢复。

- **Snapshot Restore**：将指定备份快照中的数据恢复到新的 TiDB Cloud Starter 或 Essential 实例。对于 TiDB 版本为 `CLOUD.202603.x` 或更高版本的 {{{ .essential }}} 实例，你可以从自动备份或手动备份进行恢复。

- **Point-in-Time Restore (PREVIEW)**：将你的 TiDB Cloud Essential 实例恢复到指定的时间点。

    - TiDB Cloud Starter 实例：不支持。
    - TiDB Cloud Essential 实例：可以恢复到备份保留期内的任意时间，但不能早于 TiDB Cloud Essential 实例创建时间，也不能晚于当前时间前 1 分钟。

    时间点恢复适用于自动备份，不支持手动备份。

### 恢复目标

TiDB Cloud 支持将数据恢复到新的 TiDB Cloud Starter 或 Essential 实例。

对于运行 TiDB 版本 `CLOUD.202603.x` 或更高版本且托管在 AWS 上的 {{{ .essential }}} 实例，您还可以将备份快照恢复到新的 {{{ .premium }}} 实例。更多信息，请参见[将不同套餐类型的备份恢复到 Premium](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type)。

### 恢复超时

恢复过程通常会在几分钟内完成。如果恢复时间超过 3 小时，系统会自动取消恢复并删除新的 TiDB Cloud Starter 或 Essential 实例，源实例不会受到影响。

如果在恢复被取消后数据损坏且无法恢复，请联系 [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) 获取帮助。

### 恢复到新的 TiDB Cloud Starter 或 Essential 实例 {#restore-to-a-new-instance}

> **Note:**
>
> 源 TiDB Cloud Starter 或 Essential 实例中的用户凭证和权限不会恢复到新的 TiDB Cloud Starter 或 Essential 实例。

要将数据恢复到新的 TiDB Cloud Starter 或 Essential 实例，请执行以下步骤：

1. 进入你的 TiDB Cloud Starter 或 Essential 实例的 [**Backup**](#view-the-backup-page) 页面。

2. 点击 **Restore**。

3. 在 **Restore Mode** 中，你可以选择从特定备份或任意时间点进行恢复。

    <SimpleTab>
    <div label="Snapshot Restore">

    要从选定的备份快照恢复，请执行以下步骤：

    1. 点击 **Snapshot Restore**。
    2. 选择你要恢复的备份快照。要恢复 {{{ .essential }}} 实例的手动备份，请选择已完成的手动备份。

    </div>
    <div label="Point-in-Time Restore">

    要将 TiDB Cloud Essential 实例恢复到特定时间点，请执行以下步骤：

    1. 点击 **Point-in-Time Restore**。
    2. 选择你要恢复到的日期和时间。

    </div>
    </SimpleTab>

4. 输入新实例的名称。
5. 根据需要更新容量。

    - 对于 MySQL 兼容的 {{{ .starter }}} 实例，如果你需要的资源超过[免费额度](/tidb-cloud/select-cluster-tier.md#usage-quota)，请设置每月消费上限。
    - 对于新的 TiDB Cloud Essential 实例，请根据 TiDB 内核版本配置以下容量设置，然后根据需要配置高级设置。

        - 对于运行 CLOUD.202603.x 或更高版本的新 TiDB Cloud Essential 实例，默认选择 **Elastic Mode**，并使用固定的 **Baseline RCU** 2,000 RCUs。如果你需要限制容量，请切换到 **Limited Mode** 并设置最大 RCU；最小计费 RCU 会自动计算。
        - 对于运行较早 TiDB 版本的新 TiDB Cloud Essential 实例，请设置最小 RCU 和最大 RCU。

6. 点击 **Restore** 开始恢复过程。

恢复过程开始后，TiDB Cloud Starter 或 Essential 实例状态会变为 **Restoring**。在恢复完成且状态变为 **Available** 之前，TiDB Cloud Starter 或 Essential 实例将保持不可用。

### 从回收站恢复

> **注意：**
>
> {{{ .starter }}} 不支持从回收站恢复。

要从回收站恢复已删除的 {{{ .essential }}} 实例，请执行以下步骤：

1. 在 [TiDB Cloud 控制台](https://tidbcloud.com) 中，导航到你的组织的 [**My TiDB**](https://tidbcloud.com/tidbs) 页面，点击右上角的 **...**，然后点击 **Recycle Bin**。

    > **提示：**
    >
    > 如果你属于多个组织，请先使用左上角的下拉框切换到目标组织。

2. 在 **Recycle Bin** 页面上，点击 **Essential** 页签，进入 {{{ .essential }}} 实例的回收站。

3. 找到你要恢复的 {{{ .essential }}} 实例，然后点击 **>** 按钮以展开该实例的可用备份。对于 TiDB 版本为 `CLOUD.202603.x` 或更高版本的实例，此列表可能包含手动备份。手动备份会一直可用，直到你显式删除它们。

    > **注意：**
    >
    > 如果某个 {{{ .essential }}} 实例**没有备份**，则已删除的实例不会显示在回收站中。

4. 在所需备份所在的行中，点击 **...**，然后选择 **Restore**。

5. 在 **Restore** 页面上，按照[恢复到新实例](#restore-to-a-new-instance)中的相同步骤，将备份恢复到新实例。

<CustomContent plan="essential">

### 从不同套餐类型恢复备份 {#restore-backups-from-a-different-plan-type}

你可以使用 **Cross Plan Restore** 功能，将托管在 AWS 上的活动或已删除 {{{ .dedicated }}} 集群中的备份快照恢复到一个新的 {{{ .essential }}} 实例。新实例必须与该备份使用相同的云服务提供商和 Region。

1. 在 [**My TiDB**](https://tidbcloud.com/tidbs) 页面，点击右上角的 **...**，然后点击 **Cross Plan Restore**。

2. 在 **Select Backup** 步骤中，配置以下字段，然后点击 **Next**：

    - **Plan**：选择 **Dedicated**。
    - **Status**：对于现有集群，选择 **Active (From My TiDB)**；对于已删除的集群，选择 **Deleted (From Recycle Bin)**。
    - **Cloud Provider**：该字段固定为 **AWS**。
    - **Project**：选择包含源集群的项目。如果源备份来自 Recycle Bin 中已删除的 {{{ .dedicated }}} 集群，则此字段为可选，仅用于根据所选项目筛选集群。
    - **Cluster Name**：选择源集群。
    - **Backup Snapshot**：选择要恢复的快照。

3. 查看 **Backup Information**，然后配置 **Restore to New Instance**：

    - **Plan**：选择 **Essential**。
    - **Project** 和 **Instance Name**：根据需要选择目标项目，并为新实例输入名称。如果你的角色是 `Organization Owner`，则选择项目是可选的。如果你的角色是 `Project Owner`，则必须选择你拥有的项目。
    - **Cloud Provider** 和 **Region**：这些字段继承自备份，无法更改。
    - 根据需要配置容量、加密和高可用。更多信息，请参见[创建 TiDB Cloud Starter 或 Essential 实例](/tidb-cloud/create-tidb-cluster-serverless.md)。

    > **Note:**
    >
    > 如果所选备份所在的 Region 不支持 {{{ .essential }}}，则无法继续执行恢复。请联系 [TiDB Cloud 支持](/tidb-cloud/tidb-cloud-support.md) 以在该 Region 启用 {{{ .essential }}}，或点击 **Previous** 并选择其他备份。

4. 查看预估月费和配置信息，然后点击 **Restore**，开始将备份恢复到新实例。

> **Note:**
>
> 你还可以将运行 TiDB 版本 `CLOUD.202603.x` 或更高版本且托管在 AWS 上的 {{{ .essential }}} 实例中的备份快照恢复到一个新的 {{{ .premium }}} 实例。更多信息，请参见 [从不同套餐类型恢复备份到 Premium](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type)。

</CustomContent>

## 限制

- 如果启用了 TiFlash 副本，恢复后的一段时间内 TiFlash 将不可用，因为数据需要在 TiFlash 中重建。
- TiDB Cloud Starter 实例不支持手动备份。对于 TiDB Cloud Essential 实例，手动备份要求 TiDB 版本为 `CLOUD.202603.x` 或更高版本。
- 手动备份不支持时间点恢复或部分备份，例如表级别或数据库级别备份。每次恢复都会创建一个新实例；不支持将手动备份恢复到现有实例。
- 默认情况下，数据量超过 1 TiB 的 TiDB Cloud Starter 或 TiDB Cloud Essential 实例不支持恢复到新实例。如需处理更大数据集，请联系 [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) 获取帮助。
