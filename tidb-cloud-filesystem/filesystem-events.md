---
title: TiDB Cloud Filesystem 事件
summary: 了解如何查看 TiDB Cloud Filesystem 事件、筛选事件历史记录，以及识别支持的事件类型和保留策略。
---

# TiDB Cloud Filesystem 事件

TiDB Cloud Filesystem 会为每个文件系统记录历史事件。*事件*用于记录文件系统管理操作（例如修改使用限制或生成访问 Token），以及该操作发生的时间和触发者。

## 查看事件 {#view-events}

你可以使用 TiDB Cloud 控制台或 TiDB Cloud CLI 查看这些事件。

<SimpleTab groupId="console-cli">

<div label="Console" value="console">

如需查看某个文件系统的事件，请执行以下步骤：

1. 在 [**File Systems**](https://tidbcloud.com/filesystems) 页面中，选择云服务提供商和区域，然后点击目标文件系统的名称进入其概览页面。

    > **Tip:**
    >
    > 如果你属于多个组织，请先切换到目标组织。

2. 在左侧导航栏中，点击 **Events**。

该页面默认显示最近 2 天内的事件。你可以按类型、状态、触发者和时间范围筛选事件。

如需指定自定义时间范围，请执行以下操作：

1. 打开时间范围菜单，该菜单默认显示 **Past 2 days**，然后选择 **Custom**。
2. 设置 **Start** 和 **End** 日期与时间。查看菜单底部显示的时区信息。
3. 点击 **Apply** 以查看该时间范围内的事件。

</div>

<div label="CLI" value="cli">

开始之前，请先[安装 TiDB Cloud CLI](/tidb-cloud-filesystem/filesystem-quick-start.md#step-1-install-tidb-cloud-cli)并[使用 TiDB Cloud API 密钥完成配置](/tidb-cloud-filesystem/filesystem-quick-start.md#step-2-configure-tidb-cloud-cli)。查看事件需要 API 密钥；文件系统 Token 不授予事件历史记录的访问权限。

列出你的文件系统的最近事件。将 `<file-system-id>` 替换为其 ID。如果你不知道该 ID，请运行 `ti fs list-file-systems` 进行查找。

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --output text
```

> **Note:**
>
> 如果你的文件系统所在 Region 与为 CLI 配置的 Region 不同，请为 `ti fs list-file-systems` 和 `ti fs list-file-system-events` 显式指定 `--region "<region-code>"`。

默认情况下，`ti fs list-file-system-events` 命令最多返回 50 条事件，按时间从新到旧排序。每一行都会显示事件发生时间、其类型和状态、触发者以及变更摘要。

即使你已设置 `TI_FS_FILE_SYSTEM_ID`，也始终要在此命令中包含 `--file-system-id`。

如需排查失败的操作，请添加 `--status failed`：

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --status failed \
  --output text
```

你还可以通过添加筛选条件进一步缩小结果范围：

- 如需显示特定类型的操作，请使用 `--type`，并在 [已记录的事件](#logged-events) 中列出的类型前加上 `Event` 前缀。例如，`--type EventGenerateFilesystemToken` 会显示 Token 生成事件。
- 如需显示由特定用户触发的事件，请使用 `--author "user@example.com"` 精确匹配记录的邮箱地址，或使用 `--author-contains "example.com"` 在不区分大小写的情况下匹配其中一部分。

如需获取所有匹配事件而不只是第一页，请在命令中添加 `--all`。

如需查看特定时间范围内的事件，请使用 `--start-time` 和 `--end-time`。例如：

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --start-time "2026-12-01T00:00:00Z" \
  --end-time "2026-12-02T00:00:00Z" \
  --all \
  --output text
```

请按示例中的格式指定日期和时间：`T` 用于分隔日期和时间，`Z` 表示 UTC。如需使用其他时区，请将 `Z` 替换为对应的偏移。例如，`2026-12-01T08:00:00+08:00` 与 `2026-12-01T00:00:00Z` 表示同一时间。

单独使用 `--start-time` 可查看某个特定时间或之后的事件，单独使用 `--end-time` 可查看某个特定时间或之前的事件。同时指定两者时，开始时间不得晚于结束时间。

有关筛选条件、页面大小选项和手动分页说明的完整列表，请参见 [`list-file-system-events` reference](/ai/ti/reference/ti-fs-list-file-system-events.md)。

</div>

</SimpleTab>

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
