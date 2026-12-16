---
title: TiDB Cloud Filesystem 事件
summary: 了解如何查看 TiDB Cloud Filesystem 事件、筛选事件历史记录，以及识别支持的事件类型和保留策略。
---

# TiDB Cloud Filesystem 事件

TiDB Cloud Filesystem 会为每个文件系统记录历史事件。*事件*用于记录文件系统管理操作，例如修改使用限制或生成访问 Token。你可以使用 **Events** 页面查看发生了什么、发生时间以及由谁触发。

## 查看 Events 页面 {#view-the-events-page}

如需查看某个文件系统的事件，请执行以下步骤：

1. 在 [**File Systems**](https://tidbcloud.com/filesystems) 页面中，选择云服务提供商和 region，然后点击目标文件系统的名称进入其概览页面。

    > **Tip:**
    >
    > 如果你属于多个组织，请先切换到目标组织。

2. 在左侧导航栏中，点击 **Events**。

该页面默认显示最近 2 天内的事件。你可以根据需要筛选事件。

## 已记录的事件 {#logged-events}

TiDB Cloud Filesystem 会记录以下类型的事件：

| 事件类型 | 说明 |
| :--- | :--- |
| CreateFilesystem | 创建文件系统 |
| DeleteFilesystem | 删除文件系统 |
| UpdateFilesystem | 修改文件系统元信息，例如名称或标签 |
| UpdateFilesystemQuota | 修改文件系统使用限制 |
| UpdateFilesystemProject | 修改文件系统的项目标签 |
| UpdateFilesystemExtractConfig | 修改内容提取配置 |
| UpdateFilesystemEmbeddingConfig | 修改向量嵌入配置 |
| UpdateFilesystemObjectNamespace | 设置或更改文件系统使用的对象命名空间 |
| DeleteFilesystemObjectNamespace | 从文件系统中移除对象命名空间绑定 |
| GenerateFilesystemToken | 生成文件系统 Token |
| RevokeFilesystemToken | 回收文件系统 Token |
| ActivateFilesystemToken | 激活文件系统 Token |
| DeactivateFilesystemToken | 停用文件系统 Token |

> **Note:**
>
> 读操作以及在操作开始前就被拒绝的请求不会被记录。
>
> 对于 Token 事件，请注意以下事项：
>
> - 创建文件系统时签发的初始 Token 不会单独生成 `GenerateFilesystemToken` 事件。
> - Token 刷新不会被记录。
> - 打开 **Files** 页面时，系统可能会自动生成一个只读 Token 用于浏览文件。即使你没有手动创建 Token，此操作也会以你的名义显示为一个 `GenerateFilesystemToken` 事件。

## 事件详情 {#event-details}

对于每个事件，系统会记录以下信息：

- **Event Type**：变更的类型。
- **Status**：操作状态，包括 **Started**、**Succeeded**、**Failed**、**Cancelled** 或 **Skipped**。

    一个操作最初会显示为 **Started**。当操作完成后，会有单独一行显示最终状态：**Succeeded**、**Failed**、**Cancelled** 或 **Skipped**（Skipped 表示该操作未产生任何变更，例如请求重复提交了当前配置）。这两行描述的是同一个操作。如果你只看到 **Started**，说明最终状态尚未记录。

- **Message**：变更摘要。将鼠标悬停在被截断的消息上可查看完整文本。
- **Time**：记录该事件的时间。
- **Triggered by**：触发该事件的主体，可通过用户邮箱地址、API key 标识符或调用方类型（如 `workspace_token`）来标识。由后台作业完成的事件会显示为 `system`。

## 事件保留策略 {#event-retention-policy}

现有文件系统的事件数据会保留 90 天。删除文件系统后，你将无法再在控制台中查看其 **Events** 页面。