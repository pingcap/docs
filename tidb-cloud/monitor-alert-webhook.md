---
title: Webhook経由で購読する
summary: 汎用webhook を介してアラート通知を受信し、TiDB クラスターを監視する方法を学びます。
---

# Webhook経由で購読する

TiDB Cloud では、[汎用webhook](/tidb-cloud/monitor-alert-webhook.md)、[メール](/tidb-cloud/monitor-alert-email.md)、[Slack](/tidb-cloud/monitor-alert-slack.md)、[Zoom](/tidb-cloud/monitor-alert-zoom.md)、[Flashduty](/tidb-cloud/monitor-alert-flashduty.md)、および [PagerDuty](/tidb-cloud/monitor-alert-pagerduty.md) を通じて、アラート通知を簡単に購読できます。このドキュメントでは、汎用webhook を介してアラート通知を購読する方法について説明します。

> **Note:**
>
> 現在、アラート購読は [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) インスタンス、[TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) インスタンス、および [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) クラスターで利用できます。

## 前提条件 {#prerequisites}

- webhook経由での購読機能は、**Enterprise** または **Premium** サポートプランを契約している組織でのみ利用できます。

- アラート通知の受信先となるプラットフォームの webhook URL が必要です（たとえば、Telegram、Microsoft Teams、または JSON ペイロード付きの HTTP POST リクエストを受け付ける独自のオンコールシステムなど）。現在、TiDB Cloud はリクエストヘッダーやペイロード形式のカスタマイズをサポートしていません。ペイロード形式については、[Webhook ペイロード](#webhook-payload) を参照してください。

<CustomContent plan="dedicated">

- TiDB Cloud のアラート通知を購読するには、組織に対する `Organization Owner` アクセス、または TiDB Cloud 内の対象プロジェクトに対する `Project Owner` アクセスが必要です。

</CustomContent>

<CustomContent plan="essential,premium">

- TiDB Cloud のアラート通知を購読するには、組織に対する `Organization Owner` アクセス、または TiDB Cloud 内の対象インスタンスに対する `Project Owner` または `Instance Manager` アクセスが必要です。

</CustomContent>

## アラート通知を購読する {#subscribe-to-alert-notifications}

アラート通知の購読は、[TiDB Cloud プラン](/tidb-cloud/select-cluster-tier.md)によって異なります。

<CustomContent plan="dedicated">

{{{ .dedicated }}} クラスターのアラート通知を購読するには、次の手順を実行します。

> **Tip:**
>
> {{{ .dedicated }}} では、アラートの購読は現在のプロジェクト内のすべてのアラートに対して適用されます。プロジェクト内に複数の {{{ .dedicated }}} クラスターがある場合でも、購読は一度だけで済みます。

1. [TiDB Cloudコンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、**Project view** タブをクリックします。
2. プロジェクトビューで対象のプロジェクトを見つけ、プロジェクトの <MDSvgIcon name="icon-project-settings" /> をクリックします。
3. 左側のナビゲーションペインで、**Project Settings** の下にある **Alert Subscription** をクリックします。
4. **Alert Subscription** ページで、右上の **Add Subscriber** をクリックします。
5. **Subscriber Type** ドロップダウンリストから **Webhook** を選択します。
6. **Name** フィールドに名前を入力し、**Webhook URL** フィールドに webhook URL を入力します。
7. **Save** をクリックします。バックエンドで接続テストが実行され、保存されます。 

    テストに失敗した場合は、エラーメッセージが表示されます。メッセージに従って問題をトラブルシューティングし、接続を再試行してください。

または、対象の {{{ .dedicated }}} クラスターの **Alert** ページ右上にある **Subscribe** をクリックすることもできます。すると、**Alert Subscription** ページに移動します。

</CustomContent>

<CustomContent plan="essential">

> **Tip:**
>
> {{{ .essential }}} では、アラートの購読は現在のインスタンス内のすべてのアラートに対して適用されます。複数の {{{ .essential }}} インスタンスがある場合は、各インスタンスごとに個別に購読する必要があります。

1. [TiDB Cloudコンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、対象の {{{ .essential }}} インスタンス名をクリックして概要ページに移動します。
2. 左側のナビゲーションペインで、**Settings** > **Alert Subscription** をクリックします。
3. **Alert Subscription** ページで、右上の **Add Subscriber** をクリックします。
4. **Subscriber Type** ドロップダウンリストから **Webhook** を選択します。
5. **Name** フィールドに名前を入力し、**Webhook URL** フィールドに webhook URL を入力します。
6. **Save** をクリックします。バックエンドで接続テストが実行され、保存されます。

    テストに失敗した場合は、エラーメッセージが表示されます。メッセージに従って問題をトラブルシューティングし、接続を再試行してください。

または、対象の {{{ .essential }}} インスタンスの **Alert** ページ右上にある **Subscribe** をクリックすることもできます。すると、**Alert Subscription** ページに移動します。

</CustomContent>

<CustomContent plan="premium">

> **Tip:**
>
> {{{ .premium }}} では、アラートの購読は現在のインスタンス内のすべてのアラートに対して適用されます。複数の {{{ .premium }}} インスタンスがある場合は、各インスタンスごとに個別に購読する必要があります。

1. [TiDB Cloudコンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、対象の {{{ .premium }}} インスタンス名をクリックして概要ページに移動します。
2. 左側のナビゲーションペインで、**Settings** > **Alert Subscription** をクリックします。
3. **Alert Subscription** ページで、右上の **Add Subscriber** をクリックします。
4. **Subscriber Type** ドロップダウンリストから **Webhook** を選択します。
5. **Name** フィールドに名前を入力し、**Webhook URL** フィールドに webhook URL を入力します。
6. **Save** をクリックします。バックエンドで接続テストが実行され、保存されます。 

    テストに失敗した場合は、エラーメッセージが表示されます。メッセージに従って問題をトラブルシューティングし、接続を再試行してください。

または、対象の {{{ .premium }}} インスタンスの **Alert** ページ右上にある **Subscribe** をクリックすることもできます。すると、**Alert Subscription** ページに移動します。

</CustomContent>

アラート条件が変わらない場合、アラートは 3時間ごとに通知を送信します。

## Webhook ペイロード {#webhook-payload}

TiDB Cloud は、各アラート通知を JSON ボディを含む HTTP `POST` リクエストとして webhook URL に送信します。ペイロード構造は [Alertmanager webhook format](https://prometheus.io/docs/alerting/latest/configuration/#webhook_config) に似ています。TiDB Cloud から送信されるフィールドについては、[ペイロードのフィールド](#payload-fields) を参照してください。

### エンドポイントの要件 {#endpoint-requirements}

- webhook URL は `http` または `https` を使用し、パブリックインターネットからアクセス可能で、255 文字以内である必要があります。
- webhook URL にユーザー名またはパスワードを含めることはできません。
- エンドポイントは 15 秒以内に `2xx` ステータスコードを返す必要があります。リダイレクトは追跡されません。

### ペイロードのフィールド {#payload-fields}

| フィールド | 型 | 説明 |
|:---|:---|:---|
| `receiver` | String | レシーバー名。値は常に `webhook` です。 |
| `status` | String | アラートのステータス。有効な値は `firing` と `resolved` です。 |
| `alerts` | Array | アラートのリスト。各リクエストにはちょうど 1 つのアラートが含まれます。 |
| `alerts[].status` | String | アラートのステータス。`status` と同じです。 |
| `alerts[].labels.cluster` | String | クラスターまたはインスタンスの名前。 |
| `alerts[].labels.severity` | String | アラートの重大度。`critical`、`warning`、`info` などがあります。 |
| `alerts[].labels.project` | String | プロジェクトの名前。TiDB Cloud Dedicated クラスターでのみ使用できます。 |
| `alerts[].annotations.alertname` | String | アラートのタイトル。 |
| `alerts[].annotations.message` | String | アラートの詳細。値には HTML タグが含まれる場合があります。 |
| `alerts[].startsAt` | String | アラートがトリガーされた時刻。RFC 3339 形式です。 |
| `alerts[].endsAt` | String | アラートが解決された時刻。RFC 3339 形式です。`status` が `resolved` の場合にのみ使用できます。 |
| `groupKey` | String | アラートの識別子。同じアラートの通知は同じ値を共有します。省略可能です。 |
| `groupLabels` | Object | `project` を除き、`alerts[].labels` と同じです。 |
| `commonLabels` | Object | `project` を除き、`alerts[].labels` と同じです。 |
| `commonAnnotations` | Object | `message` を除き、`alerts[].annotations` と同じです。 |
| `dryRun` | Boolean | リクエストが接続テストかどうか。テスト通知でのみ使用でき、値は `true` です。 |

### ペイロードの例 {#payload-example}

次の例は TiDB Cloud Dedicated クラスターのものです。TiDB Cloud Essential または Premium インスタンスのペイロードには `project` フィールドは含まれません。

```json
{
  "receiver": "webhook",
  "status": "firing",
  "alerts": [
    {
      "status": "firing",
      "labels": {
        "cluster": "Cluster0",
        "severity": "warning",
        "project": "default project"
      },
      "annotations": {
        "alertname": "Total TiKV CPU usage is too high",
        "message": "The total CPU usage of TiKV nodes in cluster Cluster0 has exceeded 80% for 10 minutes."
      },
      "startsAt": "2026-10-10T08:00:00Z"
    }
  ],
  "groupKey": "a1b2c3d4e5f60718",
  "groupLabels": {
    "cluster": "Cluster0",
    "severity": "warning"
  },
  "commonLabels": {
    "cluster": "Cluster0",
    "severity": "warning"
  },
  "commonAnnotations": {
    "alertname": "Total TiKV CPU usage is too high"
  }
}
```

### 通知の動作 {#notification-behavior}

- アラートがトリガーされると、TiDB Cloud は `status` を `firing` に設定した通知を送信します。アラート条件が変わらない場合、通知は 3 時間ごとに再送信されます。
- アラートが解決されると、TiDB Cloud は `status` を `resolved` に設定した通知を送信します。
- ネットワークエラーによりリクエストが失敗した場合、またはエンドポイントが `429` または `5xx` を返した場合、TiDB Cloud はリクエストを最大 2 回再試行します。エンドポイントが同じ通知を複数回受信する可能性があります。
- webhook サブスクライバーを保存すると、TiDB Cloud は `dryRun` を `true` に設定したテスト通知を送信します。サブスクライバーはテストが成功した場合にのみ保存されます。

## アラート通知の購読を解除する {#unsubscribe-from-alert-notifications}

アラート通知の受信を停止したい場合は、次の手順を実行します。手順は [TiDB Cloud プラン](/tidb-cloud/select-cluster-tier.md)によって異なります。

<CustomContent plan="dedicated">

1. [TiDB Cloudコンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、**Project view** タブをクリックします。
2. プロジェクトビューで対象のプロジェクトを見つけ、プロジェクトの <MDSvgIcon name="icon-project-settings" /> をクリックします。
3. 左側のナビゲーションペインで、**Project Settings** の下にある **Alert Subscription** をクリックします。
4. **Alert Subscription** ページで、削除する対象購読者の行を見つけ、**...** > **Unsubscribe** をクリックします。
5. **Unsubscribe** をクリックして、購読解除を確定します。

</CustomContent>

<CustomContent plan="essential">

1. [TiDB Cloudコンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、対象の {{{ .essential }}} インスタンス名をクリックして概要ページに移動します。
2. 左側のナビゲーションペインで、**Settings** > **Alert Subscription** をクリックします。
3. **Alert Subscription** ページで、削除する対象購読者の行を見つけ、**...** > **Unsubscribe** をクリックします。
4. **Unsubscribe** をクリックして、購読解除を確定します。

</CustomContent>

<CustomContent plan="premium">

1. [TiDB Cloudコンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、対象の {{{ .premium }}} インスタンス名をクリックして概要ページに移動します。
2. 左側のナビゲーションペインで、**Settings** > **Alert Subscription** をクリックします。
3. **Alert Subscription** ページで、削除する対象購読者の行を見つけ、**...** > **Unsubscribe** をクリックします。
4. **Unsubscribe** をクリックして、購読解除を確定します。

</CustomContent>
