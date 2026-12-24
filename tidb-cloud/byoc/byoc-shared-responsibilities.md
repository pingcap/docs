---
title: TiDB Cloud BYOC 的共享责任
summary: 了解 PingCAP 和客户如何共同分担管理和保护 TiDB Cloud BYOC 环境的责任。
---

# TiDB Cloud BYOC 的共享责任

TiDB Cloud BYOC（Bring Your Own Cloud）采用共享责任模型。PingCAP 和客户共同协作，管理并保护 BYOC 环境。

下表概述了 PingCAP 与客户之间的责任分工。

## 云基础设施管理 {#cloud-infrastructure-management}

| 任务 | PingCAP | 客户 |
|:---|:---:|:---:|
| 准备云账户 | | ✔ |
| 管理云资源配额 | | ✔ |
| 配置网络连接 | ✔ | ✔ |
| 预配和管理基础设施 | ✔ | ✔ |
| 管理 Kubernetes 集群 | ✔ | |
| 预配 TiDB 实例 | ✔ | ✔ |

## 维护与安全 {#maintenance-and-security}

| 任务 | PingCAP | 客户 |
|:---|:---:|:---:|
| 升级数据库软件 | ✔ | |
| 修补数据库软件漏洞 | ✔ | |
| 管理基础设施安全 | ✔ | ✔ |
| 管理资源容量 | ✔ | ✔ |

## 访问控制 {#access-control}

| 任务 | PingCAP | 客户 |
|:---|:---:|:---:|
| 管理云 IAM 角色和权限 | ✔ | ✔ |
| 管理数据库用户和权限 | | ✔ |
| 实现访问控制和审计 | ✔ | ✔ |

## 数据保护与可用性 {#data-protection-and-availability}

| 任务 | PingCAP | 客户 |
|:---|:---:|:---:|
| 管理数据加密 | ✔ | ✔ |
| 管理备份与恢复 | ✔ | ✔ |
| 维护高可用 | ✔ | ✔ |
| 管理容灾 | ✔ | ✔ |

## 监控与技术支持 {#monitoring-and-technical-support}

| 任务 | PingCAP | 客户 |
|:---|:---:|:---:|
| 监控数据库健康状态 | ✔ | ✔ |
| 管理日志记录和审计 | ✔ | ✔ |
| 调查并排查问题 | ✔ | ✔ |
| 管理紧急访问 | ✔ | ✔ |