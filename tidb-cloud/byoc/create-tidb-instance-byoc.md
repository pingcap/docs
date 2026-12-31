---
title: 创建一个 {{{ .byoc }}} 实例
summary: 了解如何创建一个 {{{ .byoc }}} 实例。
---

# 创建一个 {{{ .byoc }}} 实例

本文档介绍如何在 [TiDB Cloud console](https://tidbcloud.com/) 中创建一个 {{{ .byoc }}} 实例。

TiDB Cloud BYOC（Bring Your Own Cloud）将控制面保留在 TiDB Cloud 中，同时将数据面部署在你自己的云账户中。在创建 BYOC 实例之前，你的组织必须完成 BYOC onboarding，并准备好目标云环境。

在 TiDB Cloud BYOC 中，资源池为 BYOC 实例提供底层物理资源、网络和容量。在创建 BYOC 实例之前，你必须在目标云服务商和 Region 中拥有一个处于活动状态的资源池。

> **Note:**
>
> 如需了解如何创建 {{{ .premium }}} 实例，请参见 [创建一个 {{{ .premium }}} 实例](/tidb-cloud/premium/create-tidb-instance-premium.md)。

## 开始之前 {#before-you-begin}

如果你还没有 TiDB Cloud 账户，请点击[这里](https://tidbcloud.com/signup)注册账户。

在创建 BYOC 实例之前，请确保满足以下要求：

- 你拥有创建 TiDB Cloud 资源所需的组织或项目角色。
- 你的组织已完成目标云服务商和 Region 的 BYOC 前置配置，包括所需的云账户权限。对于 AWS，这包括 TiDB Cloud 在你的 AWS 账户中部署和管理 BYOC 资源所需的 IAM 角色。
- 在你希望部署 BYOC 实例的云服务商和 Region 中，已存在一个处于活动状态的资源池。

如果你的 BYOC 环境尚未准备就绪，**Create Resource** 页面中不会显示 **Bring Your Own Cloud** 页签。要为你的组织启用 BYOC，请联系你的 TiDB Cloud 账户团队或 [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md)。

如果没有可用的合适资源池，`Organization Owner` 可以通过 **BYOC Management** > **Resource Pools** 或在实例创建流程中创建资源池。其他角色无法创建资源池。更多信息，请参见 [创建资源池](/tidb-cloud/byoc/create-resource-pool-byoc.md)。

## 步骤 {#steps}

如果你拥有所需权限，可以按如下方式创建一个 {{{ .byoc }}} 实例：

1. 在 [TiDB Cloud console](https://tidbcloud.com/tidbs) 中，进入 [**My TiDB**](https://tidbcloud.com/tidbs) 页面，然后点击右上角的 **Create Resource**。

2. 在 **Create Resource** 页面上，点击 **Bring Your Own Cloud** 页签。

3. 确认已选择 **BYOC** 作为你的套餐。

    BYOC 由 TiDB X 提供支持，专为大规模生产工作负载设计。它允许你在自己的云账户中运行数据面，同时使用 TiDB Cloud 实现自动化运维、弹性扩展和企业级安全性。

4. 在 **Basic Settings** 区域，为你的 {{{ .byoc }}} 实例输入名称，然后选择你希望托管实例的云服务商和 Region。

5. （可选）如需将此 {{{ .byoc }}} 实例归入某个项目以便管理，请为该实例选择目标项目。

6. 在 **Resource Pool** 区域，选择一个处于活动状态的资源池。

    仅显示与所选云服务商和 Region 匹配且状态为 **Active** 的资源池。如果没有可用的合适资源池，并且你是 `Organization Owner`，请点击 **Create Resource Pool** 创建一个资源池。资源池变为活动状态后，会自动为新实例选中该资源池。

    检查资源池是否具有足够的可用 vCPU 容量来承载你的实例。

7. 在 **Nodes Configuration** 区域，配置 TiDB 和 TiProxy 节点。

    | 组件 | 设置 | 说明 |
    |---|---|---|
    | TiDB | **vCPU, RAM** | 分配给每个 TiDB 节点的计算和内存资源。 |
    | TiDB | **Min nodes** | TiDB 节点的最小数量。创建实例时会按此数量分配节点。 |
    | TiDB | **Max nodes** | 实例扩容时允许的最大 TiDB 节点数。该值必须大于或等于 **Min nodes**。 |
    | TiProxy | **vCPU, RAM** | 分配给每个 TiProxy 节点的计算和内存资源。 |
    | TiProxy | **Nodes** | TiProxy 节点的数量。默认值为两个节点。 |

    TiDB 会根据工作负载需求，在配置的最小值和最大值之间自动调整节点数量，但受 **Pool vCPU Limit** 约束。你可以手动修改 TiDB 节点规格。TiProxy 使用固定的节点数量，你可以手动修改。

    初始 vCPU 需求按如下方式计算。

    **实例初始所需的 vCPU 数 = 每个 TiDB 节点的 vCPU 数 × Min nodes + 每个 TiProxy 节点的 vCPU 数 × Nodes**

    仅当实例的初始 vCPU 需求在 **Pool vCPU Limit** 范围内时，才能创建该实例。

8. 对于 {{{ .byoc }}} 实例，高可用模式继承自所选资源池。如果资源池使用区域级高可用，实例也使用区域级高可用；如果资源池使用可用区级高可用，实例也使用可用区级高可用。创建 BYOC 实例时，你无法配置高可用模式。更多信息，请参见 [TiDB Cloud BYOC 架构](/tidb-cloud/architecture-concepts.md#tidb-cloud-byoc)。

9. 在 **Summary** 中检查节点配置，然后点击 **Create**。

    实例创建过程随即开始。预配时间可能因你选择的 Region、容量和云服务商而异。

## 查看节点配置 {#view-the-node-configuration}

1. 在 [TiDB Cloud console](https://tidbcloud.com/) 中，进入 **My TiDB**，然后点击你的 BYOC 实例名称。
2. 在 **Overview** 页面，查看 **Capacity** 部分。

该部分会显示以下配置：

- **TiDB** — 每个节点的 vCPU 和 RAM、最小节点数以及最大节点数。
- **TiProxy** — 每个节点的 vCPU 和 RAM，以及已配置的节点数。

## 修改节点配置 {#update-the-node-configuration}

你可以修改 TiDB 节点规格、最小和最大节点数，以及 TiProxy 节点规格和节点数。

1. 在实例的 **Overview** 页面中，点击 **Capacity** 部分中的 **Update**。
2. 在 **Update Capacity** 页面中，修改 **Nodes Configuration** 下的设置：
    - 对于 **TiDB**，选择 **vCPU, RAM** 并配置 **Min nodes** 和 **Max nodes**。**Max nodes** 必须大于或等于 **Min nodes**。
    - 对于 **TiProxy**，选择 **vCPU, RAM** 并配置 **Nodes**。
3. 在 **Summary** 中检查配置，然后点击 **Update Capacity**。
4. 当实例返回 **Active** 状态后，在 **Capacity** 部分验证配置。

提高 TiDB 节点规格或增加最小节点数可能需要额外的 vCPU。调高 **Max nodes** 后，实例可以在负载增加时自动添加更多 TiDB 节点。

仅当修改后的 vCPU 使用量保持在 **Pool vCPU Limit** 范围内时，才能修改节点配置。

## 后续操作 {#what-s-next}

创建 BYOC 实例后，你可以执行以下操作：

- 如果尚未配置实例的 root 密码，请设置或重置该密码。
- 配置从你的应用环境到实例端点的网络访问。
- 从你的应用程序或 SQL 客户端连接到该实例。