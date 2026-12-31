---
title: 2026 年 TiDB Cloud 发布说明
summary: 了解 2026 年 TiDB Cloud 的发布说明。
aliases: ['/zh/tidbcloud/supported-tidb-versions','/zh/tidbcloud/release-notes','/zh/ai/vector-search-changelogs/']
---

# 2026 年 TiDB Cloud 发布说明

本页面列出了 [TiDB Cloud](https://www.pingcap.com/tidb-cloud/) 在 2026 年的发布说明。

## 2026 年 12 月 29 日 {#december-29-2026}

**常规变更**

- **TiDB Cloud Premium**

    - 现在，你可以在 TiDB Cloud Premium 中按需启用 TiFlash，并根据分析型工作负载的需求选择 TiFlash 计算容量。

        - **启用并配置 TiFlash**：对于新的 TiDB Cloud Premium 实例，TiFlash 默认处于禁用状态。在创建或更新 TiDB Cloud Premium 实例时，你可以启用 **TiFlash (Columnar) Storage** 并以容量单位（CU）指定其计算容量。在移除所有 TiFlash 副本后，你还可以在控制台中禁用 TiFlash。
        - **按所配置的容量付费**：当你为 TiFlash 配置固定计算容量（CU）时，系统将根据配置的容量及其持续时间，按容量单位小时（CU-hours）计费。这使 TiFlash 的计算成本更具可预测性。如果你的现有实例正在使用 Elastic（RCU 计费）且符合条件，就可以继续使用 Elastic。切换到固定计算容量后，你将无法再切换回 Elastic（RCU 计费）。行存储 RCU 计费和列式存储费用保持不变。
        - **未来的数据同步费用**：在未来的版本中，系统将根据同步到 TiFlash 的**可计费数据量**单独收费，涵盖首次创建副本和后续数据变更。这些费用将适用于基于 CU 和基于 RCU 的 TiFlash 配置，符合豁免条件的部分除外。价格和生效日期将在开始计费前公布。

      更多信息，请参见 [在 TiDB Cloud Premium 中管理 TiFlash 容量](https://docs.pingcap.com/tidbcloud/manage-tiflash-capacity/?plan=premium)。

## 2026 年 12 月 15 日 {#december-15-2026}

**常规变更**

- **TiDB Cloud Essential 和 Premium**

    - 通过自动表映射简化 Amazon Aurora 和 RDS 快照导入。

        当你从 Amazon S3 导入 Amazon Aurora MySQL 或 Amazon RDS for MySQL 快照文件时，TiDB Cloud 会识别源文件夹布局，并自动生成源表到目标表的映射。你可以在开始导入前查看这些映射。

        此功能适用于所有 {{{ .premium }}} 实例，以及运行 TiDB `CLOUD.202603.x` 或更高版本的 {{{ .essential }}} 实例。

        更多信息，参见 [将快照文件从云存储导入到 TiDB Cloud Essential 或 TiDB Cloud Premium](https://docs.pingcap.com/tidbcloud/import-snapshot-files-tidb-x/?plan=premium)。

- **TiDB Cloud Filesystem**

    - 支持跟踪 TiDB Cloud Filesystem 事件和访问。

        - [TiDB Cloud 控制台](https://tidbcloud.com/) 现在为每个 Filesystem 提供 **Events** 页面，你可以在其中查看已执行的文件系统管理操作，包括其状态、发生时间以及触发者。
        - [TiDB Cloud CLI v0.2.13](https://github.com/tidbcloud/ti-cli/releases) 现已支持 [`ti fs list-file-system-events`](https://docs.pingcap.com/ai/ti-fs-list-file-system-events/) 命令，你可以使用该命令查看已记录的文件系统管理操作，并按事件类型、状态和作者进行筛选。

      此外，[控制台审计日志](https://docs.pingcap.com/tidbcloud-filesystem/tidb-cloud-console-auditing/) 还会记录文件系统控制面访问，以及用户访问 **Files** 页面时自动生成托管只读文件系统 Token 的操作。

      更多信息，参见 [TiDB Cloud Filesystem 事件](https://docs.pingcap.com/tidbcloud-filesystem/filesystem-events/)。

**API 变更**

- 从 2026 年 12 月 15 日起，TiDB Cloud 不再支持 TiDB Cloud API v1beta 中已弃用的导入端点。

    此变更仅影响 v1beta 导入端点。TiDB Cloud API 的所有其他功能均不受影响。

    如需通过 TiDB Cloud API 导入数据，请改用 [TiDB Cloud API v1beta1](https://docs.pingcap.com/api/tidb-cloud-api-v1beta1/) 中的导入端点。

## 2026 年 12 月 8 日 {#december-8-2026}

**常规变更**

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated 现已支持使用 Google Cloud KMS 的客户管理加密密钥（CMEK）。

        组织所有者可以在 **Organization Settings** > **CMEK** 下为启用了 CMEK 的 Dedicated 项目配置 Google Cloud KMS 密钥。在该项目中创建集群时，TiDB Cloud 会自动使用为所选 Google Cloud Region 配置的密钥来加密集群的节点磁盘和备份数据。

        该密钥必须与集群位于同一 Region，并且 CMEK 配置在创建后无法更改或删除。

        更多信息，请参见 [使用 Google Cloud 上的客户管理加密密钥进行静态加密](/tidb-cloud/tidb-cloud-encrypt-cmek-gcp.md)。

## 2026 年 12 月 1 日 {#december-1-2026}

**常规变更**

- **TiDB Cloud Essential 和 Premium**

    - 支持将 Essential 备份恢复到 Premium 实例。

        你现在可以使用 **Cross Plan Restore** 将活动或已删除的 TiDB Cloud Essential 实例中的备份快照恢复到新的 TiDB Cloud Premium 实例，从而更轻松地将工作负载从 Essential 迁移到 Premium，或在 Premium 中恢复数据。此功能支持托管在 AWS 上且运行 TiDB 版本 `CLOUD.202603.x` 或更高版本的 Essential 实例。

        更多信息，请参见[从不同套餐类型恢复备份](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type)。

- **控制台变更**

    - TiDB Cloud 现已支持针对密码登录强制实施组织级别的多因素认证（MFA）。

        组织所有者可以在 **Organization Settings** > **Authentication** 中启用此设置，以要求使用密码登录的成员在访问 TiDB Cloud 控制台中的组织之前设置个人 MFA 或完成 MFA 验证。

        更多信息，请参见[在组织级别强制实施多因素认证](https://docs.pingcap.com/tidbcloud/tidb-cloud-password-authentication/#enforce-multi-factor-authentication-for-an-organization)。

## 2026 年 11 月 24 日 {#november-24-2026}

**常规变更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium 在 AWS 和阿里云上引入了 Customer-Managed Encryption Keys (CMEK) 的组织级管理。此外，控制台中的 **Dual-Layer Data Encryption** 选项现已更名为 **Enhanced Data Encryption**。

        - 你可以在 **Organization Settings** > **CMEK** 下注册并授予权限一次 CMEK，然后在相同云服务提供商和 Region 中将该 CMEK 复用于 **Enhanced Data Encryption**。
        - 你可以在创建 TiDB Cloud Premium 实例时启用 **Enhanced Data Encryption**，也可以在现有 TiDB Cloud Premium 实例上启用该功能。

      恢复受 CMEK 保护的 Premium 备份时，TiDB Cloud 会自动匹配原始密钥，该密钥必须已在原始云服务提供商和 Region 中注册且可用。TiDB Cloud 还会阻止你在某个密钥仍被实例、备份快照或进行中的恢复所需时将其移除。

      更多信息，请参见 [Enhanced Data Encryption](https://docs.pingcap.com/tidbcloud/enhanced-data-encryption-premium/?plan=premium)。

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated 支持按单次导入跳过导入前兼容性检查。

        - 对于每次导入，你都可以在导入页面启用 **Ignore compatibility checks** 选项，以跳过 CDC 和 Point-in-time Restore (PITR) 兼容性检查，而无需向 TiDB Cloud Support 请求集群级变通方案。
        - **Ignore compatibility checks** 选项默认禁用，并且仅适用于启用该选项的那次导入。

      更多信息，请参见以下导入文档：

        - [将云存储中的示例数据（SQL 文件）导入到 TiDB Cloud Dedicated](https://docs.pingcap.com/tidbcloud/import-sample-data/)
        - [将云存储中的 CSV 文件导入到 TiDB Cloud Dedicated](https://docs.pingcap.com/tidbcloud/import-csv-files/)
        - [将云存储中的 Apache Parquet 文件导入到 TiDB Cloud Dedicated](https://docs.pingcap.com/tidbcloud/import-parquet-files/)

**控制台变更**

- TiDB Cloud 现通过统一入口和简化的两步工作流，优化了 Cross-Plan Restore 体验。

    你可以轻松地将托管在 AWS 上的活动或已删除的 TiDB Cloud Dedicated 集群中的备份恢复到新的 TiDB Cloud Essential 或 Premium 实例。选择一个备份，配置目标实例的容量、加密和高可用，并在恢复前查看预估的每月价格。

    更多信息，请参见以下文档：

    - [将不同计划类型的备份恢复到新的 TiDB Cloud Essential 实例](https://docs.pingcap.com/tidbcloud/backup-and-restore-serverless/?plan=essential#restore-backups-from-a-different-plan-type)
    - [将不同计划类型的备份恢复到新的 TiDB Cloud Premium 实例](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type)

## 2026 年 11 月 10 日 {#november-10-2026}

**控制台变更**

- TiDB Cloud 现已支持为 API 密钥配置 IP 允许列表。组织所有者可以在 TiDB Cloud 控制台中为每个 API 密钥指定允许的 IPv4 地址或 CIDR 范围。配置允许列表后，该 API 密钥只能从指定的 IP 地址发送控制面 API 请求，从而降低未经授权使用的风险。

    更多信息，请参阅 [API key management](https://docs.pingcap.com/tidbcloud/api/v1beta2/#section/Authentication/API-key-management)。

## 2026 年 11 月 6 日 {#november-6-2026}

**API 变更**

- **TiDB Cloud Essential**

    - [TiDB Cloud API v1beta2](https://docs.pingcap.com/tidbcloud/api/v1beta2/) 现已支持管理运行 TiDB 版本 `CLOUD.202603.x` 或更高版本的 TiDB Cloud Essential 实例。

        对于运行 TiDB v8.5.3 或更早版本的 TiDB Cloud Essential 实例，请改用 [v1beta1 API](https://docs.pingcap.com/tidbcloud/api/v1beta1/serverless/)。

## 2026 年 10 月 27 日 {#october-27-2026}

**常规变更**

- **TiDB Cloud Starter**

    - 扩展了 [TiDB Cloud Starter](https://docs.pingcap.com/tidbcloud/select-cluster-tier/?plan=starter#starter) 的全文搜索功能。

        以前，一张表只能有一个 `MULTILINGUAL` 或 `STANDARD` 全文索引。每个索引仅支持一个计分列，且不支持过滤条件下推。

        现在，你可以：

        - **将元信息过滤条件下推到全文索引扫描中。** 向索引添加过滤列，以便在选择排名最高的结果之前应用过滤条件。`exact` 属性支持 `=` 和 `IN`。`path_hierarchy` 属性支持以路径分隔符结尾的 `LIKE` 前缀过滤，例如 `path LIKE '/src/%'`。
        - **使用 `NGRAM` 解析器匹配前缀和子字符串。** 例如，使用 `WITH PARSER NGRAM(min_gram=3, max_gram=3)` 定义的索引可让对 `handle` 的搜索匹配 `HandleRequest`、`RequestHandler` 和 `handle_error`。
        - **使用单个全文索引搜索多个列。** `FTS_MATCH_WORD('query', col1, col2)` 可匹配任一指定列与查询匹配的行，并合并它们的 BM25 分数。
        - **在查询时为每个计分列选择解析器。** 在一个全文索引中为某列定义多个解析器，然后在查询中该列后面通过名称指定解析器，例如 `FTS_MATCH_WORD('handle', content_text WITH PARSER ngram)`。在多列查询中，一个索引必须提供所有请求的列和解析器组合。
        - **在同一张表上创建多个全文索引。** 同一列可以在不同索引中使用不同的解析器。使用 `USE_INDEX` 优化器提示选择索引，或使用 `IGNORE_INDEX` 排除某个索引。

      更多信息，请参见 [使用 SQL 进行全文搜索](/ai/guides/vector-search-full-text-search-sql.md)。

- **TiDB Cloud Essential**

    - TiDB Cloud Essential 现已在 `Tokyo (ap-northeast-1)` 支持 **Regional High Availability**（公测中），并将逐步扩展到更多 Region。

        在受支持的 Region 中创建新的 TiDB Cloud Essential 实例时，你可以在 **Zonal**（单可用区）和 **Regional**（多可用区）高可用之间进行选择。

        Regional High Availability 可增强对可用区故障的弹性。对于 TiDB Cloud Essential，新的 Regional RCU 价格现已高于之前的价格，而 Zonal RCU 定价保持不变。新的 Regional 价格生效时间如下：

        - 对于在 2026 年 10 月 26 日之前创建且启用了 Regional High Availability 的 TiDB Cloud Essential 实例，新价格将于 2027 年 1 月生效。
        - 对于在 2026 年 10 月 26 日及之后创建的 TiDB Cloud Essential 实例，新价格在创建时立即生效。

      有关 RCU 定价的详细信息，请参见 [TiDB Cloud Essential Pricing Details](https://www.pingcap.com/tidb-cloud-essential-pricing-details/)。

## 2026 年 10 月 20 日 {#october-20-2026}

**常规变更**

- **TiDB Cloud Starter**

    - [SQL Editor](https://docs.pingcap.com/tidbcloud/explore-data-with-sql-editor/?plan=starter&compatibility=mysql) 和 [Data Service](https://docs.pingcap.com/tidbcloud/data-service-overview/?plan=starter&compatibility=mysql) 不再支持 Chat2Query。

        从 2026 年 10 月 20 日起，TiDB Cloud 不再在 SQL Editor 和 Data Service 中提供 Chat2Query 功能。此变更仅影响 Chat2Query 和 Chat2Query API。SQL Editor 和 Data Service 中的所有其他功能仍然可用。

- **TiDB Cloud Essential and Premium**

    - TiDB Cloud Essential and Premium 支持 [New Relic](https://newrelic.com/) 指标集成（公测中）。

        你可以将 TiDB Cloud Essential 或 Premium 实例中的关键性能指标发送到 New Relic，并在现有的 New Relic 仪表板上进行监控。

        更多信息，请参阅以下文档：

        - [将 TiDB Cloud Essential 与 New Relic 集成（PREVIEW）](https://docs.pingcap.com/tidbcloud/monitor-new-relic-integration-for-tidb-x/?plan=essential)
        - [将 TiDB Cloud Premium 与 New Relic 集成（PREVIEW）](https://docs.pingcap.com/tidbcloud/monitor-new-relic-integration-for-tidb-x/?plan=premium)

- **TiDB Cloud Dedicated**

    - 新创建的 TiDB Cloud Dedicated 集群现在默认禁用公共端点。现有集群将保留其当前的公共端点设置。

        在通过公共互联网连接到新创建的集群之前，请先在 [TiDB Cloud 控制台](https://tidbcloud.com/) 的 **Settings > Networking** 下启用 **Public Endpoint**，然后将你的客户端 IP 地址添加到 IP 访问列表中。

        更多信息，请参阅 [通过公共连接连接到 TiDB Cloud Dedicated](https://docs.pingcap.com/tidbcloud/connect-via-standard-connection/)。

- **TiDB Cloud BYOC**

    - TiDB Cloud BYOC 支持 vCPU 限制告警，帮助你更好地监控资源使用情况并控制云成本。

        当已配置的 vCPU 使用量接近所配置的区域限制，或者由于已达到该限制而导致扩容操作被阻止时，TiDB Cloud BYOC 现在会通知你。

        这些告警可为你清晰地说明可用的扩展容量以及建议采取的操作。

        更多信息，请参阅 [TiDB Cloud 内置告警](https://docs.pingcap.com/tidbcloud/monitor-built-in-alerting/?plan=byoc)。

## 2026 年 10 月 15 日 {#october-15-2026}

**常规变更**

- **TiDB Cloud Starter**

    - 兼容 PostgreSQL 的 TiDB Cloud Starter 现已在 AWS 上进入公测。

      创建 TiDB Cloud Starter 实例时，你现在可以根据应用需求和技术栈，在 MySQL 兼容和 PostgreSQL 兼容之间进行选择。

      兼容 PostgreSQL 的 TiDB Cloud Starter 实例支持核心实例管理操作，包括连接、监控、备份和恢复。它还支持兼容 pgvector 的向量搜索和部分 PostgreSQL 扩展，使你能够使用熟悉的 PostgreSQL 生态工具和功能构建各种应用。

      目前，兼容 PostgreSQL 的 TiDB Cloud Starter 公测版仅适用于开发和评估，不建议用于生产负载。

      如需开始使用，请参见[兼容 PostgreSQL 的 TiDB Cloud Starter 文档](https://docs.pingcap.com/tidbcloud/starter/?plan=starter&compatibility=postgresql)。

- **TiDB Cloud BYOC**

    - TiDB Cloud BYOC 现已在 AWS 上进入公测。

        由 TiDB X 内核驱动，[TiDB Cloud BYOC](https://docs.pingcap.com/tidbcloud/architecture-concepts/?plan=byoc#tidb-cloud-byoc)专为关键任务和 AI 负载而设计，这些负载需要一个可扩展、可靠的数据库平台，同时将数据面保留在你自己的云环境中。

        TiDB Cloud BYOC 将客户自主管理基础设施的灵活性与托管式 TiDB Cloud 服务的运维简便性结合在一起。

        由于数据面直接运行在你的 AWS 账户和 VPC 中，你的组织能够对云环境保留更强的控制力，确保严格的数据隔离和无缝的安全集成。同时，PingCAP 管理控制面。这使你能够受益于 TiDB 的分布式 SQL 能力、扩展性和兼容性，而无需自行承担管理整个平台的全部运维负担。

        由于 TiDB Cloud BYOC 部署在你的 AWS 账户中，接入过程需要与 TiDB Cloud 团队协作。如需开始 BYOC 接入，请[联系销售](https://www.pingcap.com/contact-us/)。

        更多信息，请参见 [TiDB Cloud BYOC 文档](https://docs.pingcap.com/tidbcloud/byoc/?plan=byoc)。

- **TiDB Cloud Filesystem**

    - TiDB Cloud Filesystem 现已进入公测。

        TiDB Cloud Filesystem 是专为 AI 编码代理设计的分布式文件系统。它构建于与已在生产环境中为数百万 AI 代理提供支持的 TiDB Cloud Starter 相同的基础设施之上，可在沙箱生命周期内提供具备 Git 感知能力的持久化工作区，并具备始终在线的可用性和无缝扩展性。

        如需开始使用，请参见 [TiDB Cloud Filesystem 文档](https://docs.pingcap.com/tidbcloud-filesystem/).

## 2026 年 10 月 13 日 {#october-13-2026}

**常规变更**

- **TiDB Cloud Essential**

    - TiDB Cloud Essential 现在允许你在不设置 Max RCU 的情况下创建实例或修改其容量。此功能适用于运行 TiDB 版本 `CLOUD.202603.x` 或更高版本的 TiDB Cloud Essential 实例。

        - 创建新的 TiDB Cloud Essential 实例时，**Elastic Mode** 是默认模式。在此模式下，TiDB Cloud 会根据你的工作负载自动分配后端资源。对于持续需要超过 100,000 RCU 的工作负载，建议升级到 TiDB Cloud Premium，以避免潜在的性能瓶颈。
        - 如果你需要设置最大容量限制，可以切换到 **Limited Mode**。

      已配置 Max RCU 的现有 TiDB Cloud Essential 实例将继续运行，无需任何配置更改。你可以保留当前值，或将其清除以切换到 **Elastic Mode**。

      更多信息，请参见 [创建 TiDB Cloud Essential 实例](https://docs.pingcap.com/tidbcloud/create-tidb-cluster-serverless/?plan=essential)。

    - TiDB Cloud Essential 现在支持手动备份。这些手动备份会一直保留，直到你显式删除它们。

      此功能适用于运行 TiDB 版本 `CLOUD.202603.x` 或更高版本的 TiDB Cloud Essential 实例。

      如需创建手动备份，请参见[手动备份](https://docs.pingcap.com/tidbcloud/backup-and-restore-serverless/?plan=essential#manual-backups)。

- **TiDB Cloud Premium**

    - TiDB Cloud Premium 现在允许你在不设置 Max RCU 的情况下创建实例或修改其容量。

        - 创建新的 TiDB Cloud Premium 实例时，**Elastic Mode** 是默认模式：TiDB Cloud 会根据你的工作负载自动分配后端资源。在 Elastic Mode 下，你可以设置 Baseline RCU 以指定最小预配容量和最小计费容量。支持 RCU 消耗告警，你还可以设置自定义阈值，以便在容量扩展时监控使用情况。
        - 如果你需要设置最大容量限制，仍然可以使用 **Limited Mode**。

      已配置 Max RCU 的现有 TiDB Cloud Premium 实例将继续运行，无需任何配置更改。你可以保留当前值，或将其清除以切换到 **Elastic Mode**。

      更多信息，请参见 [创建 TiDB Cloud Premium 实例](https://docs.pingcap.com/tidbcloud/create-tidb-instance-premium/?plan=premium)。

## 2026 年 9 月 29 日 {#september-29-2026}

**常规变更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium 新增查询延时计数阈值告警。

        TiDB Cloud Premium 现提供三条内置告警规则：当一分钟内超过 20 条 SQL 语句的延时超过 256 ms、512 ms 或 4096 ms 的阈值时，会向你发送通知。这些告警可帮助你检测慢 SQL 语句数量异常增多的时段。

        更多信息，请参见 [TiDB Cloud 内置告警](https://docs.pingcap.com/tidbcloud/built-in-monitoring-premium/?plan=premium)。

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated 支持跨 Region 的 AWS PrivateLink 连接。

        借助此功能，你可以在一个 Region 中创建 AWS 接口端点，并将其私有连接到另一个 Region 中的 TiDB Cloud Dedicated 集群。跨 Region 连接使用相同的连接字符串。

        目前，此功能可按请求提供。每增加一个 Region，都会收取跨 Region PrivateLink 服务费用；移除 Region 不会影响现有连接。如需申请此功能，请联系 [TiDB Cloud 支持](/tidb-cloud/tidb-cloud-support.md)。

        更多信息，请参见 [通过 AWS PrivateLink 连接到 TiDB Cloud Dedicated 集群](https://docs.pingcap.com/tidbcloud/set-up-private-endpoint-connections/).

## 2026 年 9 月 22 日 {#september-22-2026}

**常规变更**

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 现已支持通过 AWS PrivateLink 进行入站 IPv6 连接，因此你可以通过 IPv4 或 IPv6 连接到集群。

        目前，此功能仅按需提供。要访问 IPv6 连接，请联系 [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) 提出请求，然后创建一个双栈 AWS 接口端点。

        更多信息，请参见[通过私有端点使用 IPv6 连接](https://docs.pingcap.com/tidbcloud/set-up-private-endpoint-connections#use-ipv6-connectivity-over-a-private-endpoint)。

## 2026 年 9 月 15 日 {#september-15-2026}

**常规变更**

- TiDB Cloud CLI

  [TiDB Cloud CLI (`ti`)](https://github.com/tidbcloud/ti-cli) 现已进入公开预览版，可用于管理 [TiDB Cloud Starter](https://docs.pingcap.com/tidbcloud/select-cluster-tier/?plan=starter#starter) 实例和 TiDB Cloud Filesystem 中的文件系统。TiDB Cloud Filesystem 是一种无服务器分布式文件系统，专为 AI 代理和自动化工作负载而设计。

  你可以直接使用 `ti`，也可以让脚本、CI 作业和 AI 代理运行它，以自动化 TiDB Cloud 工作流。借助 `ti`，你可以创建和管理 TiDB Cloud Starter 实例、执行 SQL 语句，以及通过文件命令或支持的挂载创建和访问持久化的文件系统工作区。默认 JSON 输出、JMESPath 输出查询，以及在适用命令上支持 `--wait` 和 `--dry-run`，可简化自动化流程。

  更多信息，请参见 [开始使用 TiDB Cloud CLI](/ai/ti/ti-quick-start.md) 和 [TiDB Cloud CLI (`ti`) 概览](/ai/ti/ti-overview.md)。

## 2026 年 9 月 8 日 {#september-8-2026}

**控制台变更**

- **TiDB Cloud Essential**

    - 对于 [2026 年 6 月 30 日](#june-30-2026)发布的包含增强功能的 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 实例，TiDB Cloud 控制台现在会在实例概览页面中显示其 TiDB 版本为 `CLOUD.202603.x`。

        有关这些增强功能的更多信息，请参阅 [2026 年 6 月 30 日发布说明](#june-30-2026)。

**API 变更**

- **TiDB Cloud Premium**

    - 为 [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) 引入 changefeed API 端点，以提供对变更数据捕获（CDC）changefeed 的编程管理。

        你可以使用这些端点创建、列出、获取、删除、暂停、恢复和扩展 changefeed，以便将实时数据复制到下游系统，包括 Apache Kafka、MySQL、Amazon S3 和 Alibaba Cloud OSS。

        更多信息，请参阅 [Changefeed API v1beta2 Reference](https://docs.pingcap.com/tidbcloud/api/v1beta2/#tag/Changefeed)。

## 2026 年 9 月 1 日 {#september-1-2026}

**常规变更**

- **TiDB Cloud Essential**

    - TiDB Cloud Essential 现已支持你临时授予 TiDB Cloud Support 访问 Plan Replayer 文件的权限，以便进行 SQL 性能故障排查。

        你可以选择访问时长、在需要时延长访问时间，或随时回收访问权限。授权过期后，访问权限会自动被回收。

        Plan Replayer 文件包含 SQL 文本、表结构和优化器统计信息，但不包含实际的表行数据。

        更多信息，参见 [Use Plan Replayer to Troubleshoot SQL Performance](https://docs.pingcap.com/tidbcloud/plan-replayer/?plan=essential)。

- **TiDB Cloud Premium**

    - **Events** 页面现已对 TiDB Cloud Premium 实例开放。

        你可以在此页面查看记录 Premium 实例变更的历史事件，以及事件类型、状态、消息、触发时间和触发用户等信息。事件数据会保留 7 天。

        更多信息，参见 [Events](https://docs.pingcap.com/tidbcloud/tidb-cloud-events/?plan=premium)。

    - TiDB Cloud Premium 现已支持你为数据库审计日志配置过滤规则。

        你可以按 SQL 用户、事件类、表和执行状态过滤审计事件，以控制记录哪些数据库活动，从而帮助你聚焦与安全审计和合规相关的事件。

        更多信息，参见 [Specify audit filter rules](https://docs.pingcap.com/tidbcloud/tidb-cloud-auditing-premium/?plan=premium#specify-audit-filter-rules)。

    - TiDB Cloud Premium 现已支持你临时授予 TiDB Cloud Support 访问 Plan Replayer 文件的权限，以便进行 SQL 性能故障排查。

        你可以选择访问时长、在需要时延长访问时间，或随时回收访问权限。授权过期后，访问权限会自动被回收。

        Plan Replayer 文件包含 SQL 文本、表结构和优化器统计信息，但不包含实际的表行数据。

        更多信息，参见 [Use Plan Replayer to Troubleshoot SQL Performance](https://docs.pingcap.com/tidbcloud/plan-replayer/?plan=premium)。

**计费调整**

- **TiDB Cloud Essential**

    - 自 2026 年 9 月 1 日起，[TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 实例的备份使用量和网络出口流量计费将逐步生效。

        网络出口流量将作为单独的计费项收取，而不是包含在 RCU 费用中。

        更多信息，参见 [TiDB Cloud Essential Pricing Details](https://www.pingcap.com/tidb-cloud-essential-pricing-details/)。

## 2026 年 8 月 28 日 {#august-28-2026}

**常规变更**

- **TiDB Cloud Dedicated**

    - 将新的 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群的默认 TiDB 版本从 [v8.5.7](https://docs.pingcap.com/tidb/stable/release-8.5.7/) 升级到 [v8.5.8](https://docs.pingcap.com/tidb/stable/release-8.5.8/)。

## 2026 年 8 月 25 日 {#august-25-2026}

**常规变更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium 现已支持将 changefeed 数据直接同步到 Amazon S3 和阿里云对象存储服务（OSS）。

        此功能使你能够将变更数据归档到云存储中，用于下游分析和长期保留，同时通过消除对中间消息队列的需求来降低成本。

        更多信息，请参见 [Sink to Cloud Storage](https://docs.pingcap.com/tidbcloud/changefeed-sink-to-cloud-storage/?plan=premium)。

## 2026 年 8 月 18 日 {#august-18-2026}

**常规变更**

- **TiDB Cloud Premium**

    - 为 TiDB Cloud Premium 实例推出 **Statement Insight**（预览版）。

        此功能可让你以可操作的方式查看 TiDB Cloud Premium 实例中的 SQL 资源消耗情况。

        现在，你可以从多个维度分析 SQL 语句的 RU 消耗、延时和执行次数，例如 DB User、SQL 类型、DB、表或 SQL digest。此外，你还可以一目了然地查看主要贡献者，从而更轻松地识别高资源消耗或性能变慢的来源。

        目前，此功能处于公开预览阶段，仅适用于 8 月 19 日及之后创建的部分 TiDB Cloud Premium 实例。

        更多信息，请参见 [Statement Insight (PREVIEW)](https://docs.pingcap.com/tidbcloud/statement-insight/?plan=premium)。

- **TiDB Cloud Lake**

    - [TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/) 现已在阿里云日本（东京）(`ap-northeast-1`)上线。

        更多支持的 Region，请参见 [Platforms & Regions](https://docs.pingcap.com/tidbcloudlake/platforms-regions/)。

    - 借助新的外部 Python UDF SDK 和 dbt 适配器，扩展 TiDB Cloud Lake 的 Python 可扩展性和分析工程工作流。

        - 借助新的外部 Python UDF SDK，你可以使用 Python 实现自定义标量函数和表函数，将其部署到 UDF 服务器上，在 TiDB Cloud Lake 中注册端点，并直接从 SQL 调用这些函数。该 SDK 支持常见和复杂数据类型、空值处理、I/O 并行以及按函数粒度的并发控制。
        - 借助新的 dbt 适配器，你可以将 dbt 连接到 TiDB Cloud Lake，以构建、测试和记录数据转换工作流。该适配器支持表、视图和增量物化，以及数据填充、sources、自定义数据测试、文档生成、快照和连接重试。

      更多信息，请参见以下文档：

        - [External Function](https://docs.pingcap.com/tidbcloudlake/external-function/)
        - [Choose a User-Defined Function Type](https://docs.pingcap.com/tidbcloudlake/choose-a-udf-type/)
        - [Load Data with dbt](https://docs.pingcap.com/tidbcloudlake/load-with-dbt/)

## 2026 年 8 月 11 日 {#august-11-2026}

**常规变更**

- **TiDB Cloud Essential、Premium 和 Dedicated**

    - 支持通过 [Lark](https://www.larksuite.com/) 订阅来自 TiDB Cloud 的告警通知。

        如果你的组织的[支持计划](/tidb-cloud/connected-care-overview.md#connected-care)为 **Enterprise** 或 **Premium**，现在你可以通过 Lark 接收告警通知。

        更多信息，请参阅以下文档：

        - TiDB Cloud Essential：[通过 Lark 订阅](https://docs.pingcap.com/tidbcloud/monitor-alert-lark/?plan=essential)
        - TiDB Cloud Premium：[通过 Lark 订阅](https://docs.pingcap.com/tidbcloud/monitor-alert-lark/?plan=premium)
        - TiDB Cloud Dedicated：[通过 Lark 订阅](https://docs.pingcap.com/tidbcloud/monitor-alert-lark/)

- **TiDB Cloud Lake**

    - 通过新的 MCP server 和 SQLAlchemy 方言，扩展 [TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/) 的 AI、Python 和 BI 集成能力。

        - 借助新的 MCP server，你现在可以连接兼容 MCP 的 AI 工具，以探索数据库对象、检查表结构，并使用自然语言指令运行 SQL。内置的会话沙箱保护默认启用，使生产对象保持只读，同时将写操作限制在会话专属的沙箱对象中。
        - 借助新的 SQLAlchemy 方言，你可以通过该方言将 Python 应用程序和兼容 SQLAlchemy 的工具连接到 TiDB Cloud Lake。你可以使用 Jupyter Notebook 等工具进行数据查询和可视化，并使用 Apache Superset 构建图表和仪表板。

      更多信息，请参阅以下文档：

        - [TiDB Cloud Lake MCP Server](https://docs.pingcap.com/tidbcloudlake/mcp-server)
        - [使用 MCP 将 AI 工具连接到 TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/mcp-client-integration)
        - [使用 Jupyter Notebook 连接到 TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/jupyter-notebook)
        - [使用 Apache Superset 连接到 TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/superset)

**控制台变更**

- 通过 [TiDB Cloud 控制台](https://tidbcloud.com/) 中的以下更新，改进所有 TiDB Cloud 方案的网络使用体验：

    - **Networking** 页面现在对不同 TiDB Cloud 方案中的端点配置采用了更一致的命名。
    - 对于未配置任何端点的端点类型，**Networking** 页面现在仅显示相应的操作按钮，而不再显示空表格。
    - 对于 TiDB Cloud Starter 和 Essential 实例，在配置网络访问后，你现在可以点击 **Networking** 页面右上角的 **Connect** 连接到实例。
    - 对于 TiDB Cloud Essential、Premium 和 Dedicated，管理公共端点的允许 IP 地址现在更加直观。你可以点击 **Add IP Address** 添加 IP 地址，或点击现有 IP 地址对应的 **...** 对其进行编辑或删除。

## 2026 年 8 月 5 日 {#august-5-2026}

**常规变更**

- **TiDB Cloud Premium**

    - 为 TiDB Cloud Premium 实例的自动备份引入 **Custom Retention Mode**。

        TiDB Cloud Premium 现在提供两种自动备份模式：

        - **Custom Retention Mode：**允许你指定 3 到 33 天的保留时间，并选择每日快照的创建时间。
        - **Standard Bundle Mode：**保留之前默认的自动备份设置，包括 PITR、每小时快照和每日快照。

      更多信息，请参见[自动备份模式](/tidb-cloud/premium/backup-and-restore-premium.md#automatic-backup-modes)。

## 2026 年 8 月 4 日 {#august-4-2026}

**常规变更**

- **TiDB Cloud Essential**

    - 支持通过通用 webhook 订阅来自 TiDB Cloud Essential 的告警通知。

        如果你的组织的[支持计划](/tidb-cloud/connected-care-overview.md#connected-care)为 **Enterprise** 或 **Premium**，现在你可以通过通用 webhook 接收告警通知。对于需要自定义负载格式的服务（例如 Telegram 或 Microsoft Teams），请使用轻量级中继来转换并转发通知。

        更多信息，请参见 [Subscribe via Webhook](https://docs.pingcap.com/tidbcloud/monitor-alert-webhook/?plan=essential)。

- **TiDB Cloud Premium**

    - 支持将 [Amazon MSK Provisioned](https://docs.aws.amazon.com/msk/latest/developerguide/msk-provisioned.html) 集群用作 TiDB Cloud Premium 实例的 changefeed sink。

        对于托管在 AWS 上的 TiDB Cloud Premium 实例，现在你可以通过 AWS PrivateLink 将行变更事件流式传输到 Amazon MSK Provisioned 集群。

        更多信息，请参见 [Set Up Private Endpoint for Changefeeds](/tidb-cloud/premium/set-up-sink-private-endpoint-premium.md) 和 [Set Up an Amazon MSK Provisioned Cluster via AWS PrivateLink](/tidb-cloud/setup-aws-msk-provisioned-private-link-service.md)。

    - 支持通过通用 webhook 订阅来自 TiDB Cloud Premium 的告警通知。

        如果你的组织的[支持计划](/tidb-cloud/connected-care-overview.md#connected-care)为 **Enterprise** 或 **Premium**，现在你可以通过通用 webhook 接收告警通知。对于需要自定义负载格式的服务（例如 Telegram 或 Microsoft Teams），请使用轻量级中继来转换并转发通知。

        更多信息，请参见 [Subscribe via Webhook](https://docs.pingcap.com/tidbcloud/monitor-alert-webhook/?plan=premium)。

- **TiDB Cloud Dedicated**

    - 修改 TiDB Cloud Dedicated 集群的暂停要求。

        在[暂停 TiDB Cloud Dedicated 集群](/tidb-cloud/pause-or-resume-tidb-cluster.md)之前，你必须关闭 [Point-in-Time Restore (PITR)](/tidb-cloud/backup-and-restore.md#turn-on-point-in-time-restore)，并确保没有正在运行的 Data Migration (DM) 任务。如果任一条件不满足，TiDB Cloud 会拒绝暂停请求并显示错误消息。

    - 支持通过通用 webhook 订阅来自 TiDB Cloud Dedicated 的告警通知。

        如果你的组织的[支持计划](/tidb-cloud/connected-care-overview.md#connected-care)为 **Enterprise** 或 **Premium**，现在你可以通过通用 webhook 接收告警通知。对于需要自定义负载格式的服务（例如 Telegram 或 Microsoft Teams），请使用轻量级中继来转换并转发通知。

        更多信息，请参见 [Subscribe via Webhook](https://docs.pingcap.com/tidbcloud/monitor-alert-webhook/)。

## 2026 年 7 月 28 日 {#july-28-2026}

**通用变更**

- **TiDB Cloud Dedicated**

    - 数据库审计日志现已对运行 TiDB v7.5.6 或更高版本，或 v8.5.2 或更高版本的 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群开放公测。

        此功能可记录用户访问活动，包括执行的 SQL 语句，支持将审计日志写入 Amazon S3、Google Cloud Storage (GCS) 或 Azure Blob Storage，并允许你配置过滤规则，以控制为特定 SQL 用户捕获哪些事件。

        更多信息，请参见 [TiDB Cloud Dedicated Database Audit Logging (Preview)](/tidb-cloud/tidb-cloud-auditing.md)。

## 2026 年 7 月 21 日 {#july-21-2026}

**通用变更**

- **TiDB Cloud Essential**

    - [Top RU](/tidb-cloud/top-ru.md)（公测中）现已在 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 中支持以下新增 Region：

        - Alibaba Cloud：`Jakarta (ap-southeast-5)`

      此功能会显示按分钟统计的 RU 消耗最高的 SQL，帮助你快速识别最消耗资源的查询以降低成本。

## 2026 年 7 月 14 日 {#july-14-2026}

**常规变更**

- **TiDB Cloud Dedicated**

    - 增强 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 的跨 Region 恢复。

        当目标恢复 Region 没有预分配的 CIDR block 时，你现在可以直接在 **Restore** 页面创建 CIDR block，无需在开始恢复前手动在该 Region 中创建集群。

## 2026 年 7 月 9 日 {#july-9-2026}

**常规变更**

- **TiDB Cloud Dedicated**

    - 将新的 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群的默认 TiDB 版本从 [v8.5.6](https://docs.pingcap.com/tidb/stable/release-8.5.6/) 升级到 [v8.5.7](https://docs.pingcap.com/tidb/stable/release-8.5.7/)。

## 2026 年 7 月 7 日 {#july-7-2026}

**常规变更**

- **TiDB Cloud Essential**

    - 支持 Datadog 集成（公测）。

        你现在可以配置 TiDB Cloud，将 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 实例中的关键指标发送到 [Datadog](https://www.datadoghq.com/)，以进行集中监控和告警。

        更多信息，参见 [Integrate TiDB Cloud with Datadog](https://docs.pingcap.com/tidbcloud/monitor-datadog-integration-for-tidb-x/?plan=essential)。

- **TiDB Cloud Premium**

    - 支持 Datadog 集成（公测）。

        你现在可以配置 TiDB Cloud，将 [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) 实例中的关键指标发送到 [Datadog](https://www.datadoghq.com/)，以进行集中监控和告警。

        更多信息，参见 [Integrate TiDB Cloud with Datadog](https://docs.pingcap.com/tidbcloud/monitor-datadog-integration-for-tidb-x/?plan=premium)。

**Console 变更**

- 将 [TiDB Cloud console](https://tidbcloud.com/) 中用于公测功能的标签统一为 `PREVIEW`，替换此前混用的 `BETA` 和 `PREVIEW`。

**API 变更**

- **TiDB Cloud Dedicated**

    - 为 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 引入 changefeed API 端点，提供对变更数据捕获（CDC）changefeed 的编程管理。

        你可以使用这些端点创建、列出、获取、删除、暂停、恢复和扩展 changefeed，以将实时数据复制到下游系统，包括 Apache Kafka、MySQL、Amazon S3、Google Cloud Storage (GCS) 和 Azure Blob Storage。

        更多信息，参见 [Changefeed API v1beta1 Reference](https://docs.pingcap.com/tidbcloud/api/v1beta1/dedicated/#tag/Changefeed)。

## 2026 年 6 月 30 日 {#june-30-2026}

**常规变更**

- **TiDB Cloud Essential**

    - 增强 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 的稳定性、安全性和运维体验。以下增强和变更将逐步向新创建的 TiDB Cloud Essential 实例推出。

        - **改善连接体验**：为新创建的 TiDB Cloud Essential 实例支持独立端点，因此你在连接这些实例时不再需要包含必需的[账户前缀](/tidb-cloud/select-cluster-tier.md#user-name-prefix)。
        - **支持修改 root 密码**：你可以直接在 TiDB Cloud 控制台中修改 root 密码。
        - **增强数据导入体验**：在导入数据页面中输入源目标字段后，你可以点击 **Test Bucket Access**，在导入数据之前验证对指定对象存储 bucket 的访问。此外，导入页面现在会显示待导入文件的大小，以提升导入操作的可见性和管理能力。
        - **更新 Branch 功能的可用性**：从 **2026 年 7 月 14 日**开始，新创建的 TiDB Cloud Essential 实例将不再支持 [Branch](/tidb-cloud/branch-overview.md) 功能。在此日期之前创建的现有 TiDB Cloud Essential 实例不受影响。Branch 功能在 [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter) 中仍然可用。
        - **更新导入和导出能力**：为增强安全性，不再支持从本地文件导入数据以及将数据导出到本地文件。
        - **更新 DB 审计日志存储要求**：出于安全和合规原因，你必须为审计日志保留指定一个外部存储位置。
        - [Changefeed](/tidb-cloud/essential-changefeed-overview.md) 将从 **2026 年 7 月 1 日**起作为一项收费功能提供。

      这些功能将分阶段推出。如需抢先体验，请联系 [support@pingcap.com](mailto:support@pingcap.com)。

    - [Top RU](/tidb-cloud/top-ru.md) 现已在以下 Region 面向 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 开启公测：

        - Alibaba Cloud：`Singapore (ap-southeast-1)` 和 `Tokyo (ap-northeast-1)`

      此功能会显示分钟级别 RU 消耗最高的 SQL 语句，帮助你快速识别资源消耗最大的查询以降低成本。

      此功能将分阶段推出。如需抢先体验，请联系 [support@pingcap.com](mailto:support@pingcap.com)。

- **TiDB Cloud Dedicated**

    - 优化 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群的备份和恢复流程。

        - TiDB Cloud Dedicated 的 **Restore** 页面不再包含 **Restore From Region** 选项。由于 TiDB Cloud Dedicated 会默认将备份数据存储在与集群相同的 Region 中，因此你不再需要选择要从哪个 Region 恢复。
        - **Restore to Region** 选项已重命名为 **Cloud Provider & Region**。

      更多信息，请参见[将数据恢复到新集群](/tidb-cloud/backup-and-restore.md)。

- **TiDB Cloud Lake**

    - TiDB Cloud Lake 现已进入公测阶段。

        TiDB Cloud Lake 是 TiDB Cloud 中面向现代分析和 AI 导向数据工作流的云原生分析仓库。它在一项托管服务中提供弹性仓库、ANSI SQL 分析、对象存储、全文搜索、向量搜索和地理空间分析，帮助团队在无需管理独立分析基础设施的情况下分析结构化和半结构化数据。

        通过此次公测，你可以使用弹性仓库运行 SQL 分析，并使用内置搜索能力来支持 BI、日志分析、语义检索及其他现代分析和 AI 用例。

        如需试用 TiDB Cloud Lake，请登录 [TiDB Cloud 控制台](https://tidbcloud.com/)，在左侧导航栏中点击 **My Lake**，然后点击右上角的 **Try TiDB Cloud Lake**。

        更多信息，请参见 [TiDB Cloud Lake documentation](https://docs.pingcap.com/tidbcloudlake/)。

**即将进行的计费调整**

- 以下计费调整将对 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 生效：

    - **最小 RCU 计费更新**：从 **2026 年 8 月 1 日**起，最小 RCU 值将根据你配置的最大 RCU 值自动确定（最小 RCU = 0.1 × 配置的最大 RCU，且下限为 2,000 RCU）。如果你的实际使用量始终低于最小 RCU 阈值，TiDB Cloud 将按最小 RCU 值计算费用。对于 **2026 年 7 月 1 日之前创建的现有实例**，此最小 RCU 计费策略的实现将推迟，确切生效日期将于稍后公布。
    - **新增收费功能**：备份使用量和网络出口流量的收费将于 **2026 年 9 月 1 日**起生效。更多信息，请参见 [TiDB Cloud Essential pricing](https://www.pingcap.com/tidb-cloud-essential-pricing-details/)。

## 2026 年 6 月 16 日

**常规变更**

- 为 [Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md) 添加域名验证。

    在以下场景中，**Allowed Email Domains** 字段为必填。为提高安全性，你必须先验证域名，然后才能在此字段中输入域名：

    - 为 OIDC 或 SAML 身份验证方法启用自动预配
    - 为 SAML 身份验证方法启用 SCIM 预配

  更多信息，参见 [为 OIDC 和 SAML 添加并验证域名](/tidb-cloud/tidb-cloud-org-sso-authentication.md#add-and-verify-domains-for-oidc-and-saml)。

## 2026 年 6 月 9 日

**常规变更**

- **TiDB Cloud Starter**

    - [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter) 上的[全文搜索](https://docs.pingcap.com/ai/vector-search-full-text-search-python/)（公开预览）新增一个 AWS 区域：`N. Virginia (us-east-1)`。该功能现已在以下 AWS 区域可用：

        - `Tokyo (ap-northeast-1)`
        - `Oregon (us-west-2)`
        - `N. Virginia (us-east-1)`
        - `Frankfurt (eu-central-1)`
        - `Singapore (ap-southeast-1)`

<CustomContent language="en,zh">

**高可用性变更**

- **TiDB Cloud Essential**

    - 从 2026 年 6 月 9 日起，新创建的 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 实例部署在单个可用区中，不支持区域高可用。

        如果你需要区域高可用和跨可用区故障转移，建议选择 [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium)。

        此变更不影响 2026 年 6 月 9 日之前创建的 TiDB Cloud Essential 实例。
        
</CustomContent>

**API 变更**

- **TiDB Cloud Premium**

    - 为 [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) 引入以下备份 API 端点，以便对组织内的活动实例和已删除实例进行统一管理。

        - [List backups](https://docs.pingcap.com/tidbcloud/api/v1beta2/#tag/Backup/operation/BackupService_ListBackups)：列出组织内活动和已删除的 TiDB Cloud Premium 实例（位于回收站中）的备份。
        - [Delete a backup](https://docs.pingcap.com/tidbcloud/api/v1beta2/#tag/Backup/operation/BackupService_DeleteBackup)：通过 `backupId` 删除组织内的特定备份。

## 2026 年 6 月 2 日

**常规变更**

- **TiDB Cloud Starter**

    - 为需要大量 [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter) 实例和分支的组织推出 [Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)。

        默认情况下，对于 TiDB Cloud 中的每个付费组织，你总共最多可以创建 100 个 TiDB Cloud Starter 实例和分支，其中每个分支都计为一个单独的实例。若要超过此限制，请申请 [Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)。

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 现已在以下区域公开预览 Top RU 功能：

        - AWS：`N. Virginia (us-east-1)`、`Tokyo (ap-northeast-1)`

      此功能可显示按分钟统计的 RU 消耗最高的 SQL 语句，帮助你快速识别最耗费资源的查询以降低成本。

        此功能正在分阶段推出。如需抢先体验，请联系 [support@pingcap.com](mailto:support@pingcap.com)。

- **TiDB Cloud Premium**

    - 支持在阿里云上为 [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) 实例启用双层数据加密。

        你可以使用自己在阿里云 Key Management Service (KMS) 中的密钥对静态数据进行加密，从而更好地控制数据安全性和合规性。

        此功能现可按需提供。更多信息，请参见 [增强数据加密](/tidb-cloud/premium/enhanced-data-encryption-premium.md)。

    - 为 TiDB Cloud Premium 实例在 **Metrics** 页面（**Instance Overview** 标签页）提供两个新的 TTL 监控指标。

        - Table Count by TTL Schedule Delay
        - TTL Insert/Delete Rows by Day

      这些指标可帮助你观察 TTL 作业的健康状况并检测数据保留问题。更多信息，请参见 [{{{ .premium }}} Built-in Metrics](/tidb-cloud/premium/built-in-monitoring-premium.md)。

**API 变更**

- **TiDB Cloud Starter**

    - 对于未加入 [Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity) 的付费组织，TiDB Cloud API 现对 TiDB Cloud Starter 实例和分支总数强制实施 100 个的限制，其中每个分支都计为一个单独的实例。

        - 达到限制后，创建新的 TiDB Cloud Starter 实例或分支的 API 请求将被拒绝。
        - 若要超过此限制，请申请 [Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)。

## 2026 年 5 月 26 日

**常规变更**

- **TiDB Cloud Starter**

    - [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter) 上的[全文搜索](https://docs.pingcap.com/ai/vector-search-full-text-search-python/)（公测）新增两个 AWS 区域：`Tokyo (ap-northeast-1)` 和 `Oregon (us-west-2)`。该功能现已在以下 AWS 区域可用：

        - `Tokyo (ap-northeast-1)`
        - `Oregon (us-west-2)`
        - `Frankfurt (eu-central-1)`
        - `Singapore (ap-southeast-1)`

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 现已在以下区域提供 Top RU 公测：

        - AWS: `Oregon (us-west-2)`, `Frankfurt (eu-central-1)`, `Singapore (ap-southeast-1)`

      该功能以分钟级粒度展示 RU 消耗最高的 SQL 语句，帮助你快速识别资源密集型查询以降低成本。

      该功能将分阶段推出。如需申请抢先体验，请联系 [support@pingcap.com](mailto:support@pingcap.com)。

**API 变更**

- TiDB Cloud IAM API (v1beta1) 支持以编程方式管理组织成员。

    新增的 `/members` 端点可让你管理组织成员资格和角色分配。你可以使用这些端点自动执行用户生命周期管理任务，例如为新成员分配特定角色、在职责发生变化时调整权限，以及移除离开组织的成员。

    更多信息，参见 [TiDB Cloud IAM API](https://docs.pingcap.com/tidbcloud/api/v1beta1/iam/#tag/Member)。

## 2026 年 5 月 19 日

**常规变更**

- **TiDB Cloud Essential**

    - 回收站现已支持 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)。它用于存储具有有效备份的已删除 TiDB Cloud 资源的数据。

        当删除具有现有备份的 TiDB Cloud Essential 实例时，其备份文件会被移至回收站。自动备份创建的备份文件会在回收站中保留一段指定时间。为避免数据丢失，请在保留期到期前将数据恢复到新的 TiDB Cloud Essential 实例。请注意，如果 TiDB Cloud Essential 实例**没有备份**，则已删除的实例不会显示在回收站中。

        更多信息，请参见[备份与恢复](/tidb-cloud/backup-and-restore-serverless.md#restore-from-recycle-bin)。

    - Top RU 现已在以下区域的 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 中开启公开预览：

        - 阿里云：`Mexico (na-south-1)`

      此功能以分钟级粒度展示 RU 消耗最高的 SQL 语句，帮助你快速识别资源密集型查询以降低成本。

        该功能正在分阶段推出。如需申请抢先体验，请联系 [support@pingcap.com](mailto:support@pingcap.com)。

## 2026 年 5 月 12 日

**常规变更**

- **TiDB Cloud Premium**

    - 在 [TiDB Cloud Premium](https://docs.pingcap.com/tidbcloud/premium/?plan=premium) 的 **Metrics** 页面中新增 `AVG RU/s` 指标。

        `AVG RU/s` 显示在所选时间范围内每秒消耗的 RU 平均数量，帮助你更好地了解资源消耗情况。

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 现已在 Microsoft Azure 的 **Japan East** 和 **East US 2** 区域正式发布（GA）。

        它提供跨三个可用区的高可用性、99.99% 正常运行时间 SLA、由 TiFlash 提供支持的完整 HTAP、计算与存储的独立扩缩容、由 PingCAP SRE 提供的全托管运维、无缝数据导入与迁移、带 PITR 的持续备份、企业级安全性以及集成可观测性。它还支持批量数据导入、从 MySQL 和其他来源迁移，以及向下游系统进行实时复制。如果你使用 [Azure Marketplace](https://azuremarketplace.microsoft.com/)，还可以通过 Azure Marketplace 订阅 TiDB Cloud Dedicated。

        更多信息，请参见 [From Preview to Production: TiDB Cloud Dedicated on Microsoft Azure is Now Generally Available](https://www.pingcap.com/blog/tidb-cloud-dedicated-ga-microsoft-azure/)。

## 2026 年 4 月 28 日

**常规变更**

- **TiDB Cloud Premium**

    - [TiDB Cloud Premium](https://docs.pingcap.com/tidbcloud/premium/?plan=premium) 现已在 AWS<CustomContent language="en,zh"> 和阿里云</CustomContent> 上开启公测。

        由 [TiDB X](/tidb-cloud/tidb-x-architecture.md) 内核驱动，TiDB Cloud Premium 专为关键任务型企业工作负载而设计，这类工作负载需要超大规模、毫不妥协的性能，以及云原生按需消费模式带来的成本效益。

        TiDB Cloud Premium 弥合了 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 与 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 之间的差距。

        - 与 TiDB Cloud Essential 相比，TiDB Cloud Premium 在计算、存储和网络层提供了显著更强的隔离能力，确保关键工作负载获得可预测的性能。同时，它保留了弹性按需扩缩容模型，使计算容量能够独立扩展，而无需运维开销。
        - 与 TiDB Cloud Dedicated 相比，TiDB Cloud Premium 通过消除闲置冗余容量来提升成本效益，因此你只需为实际使用的性能付费。

      如需了解 TiDB Cloud Premium 的更多信息，请参见 [TiDB Cloud Premium: Public Preview for Mission-Critical SQL](https://www.pingcap.com/blog/tidb-cloud-premium-public-preview/)。

      如需试用 TiDB Cloud Premium，请前往 [TiDB Cloud 控制台](https://tidbcloud.com/)，点击 **Create Resource**，并选择 **Premium** 作为你的套餐。更多信息，请参见[创建 TiDB Cloud Premium 实例](/tidb-cloud/premium/create-tidb-instance-premium.md)。

- **TiDB Cloud Dedicated**

    - TiProxy 现已在 AWS 上的 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群中正式发布。它提供增强的连接管理和负载均衡能力，以提升数据库的可靠性和性能。

        TiProxy 的主要特性：

        - 在扩缩容操作和滚动升级期间保持客户端连接持久不断开。
        - 将流量均匀分发到各个 TiDB 节点，以更好地利用资源。

      有关实现细节，请参见 [TiProxy 概览](/tidb-cloud/tiproxy-overview-for-cloud.md)。

**控制台变更**

- 改进 TiDB Cloud Starter 和 Essential 公网端点的防火墙规则管理体验。

    TiDB Cloud 控制台现已提供一个简化的对话框，用于管理 TiDB Cloud Starter 和 Essential 公网端点的防火墙规则。你可以在同一处添加当前 IP 地址、允许来自所有 AWS IP 地址的访问（适用于托管在 AWS 上的实例），或手动指定 IP 地址或 IP 地址范围。

    更多信息，请参见[创建和管理防火墙规则](/tidb-cloud/configure-serverless-firewall-rules-for-public-endpoints.md#create-and-manage-a-firewall-rule)。

**API 变更**

- 推出 TiDB Cloud Premium API (v1beta2)，用于自动高效地管理以下资源：

    - **TiDB Cloud Premium Instance**：管理 TiDB Cloud Premium 实例的生命周期和配置，包括密码、CA 证书和云服务提供商信息。
    - **Backup**：管理 TiDB Cloud Premium 实例的备份，包括基于备份的恢复。
    - **Region**：获取可用于创建 TiDB Cloud Premium 实例的区域。

  更多信息，请参见 [TiDB Cloud Premium API](https://docs.pingcap.com/tidbcloud/api/v1beta2/)。

## 2026 年 4 月 14 日

**常规变更**

- **TiDB Cloud Dedicated**

    - 将新建 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群的默认 TiDB 版本从 [v8.5.5](https://docs.pingcap.com/tidb/stable/release-8.5.5/) 升级到 [v8.5.6](https://docs.pingcap.com/tidb/stable/release-8.5.6/)。

    - [TiDB Cloud Clinic](/tidb-cloud/tidb-cloud-clinic.md) 中的 Top SQL 页面现已支持为托管在 AWS 上的 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群采集并展示 TiKV 网络流量和逻辑 I/O 指标。

**控制台变更**

- 统一所有 TiDB Cloud 方案（例如 {{{ .starter }}}、Essential 和 Dedicated）的 [TiDB Cloud 控制台](https://tidbcloud.com) 使用体验。现已提供以下功能：

    - **[My TiDB](https://tidbcloud.com/tidbs) 首页**：新增组织级首页，包含资源视图和项目视图。

        - 资源视图可在一个位置列出跨所有方案的全部 TiDB Cloud 资源。
        - 项目视图按项目组织 TiDB Cloud 资源，并允许你管理组织中的项目。

    - **统一的资源创建流程**：单一创建流程适用于所有 TiDB Cloud 资源类型，包括 {{{ .starter }}}、Essential 和 Dedicated。
    - **TiDB X 项目支持**：TiDB X 实例（一种基于 [TiDB X architecture](/tidb-cloud/tidb-x-architecture.md) 的面向服务的 TiDB Cloud 产品，例如 {{{ .starter }}} 和 Essential）现在可以选择性地分配到项目中，并且在创建后可在项目之间移动。
    - **实例级角色**：角色分配现在可以限定到单个 TiDB X 实例，从而在项目内实现细粒度访问控制。
    - **术语更新**：控制台中将 {{{ .starter }}} 和 Essential **clusters** 统一重命名为 {{{ .starter }}} 和 Essential **instances**。
    - **重大变更引导**：向现有用户展示引导式说明，解释结构性变更，以减少迁移期间的干扰。

  更多信息，请参见 [管理 TiDB Cloud 资源和项目](/tidb-cloud/manage-projects-and-resources.md) 和 [TiDB X 实例项目迁移常见问题](/tidb-cloud/tidbx-instance-move-faq.md)。

**API 变更**

- TiDB Cloud Starter 和 Essential 实例的 `project_id` 值**可能会变化**，因为这些实例可以在 TiDB Cloud 控制台中在项目之间移动。请勿硬编码 `project_id` 值。

- 为 [列出所有可访问项目](https://docs.pingcap.com/tidbcloud/api/v1beta/#tag/Project/operation/ListProjects) 端点新增 `type` 字段。

    - 如果你的应用程序仅从项目响应中读取 `id` 和 `name` 字段，则无需做任何更改。
    - 如果你需要区分[项目类型](/tidb-cloud/tidbx-instance-move-faq.md#what-project-types-are-available-in-tidb-cloud)（例如筛选 dedicated 项目、TiDB X 项目或 TiDB X 虚拟项目），请开始读取 `type` 字段。

更多信息，请参见 [{{{ .starter }}} 和 Essential 的项目 API 迁移指南](/tidb-cloud/tidbx-starter-essential-project-api-migration-guide.md)。

## 2026 年 4 月 8 日

**常规变更**

- **TiDB Cloud Dedicated**

    - 增强 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群的云存储数据导入体验。

        导入流程现已简化为 3 步向导（Connection、Destination Mapping 和 Pre-check），并为 Amazon S3、Google Cloud Storage 和 Azure Blob Storage 提供统一的 **Import data from Cloud Storage** 入口。新流程支持单文件 URI 和通过通配符模式进行手动文件映射，Pre-check 步骤会在导入运行前扫描源文件并预览映射，帮助你及早发现配置问题并减少导入失败。

        更多信息，请参见以下文档：

        - [从云存储将 CSV 文件导入 TiDB Cloud Dedicated](/tidb-cloud/import-csv-files.md)
        - [从云存储将 Apache Parquet 文件导入 TiDB Cloud Dedicated](/tidb-cloud/import-parquet-files.md)

## 2026 年 3 月 31 日

**通用变更**

- **TiDB Cloud Essential**

    - 支持配置私有端点白名单。

        你现在可以通过在 [TiDB Cloud 控制台](https://tidbcloud.com) 配置白名单，更加安全和便捷地管理私有端点的访问。在白名单中，你可以指定允许连接的 AWS VPC Endpoint ID 和阿里云 endpoint ID。

        详细信息请参见以下文档：

        - [通过 AWS 私有端点连接](/tidb-cloud/set-up-private-endpoint-connections-serverless.md) 
        - [通过阿里云私有端点连接](/tidb-cloud/set-up-private-endpoint-connections-on-alibaba-cloud.md)

    - 启用 Prometheus 统计/指标（信息）集成（PREVIEW）。

        [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 在集群级别管理 Prometheus 集成。该功能可以让你将 TiDB Cloud Essential 集群的统计/指标（信息）无缝发送到 Prometheus，实现统一平台上的高级报警/告警。

        集成步骤请参见 [将 TiDB Cloud 集成到 Prometheus 和 Grafana](/tidb-cloud/prometheus-grafana-integration.md)。

## 2026 年 3 月 24 日

**通用变更**

- **TiDB Cloud Dedicated**

    - 在 TiDB Cloud 的 [控制台审计日志](/tidb-cloud/tidb-cloud-console-auditing.md) 中新增 **Public Endpoint** 状态，以提升安全追踪能力。

**控制台变更**

- 支持对 Y 轴使用对数坐标，以提升大数值差异统计/指标（信息）的可视化效果。高区间和低区间的波动都能清晰可见，更易于识别异常。

## 2026 年 3 月 10 日

**通用变更**

- **TiDB Cloud Essential**

    - 在数据流场景下，私有链路连接支持 Amazon MSK Provisioned。

        [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 现在支持为 [Amazon MSK Provisioned](https://docs.aws.amazon.com/msk/latest/developerguide/msk-provisioned.html) 集群创建私有链路连接。该功能允许变更数据流（changefeed）通过私有网络连接到 Amazon MSK Provisioned 集群，无需暴露流量到公网。

        详细信息请参见 [通过私有链路连接 Amazon MSK Provisioned](/tidb-cloud/serverless-private-link-connection-to-amazon-msk.md)。

## 2026 年 3 月 3 日

**通用变更**

- **TiDB Cloud Dedicated**

    - 针对 Amazon S3 sink 的 changefeed 支持使用 AWS Role ARN 进行认证。

        你现在可以在 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群上，为 Amazon S3 sink 的 changefeed 配置 IAM Role ARN 认证，除了现有的 AK/SK 认证方式外。该功能通过启用短时凭证和自动轮换提升安全性，简化密钥管理，并支持最小权限原则。

        详细信息请参见 [同步到云存储](/tidb-cloud/changefeed-sink-to-cloud-storage.md)。

    - 优化 TiKV 和 TiFlash 的存储用量计算。

        现在，TiKV 和 TiFlash 的存储用量在统计/指标（信息）和报警/告警系统中的计算会包含 WAL 文件和临时文件，从而提供更准确的容量和用量监控。

        详细信息请参见 [TiDB Cloud 内置统计/指标（信息）](/tidb-cloud/built-in-monitoring.md)。

## 2026 年 2 月 10 日

**通用变更**

- **TiDB Cloud Starter**

    - 新建 [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter) 集群的默认 TiDB 版本从 [v7.5.6](https://docs.pingcap.com/tidb/stable/release-7.5.6) 升级到 [v8.5.3](https://docs.pingcap.com/tidb/stable/release-8.5.3)。

- **TiDB Cloud Essential**

    - 支持内置报警/告警。

        内置报警/告警允许你通过邮件、Slack、Zoom、Flashduty 和 PagerDuty 订阅并即时接收报警/告警。你还可以为每种报警/告警类型自定义阈值。

        详细信息请参见 [TiDB Cloud 内置报警/告警](https://docs.pingcap.com/tidbcloud/monitor-built-in-alerting/?plan=essential)。

- **TiDB Cloud Dedicated**

    - 支持通过 Private Link 从 Azure Blob Storage 导入数据。
  
        当你将数据从 Azure Blob Storage 导入到 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群时，现在可以选择 Private Link 作为连接方式，通过 Azure 私有端点进行连接，而无需经过公网。该功能为限制公网访问的存储账户提供了安全、网络隔离的数据导入能力。

        详细信息请参见 [从云存储导入示例数据（SQL 文件）](/tidb-cloud/import-sample-data.md)、[从云存储导入 CSV 文件](/tidb-cloud/import-csv-files.md) 和 [从云存储导入 Apache Parquet 文件](/tidb-cloud/import-parquet-files.md)。

    - 在 TiDB Cloud 的控制台审计日志中新增 “启用/禁用 Public Endpoint” 事件，以提升安全追踪能力。

## 2026 年 2 月 3 日

**通用变更**

- **TiDB Cloud Dedicated**

    - 支持将 changefeed 数据同步到 Azure Blob Storage。

        [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 现在支持将 changefeed 数据直接同步到 Azure Blob Storage。该功能让基于 Azure 的用户能够高效归档变更数据，用于下游分析和长期保存。同时，通过无需中间消息队列降低成本，并保持与现有 Amazon S3 和 Google Cloud Storage (GCS) sink 的格式兼容。

        详细信息请参见 [同步到云存储](/tidb-cloud/changefeed-sink-to-cloud-storage.md)。

## 2026 年 1 月 27 日

**通用变更**

- **TiDB Cloud Dedicated**

    - 支持将 Flashduty 和 PagerDuty 作为报警/告警订阅渠道。
  
        这些集成旨在简化你的事件管理流程并提升运维可靠性。
  
        详细信息请参见 [通过 Flashduty 订阅](/tidb-cloud/monitor-alert-flashduty.md) 和 [通过 PagerDuty 订阅](/tidb-cloud/monitor-alert-pagerduty.md)。

## 2026 年 1 月 20 日

**通用变更**

- **TiDB Cloud Starter**

    - 在 [慢查询](/tidb-cloud/tune-performance.md#slow-query) 视图和 [`INFORMATION_SCHEMA.PROCESSLIST`](/information-schema/information-schema-processlist.md) 表中显示真实客户端 IP 地址（测试版）。

        TiDB Cloud 现在支持客户端 IP 透传，使慢查询视图和 `INFORMATION_SCHEMA.PROCESSLIST` 表能够显示真实客户端 IP 地址，而不是负载均衡器（LB）IP。该功能有助于更准确地识别数据库请求的真实来源，便于排查和分析。

        目前，该功能为测试版，仅在 AWS 区域 `Frankfurt (eu-central-1)` 提供。

- **TiDB Cloud Essential**

    - 支持数据迁移（测试版）。

        你现在可以在 [TiDB Cloud 控制台](https://tidbcloud.com) 使用数据迁移功能，将数据从任意 MySQL 兼容数据库无缝迁移到你的 [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) 集群。

        - 支持的源数据库包括多种 MySQL 兼容系统，如自建 MySQL、Amazon RDS、阿里云 RDS 和 PolarDB。
        - 数据迁移支持的连接方式包括公网连接和 PrivateLink，兼顾易用性和企业级安全：

            - **公网连接**：通过安全加密通道，快速连接到你的源数据库。
            - **PrivateLink**：在你的源 VPC 与 TiDB Cloud 之间建立安全私有连接，绕过公网，确保最大的数据隐私和更低的网络延时。

      目前，数据迁移功能仅支持逻辑模式。
  
        详细信息请参见 [使用数据迁移迁移全量及增量数据](/tidb-cloud/migrate-from-mysql-using-data-migration.md) 和 [使用数据迁移迁移增量数据](/tidb-cloud/migrate-incremental-data-from-mysql-using-data-migration.md)。

    - 在 [慢查询](/tidb-cloud/tune-performance.md#slow-query) 视图、[数据库审计日志](/tidb-cloud/essential-database-audit-logging.md) 和 [`INFORMATION_SCHEMA.PROCESSLIST`](/information-schema/information-schema-processlist.md) 表中显示真实客户端 IP 地址（测试版）

        TiDB Cloud 现在支持客户端 IP 透传，使慢查询视图、数据库审计日志和 `INFORMATION_SCHEMA.PROCESSLIST` 表能够显示真实客户端 IP 地址，而不是负载均衡器（LB）IP。该功能有助于更准确地识别数据库请求的真实来源，便于排查和分析。

        目前，该功能为测试版，仅在 AWS 区域 `Frankfurt (eu-central-1)` 提供。

**控制台变更**

- 通过计划感知型支持选项，提升支持体验。

    [TiDB Cloud 控制台](https://tidbcloud.com/) 现在提供计划感知型支持选项，以提升所有订阅计划下的支持体验。更新内容包括：

    - **计划感知型支持跳转**：在集群概览页面，点击 **Get Support** 按钮会根据你的订阅计划跳转到最相关的资源。Basic 计划用户会跳转到 **Support Plan** 面板，付费计划用户会跳转到 **Support Portal**。
    - **优化 Help Center 菜单**：将帮助菜单项重命名为 **Support Options** 和 **Support Tickets**，更准确反映可用服务。新增提示，说明技术支持工单仅对付费计划开放。
    - **社区支持入口更清晰**：在 **Support Plan** 选项中，Slack 和 Discord 被明确标识为 Basic 计划用户的主要技术支持渠道。以下文档已优化，明确支持渠道政策和社区访问方式：[TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md)、[Connected Care Overview](/tidb-cloud/connected-care-overview.md) 和 [Connected Care Details](/tidb-cloud/connected-care-detail.md)。
    - **面向操作的 Support Plan UI**：重新设计 **Support Plan** 窗口，优先展示你当前订阅计划下可用的支持选项，而不是通用的计划对比。该变更帮助你快速识别基于当前计划的支持方式。

  详细信息请参见 [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md)。

## 2026 年 1 月 15 日

**通用变更**

- **TiDB Cloud Dedicated**

    - 新建 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群的默认 TiDB 版本从 [v8.5.4](https://docs.pingcap.com/tidb/stable/release-8.5.4/) 升级到 [v8.5.5](https://docs.pingcap.com/tidb/stable/release-8.5.5/)。
