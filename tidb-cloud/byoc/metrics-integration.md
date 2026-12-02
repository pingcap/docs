---
title: 将 TiDB Cloud BYOC 与 Prometheus 和 Grafana 集成
summary: 了解如何将 Grafana 连接到 TiDB Cloud BYOC 的 metrics 端点，并导入仪表板以监控实例和资源池。
---

# 将 TiDB Cloud BYOC 与 Prometheus 和 Grafana 集成

TiDB Cloud BYOC 会在你的云环境中提供一个与 Prometheus 兼容的 metrics 端点。你可以将 Grafana 直接连接到该端点，以监控你的 BYOC 实例和资源池。

单个 Prometheus 数据源即可访问实例、资源池和基础设施指标。本文介绍如何为 AWS 上的部署配置网络连通性、在 Grafana 中添加数据源，以及导入 BYOC 仪表板。

## 前提条件 {#prerequisites}

开始之前，请确保你具备以下条件：

- 一个运行版本为 10 或更高版本的 Grafana 实例。建议使用 11.3.1 或更高版本。
- 具备查看承载 BYOC 部署的账户和 Region 中负载均衡器的 AWS 权限，包括 `elasticloadbalancing:DescribeLoadBalancers`。
- 如果尚未配置网络连通性，还需要具备配置相关 VPC peering 或 PrivateLink 资源、路由表、安全组和网络 ACL 的 AWS 权限。
- 你的 Grafana 环境能够通过 TCP 端口 `443` 上的 HTTPS 访问 BYOC metrics 端点。

## 步骤 1：获取 metrics 端点 {#step-1-get-the-metrics-endpoint}

每个 AWS BYOC 部署 Region 都有一个区域级 metrics 读负载均衡器，其名称以前缀 `ngx-r-` 开头。你可以使用 AWS 控制台或 AWS CLI 查找其 DNS 名称。

请选择承载目标 BYOC 部署的 AWS 账户和 Region。你无需知道完整的负载均衡器名称。

<SimpleTab>
<div label="AWS Console">

1. 登录承载你的 BYOC 部署的 AWS 账户，并选择目标 AWS Region。
2. 打开 **EC2** 控制台。在导航窗格中，找到 **Load Balancing**，然后选择 **Load Balancers**。
3. 按名称筛选负载均衡器列表，并搜索前缀 `ngx-r-`。
4. 选择匹配的负载均衡器，并确认其状态为 **Active**。
5. 在 **Details** 部分中，复制 **DNS name**。在后续步骤中，将该值用作 `<metrics-ingress-host>`。

</div>
<div label="AWS CLI">

请确保已安装 AWS CLI，并已使用承载你的 BYOC 部署的账户凭证完成配置。

1. 设置 AWS CLI profile 和目标 Region：

    ```bash
    BYOC_AWS_PROFILE="<your-aws-profile>"
    BYOC_AWS_REGION="<aws-region>"
    ```

2. 列出名称以前缀 `ngx-r-` 开头的负载均衡器：

    ```bash
    aws elbv2 describe-load-balancers \
      --profile "${BYOC_AWS_PROFILE}" \
      --region "${BYOC_AWS_REGION}" \
      --query "LoadBalancers[?starts_with(LoadBalancerName, 'ngx-r-')].[LoadBalancerName,DNSName,State.Code]" \
      --output table
    ```

3. 找出你的 BYOC 部署对应的负载均衡器，并确认其状态为 `active`。
4. 复制其 `DNSName` 值。在后续步骤中，将该值用作 `<metrics-ingress-host>`。

</div>
</SimpleTab>

如果没有返回匹配的负载均衡器，请验证 AWS 账户、Region 以及你是否具有查看负载均衡器的权限。

如果列出了多个匹配的负载均衡器，请结合它们的 VPC ID 和部署信息来识别正确的负载均衡器，或者请你的 BYOC 管理员协助确认。

## 步骤 2：配置网络连通性 {#step-2-configure-network-connectivity}

你的 Grafana 环境必须能够解析 metrics 端点的 DNS 名称，并通过 TCP 端口 `443` 上的 HTTPS 访问该端点。

请仅允许受信任的监控环境访问 metrics 端点。配置安全组和网络连通性时，只允许所需的监控流量，不要将该端点暴露到公共互联网。

### 同一 VPC {#same-vpc}

如果 Grafana 和 BYOC 可观测性（O11Y）端点位于同一个 VPC 中：

- 允许 Grafana 向 metrics 端点发起 TCP `443` 出站流量。
- 确保网络 ACL 允许请求流量和返回流量。

### 跨 VPC：相同或不同 AWS 账户 {#cross-vpc-same-or-different-aws-accounts}

请选择以下连接方式之一：

- **VPC Peering**：在 Grafana 所在 VPC 与承载 BYOC metrics 端点的 VPC 之间建立对等连接。修改两侧的路由表，以允许相关子网之间的流量通信。
- **AWS PrivateLink**：使用私有端点连接访问 BYOC metrics 服务。对于具有严格网络隔离要求的环境，推荐使用此选项。

无论使用哪种方式，都请确保：

- 你的 Grafana 环境能够将 metrics 端点 DNS 名称解析为可通过已配置连接访问的地址。
- 安全组允许所需的 HTTPS 出站流量。
- 网络 ACL 允许请求流量和返回流量。

在默认的 PingCAP 托管 BYOC 配置中，你无需修改 O11Y 侧托管的 ingress 安全组。

## 步骤 3：验证连通性 {#step-3-verify-connectivity}

在配置 Grafana 数据源之前，请先在 Grafana 主机或其运行时环境中执行以下命令。

1. 验证 DNS 解析：

    ```bash
    nslookup <metrics-ingress-host>
    ```

    确认该名称能够解析为你的 Grafana 环境可访问的地址。

2. 验证 metrics 读端点：

    ```bash
    curl -sS -G \
      "https://<metrics-ingress-host>/multitenant/metrics/api/v1/query" \
      --data-urlencode 'query=count(tidb_server_maxprocs) by (component)'
    ```

    请求成功时会返回 HTTP `200`，以及一个与 Prometheus 兼容、包含 `"status": "success"` 的 JSON 响应。若 `result` 为空，表示该查询未匹配到任何 metric 序列，并不表示网络连接失败。

如果 DNS 解析或请求失败，请先检查网络连接、路由表、安全组和网络 ACL，然后再继续。

## 步骤 4：在 Grafana 中添加 Prometheus 数据源 {#step-4-add-a-prometheus-data-source-in-grafana}

1. 在 Grafana 中，进入 **Connections** > **Data sources** > **Add data source**。
2. 选择 **Prometheus**。
3. 为该数据源输入一个名称。
4. 将 Prometheus server URL 设置为：

    ```text
    https://<metrics-ingress-host>/multitenant/metrics
    ```

5. 点击 **Save & test**。确认 Grafana 报告该数据源工作正常。
6. 打开 **Explore**，选择新建的数据源，并运行以下查询：

    ```promql
    count(tidb_server_maxprocs) by (component)
    ```

    查看返回的序列，以验证 Grafana 能够获取指标。

## 步骤 5：导入 BYOC 仪表板 {#step-5-import-the-byoc-dashboards}

BYOC 仪表板 JSON 模板包含预定义的面板、查询和过滤器。将它们导入 Grafana 后，你无需手动逐个创建面板即可查看指标。

这两个模板都使用在步骤 4 中配置的 Prometheus 数据源。

| 仪表板 | 说明 | 下载 |
|:---|:---|:---|
| 实例仪表板 | 显示单个 BYOC 实例的指标。使用 **Instance ID** 过滤器选择要监控的实例。 | [实例仪表板 JSON](https://github.com/pingcap/docs/blob/release-8.5/tidb-cloud/byoc/metrics-dashboard-instance.json) |
| 资源池仪表板 | 显示资源池指标。使用 **Resource Pool ID** 过滤器选择要监控的资源池。 | [资源池仪表板 JSON](https://github.com/pingcap/docs/blob/release-8.5/tidb-cloud/byoc/metrics-dashboard-resource-pool.json) |

导入仪表板的方法如下：

1. 使用下载链接打开对应的 JSON 文件，并将其原始内容保存为 `.json` 文件。
2. 在 Grafana 中，进入 **Dashboards** > **New** > **Import**。
3. 上传下载的 JSON 文件。
4. 当系统提示选择 **Prometheus** 数据源时，选择在步骤 4 中创建的数据源。
5. 点击 **Import**。
6. 选择目标 **Instance ID** 或 **Resource Pool ID**，并选择一个时间范围以查看指标。

如有需要，请重复这些步骤以导入另一个仪表板。你无需手动修改任一模板中的数据源 UID。

你还可以通过添加或删除面板以及调整显示选项，自定义已导入的仪表板。

## 故障排查 {#troubleshooting}

### Grafana 无法连接到 metrics 端点 {#grafana-cannot-connect-to-the-metrics-endpoint}

请验证 Grafana 环境能够解析该端点的 DNS 名称，并且 HTTPS 流量可以到达该端点。对于跨 VPC 连接，请检查 VPC peering 或 PrivateLink 配置、适用的路由表、安全组以及网络 ACL。

### 仪表板未显示数据 {#the-dashboard-shows-no-data}

- 确认仪表板使用了正确的 Prometheus 数据源。
- 选择正确的 **Instance ID** 或 **Resource Pool ID**。
- 选择目标实例或资源池处于运行状态的时间范围。
- 使用 **Explore** 检查数据源是否返回指标。

如果你仍无法解决问题，请联系 [TiDB Cloud 支持](/tidb-cloud/tidb-cloud-support.md)。