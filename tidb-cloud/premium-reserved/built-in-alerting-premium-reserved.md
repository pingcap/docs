---
title: TiDB Cloud Premium Reserved Built-in Alerting
summary: Learn how to view alerts, edit alert rules, subscribe to notifications, and review built-in alert conditions for TiDB Cloud Premium Reserved.
---

# TiDB Cloud Premium Reserved Built-in Alerting

TiDB Cloud provides you with an easy way to view alerts, edit alert rules, and subscribe to alert notifications for your TiDB Cloud Premium Reserved instance.

> **Note:**
>
> TiDB Cloud Premium Reserved is currently in preview.

## View alerts

In TiDB Cloud, you can view both active and closed alerts on the **Alerts** page.

1. In the [TiDB Cloud console](https://tidbcloud.com/), navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page.

    > **Tip:**
    >
    > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

2. Click the name of the target TiDB Cloud Premium Reserved instance to go to its overview page.
3. Click **Alerts** in the left navigation pane.
4. The **Alerts** page displays the active alerts by default. You can view the information of each active alert, such as the alert name, trigger time, and duration.
5. To view closed alerts, click the **Status** drop-down list and select **Closed** or **All**.

## Edit alert rules

In TiDB Cloud, you can edit the alert rules by disabling or enabling the alerts or updating the alert threshold.

1. On the **Alerts** page, click **Edit Rules**.
2. Disable or enable alert rules as needed.
3. Click **Edit** to update the threshold of an alert rule.

    > **Tip:**
    >
    > Currently, TiDB Cloud provides limited capabilities for alert rule editing. Some alert rules do not support editing. If you would like to configure different trigger conditions or frequency, or have alerts automatically trigger actions in downstream services like [PagerDuty](https://www.pagerduty.com/docs/guides/datadog-integration-guide/), consider using a [third-party monitoring and alerting integration](/tidb-cloud/third-party-monitoring-integrations.md).

## Subscribe to alert notifications

In TiDB Cloud, you can subscribe to alert notifications via one of the following methods:

- [Email](/tidb-cloud/monitor-alert-email.md)
- [Slack](/tidb-cloud/monitor-alert-slack.md)
- [Zoom](/tidb-cloud/monitor-alert-zoom.md)
- [Flashduty](/tidb-cloud/monitor-alert-flashduty.md)
- [PagerDuty](/tidb-cloud/monitor-alert-pagerduty.md)
- [Webhook](/tidb-cloud/monitor-alert-webhook.md)
- [Lark](/tidb-cloud/monitor-alert-lark.md)

## TiDB Cloud built-in alert conditions

The following table provides the TiDB Cloud built-in alert conditions and the corresponding recommended actions.

> **Note:**
>
> - While these alert conditions do not necessarily mean there is a problem, they are often early warning indicators of emerging issues. Therefore, taking the recommended action is advised.
> - You can edit the thresholds of the alerts on the TiDB Cloud console.
> - Some alert rules are disabled by default. You can enable them as needed.

TiDB Cloud provides different alert rules for each [TiDB Cloud plan](/tidb-cloud/select-cluster-tier.md), based on the [features](/tidb-cloud/features.md) available in that plan.

### Performance overview alerts for TiDB Cloud Premium Reserved

| Condition | Recommended Action |
| :--- | :--- |
| QPS drops by 80% | <ol><li>Check whether the drop is caused by increasing query latency.</li><li>Verify that your application is operating normally. If the drop is intentional, ignore this alert. If the drop is unintentional and you cannot identify the root cause, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) immediately.</li></ol> |
| Query P99 latency exceeds 200 ms | <ol><li>Investigate slow queries: go to the Slow Query page and filter by a recent time range to identify newly introduced or slower-running queries.</li><li>Review recent changes, such as application deployments, schema changes, or data import jobs, that might have affected traffic patterns.</li></ol>If you cannot identify the root cause, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) immediately. |
| Query P95 latency exceeds 200 ms | <ol><li>Investigate slow queries: go to the Slow Query page and filter by a recent time range to identify newly introduced or slower-running queries.</li><li>Review recent changes, such as application deployments, schema changes, or data import jobs, that might have affected traffic patterns.</li></ol>If you cannot identify the root cause, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) immediately. |
| Request error rate exceeds 10% | Review recent errors and the overall statement execution status for the cluster. |
| More than 20 SQL statements exceed a latency threshold of 256 ms within one minute | Check for recent schema or index changes. Review the slow query list in the TiDB Cloud console. It might take several minutes for the corresponding slow query records to appear. If you cannot identify the root cause, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md). |
| More than 20 SQL statements exceed a latency threshold of 512 ms within one minute | Check for recent schema or index changes. Review the slow query list in the TiDB Cloud console. It might take several minutes for the corresponding slow query records to appear. If you cannot identify the root cause, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md). |
| More than 20 SQL statements exceed a latency threshold of 4,096 ms within one minute | Check for recent schema or index changes. Review the slow query list in the TiDB Cloud console. It might take several minutes for the corresponding slow query records to appear. If you cannot identify the root cause, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md). |

### Changefeed alerts for TiDB Cloud Premium Reserved

| Condition | Recommended Action |
| :--- | :--- |
| The changefeed latency exceeds 600 seconds. | Check the changefeed status on the **Changefeed** page and **Changefeed Detail** page of the TiDB Cloud console, where you can find some error messages to help diagnose this issue. Possible reasons that can trigger this alert include:<ul><li>The overall traffic in the upstream has increased, causing the existing changefeed specification to be insufficient to handle it. If the traffic increase is temporary, the changefeed latency will automatically recover after the traffic returns to normal. If the traffic increase is continuous, you need to scale up the changefeed.</li><li>The downstream or network is abnormal. In this case, resolve this abnormality first.</li><li>Tables lack indexes if the downstream is RDS, which might cause low write performance and high latency. In this case, you need to add the necessary indexes to the upstream or downstream.</li></ul>If the problem cannot be fixed from your side, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) for further assistance. |
| The changefeed status is `FAILED`. | Check the changefeed status on the **Changefeed** page and **Changefeed Detail** page of the TiDB Cloud console, where you can find some error messages to help diagnose this issue. If the problem cannot be fixed from your side, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) for further assistance. |
| The changefeed status is `WARNING`. | Check the changefeed status on the **Changefeed** page and **Changefeed Detail** page of the TiDB Cloud console, where you can find some error messages to help diagnose this issue. If the problem cannot be fixed from your side, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) for further assistance. |

### Resource usage alerts for TiDB Cloud Premium Reserved

For TiDB and TiProxy, the CPU and memory alerts are triggered only when the instance cannot add more nodes automatically. This condition is met when Auto Scaling is off or when the current node count has reached the maximum. TiKV and TiFlash do not support automatic scaling, so their alerts do not include this condition. The Max CPU and Max memory alerts target a single node and are unconditional.

| Condition | Recommended Action |
| :--- | :--- |
| TiDB CPU utilization exceeds 80% for 10 minutes, and no more TiDB nodes can be added automatically | Increase **Maximum nodes** in **Update Capacity**, turn on Auto Scaling, or add nodes manually. If CPU utilization is high while QPS is stable, check for slow queries or a hot spot. |
| TiDB memory utilization exceeds 70% for 10 minutes, and no more TiDB nodes can be added automatically | Check for slow queries or long-running transactions that hold memory. To scale up the node spec, turn off Auto Scaling, change the spec, then turn Auto Scaling back on. |
| TiProxy CPU utilization exceeds 80% for 10 minutes, and no more TiProxy nodes can be added automatically | Increase **Maximum nodes** in **Update Capacity**, turn on Auto Scaling, or add nodes manually. Check whether the connection count or TLS handshakes increased unexpectedly. |
| TiProxy memory utilization exceeds 70% for 10 minutes, and no more TiProxy nodes can be added automatically | Check the connection count of each TiProxy node. To scale up the node spec, turn off Auto Scaling, change the spec, then turn Auto Scaling back on. |
| TiKV CPU utilization exceeds 80% for 10 minutes | Add TiKV nodes or scale up the node spec. If CPU utilization is high while QPS is stable, check for hot regions or inefficient queries. |
| TiKV memory utilization exceeds 70% for 10 minutes | Add TiKV nodes or scale up the node spec. Check for large scans or long-running compaction. |
| TiFlash CPU utilization exceeds 80% for 10 minutes | Add TiFlash nodes or scale up the node spec. Check which analytical queries consume the most TiFlash CPU. |
| TiFlash memory utilization exceeds 70% for 10 minutes | Add TiFlash nodes or scale up the node spec. Check whether a large number of data scans are running. |
| Logical storage utilization exceeds 70% of the capacity supported by the current TiKV topology for 10 minutes | Add TiKV nodes to raise the supported capacity, or clean up data that is no longer needed. Physical disks are expanded automatically and do not change the bill, so expanding a disk does not raise this limit. |
| Max CPU utilization across TiDB nodes exceeds 80% for 10 minutes | Check for a hot spot or unbalanced traffic across TiDB nodes. If the load is expected, add TiDB nodes or scale up the node spec. |
| Max memory utilization across TiDB nodes exceeds 70% for 10 minutes | Check for a hot spot or long-running queries holding memory on a single TiDB node. If the usage is expected, scale up the TiDB node spec. |
| Max CPU utilization across TiProxy nodes exceeds 80% for 10 minutes | Check for uneven connection distribution or a hot spot across TiProxy nodes. If the load is expected, add TiProxy nodes or scale up the node spec. |
| Max memory utilization across TiProxy nodes exceeds 70% for 10 minutes | Check whether connections are concentrated on a single TiProxy node. If the usage is expected, scale up the TiProxy node spec. |
| Max CPU utilization across TiKV nodes exceeds 80% for 10 minutes | Check for hot regions or unbalanced load across TiKV nodes. If the load is expected, add TiKV nodes or scale up the node spec. |
| Max memory utilization across TiKV nodes exceeds 70% for 10 minutes | Check for a hot spot or large scans on a single TiKV node. If the usage is expected, add TiKV nodes or scale up the TiKV node spec. |
| Max CPU utilization across TiFlash nodes exceeds 80% for 10 minutes | Check whether analytical queries are concentrated on a single TiFlash node. If the load is expected, add TiFlash nodes or scale up the node spec. |
| Max memory utilization across TiFlash nodes exceeds 70% for 10 minutes | Check whether large scans are concentrated on a single TiFlash node. If the usage is expected, add TiFlash nodes or scale up the node spec. |

> **Note:**
>
> - The TiDB, TiProxy, TiKV, TiFlash, and logical storage utilization alerts are enabled by default. The Max CPU and Max memory alerts are disabled by default. You can enable or disable alerts and change their thresholds on the **Edit Rules** page.
> - TiFlash alerts are not available if TiFlash is not enabled for your instance.
