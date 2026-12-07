---
title: TiDB Cloud BYOC を Prometheus および Grafana と統合する
summary: Grafana を TiDB Cloud BYOC のメトリクスエンドポイントに接続し、ダッシュボードをインポートしてインスタンスとリソースプールを監視する方法を学びます。
---

# TiDB Cloud BYOC を Prometheus および Grafana と統合する

TiDB Cloud BYOC は、クラウド環境内で Prometheus 互換のメトリクスエンドポイントを提供します。Grafana をこのエンドポイントに直接接続して、BYOC インスタンスとリソースプールを監視できます。

単一の Prometheus データソースで、インスタンス、リソースプール、インフラストラクチャのメトリクスにアクセスできます。このドキュメントでは、ネットワーク接続の設定、Grafana でのデータソースの追加、および AWS 上のデプロイ向けに BYOC ダッシュボードをインポートする方法について説明します。

## 前提条件 {#prerequisites}

開始する前に、以下を確認してください。

- バージョン 10 以降で稼働している Grafana インスタンス。バージョン 11.3.1 以降を推奨します。
- BYOC デプロイをホストしているアカウントおよびリージョン内のロードバランサーを表示するための AWS 権限（`elasticloadbalancing:DescribeLoadBalancers` を含む）。
- ネットワーク接続がまだ設定されていない場合は、関連する VPC ピアリングまたは PrivateLink リソース、ルートテーブル、セキュリティグループ、およびネットワーク ACL を設定するための AWS 権限。
- Grafana 環境から、TCP ポート `443` の HTTPS 経由で BYOC メトリクスエンドポイントにアクセスできるネットワーク接続。

## ステップ 1. メトリクスエンドポイントを取得する {#step-1-get-the-metrics-endpoint}

各 AWS BYOC デプロイリージョンには、名前が `ngx-r-` で始まるリージョン単位のメトリクス読み取り用ロードバランサーがあります。その DNS 名は、AWS コンソールまたは AWS CLI のいずれかを使用して確認できます。

対象の BYOC デプロイをホストしている AWS アカウントとリージョンを選択してください。ロードバランサーの完全な名前を把握している必要はありません。

<SimpleTab>
<div label="AWS Console">

1. BYOC デプロイをホストしている AWS アカウントにサインインし、対象の AWS リージョンを選択します。
2. **EC2** コンソールを開きます。ナビゲーションペインで、**Load Balancing** の下にある **Load Balancers** を選択します。
3. 名前でロードバランサー一覧をフィルタリングし、プレフィックス `ngx-r-` を検索します。
4. 一致するロードバランサーを選択し、その状態が **Active** であることを確認します。
5. **Details** セクションで **DNS name** をコピーします。以降の手順では、この値を `<metrics-ingress-host>` として使用します。

</div>
<div label="AWS CLI">

AWS CLI がインストールされており、BYOC デプロイをホストしているアカウントの認証情報で設定されていることを確認してください。

1. AWS CLI プロファイルと対象リージョンを設定します。

    ```bash
    BYOC_AWS_PROFILE="<your-aws-profile>"
    BYOC_AWS_REGION="<aws-region>"
    ```

2. 名前が `ngx-r-` で始まるロードバランサーを一覧表示します。

    ```bash
    aws elbv2 describe-load-balancers \
      --profile "${BYOC_AWS_PROFILE}" \
      --region "${BYOC_AWS_REGION}" \
      --query "LoadBalancers[?starts_with(LoadBalancerName, 'ngx-r-')].[LoadBalancerName,DNSName,State.Code]" \
      --output table
    ```

3. BYOC デプロイに対応するロードバランサーを特定し、その状態が `active` であることを確認します。
4. その `DNSName` の値をコピーします。以降の手順では、この値を `<metrics-ingress-host>` として使用します。

</div>
</SimpleTab>

一致するロードバランサーが返されない場合は、AWS アカウント、リージョン、およびロードバランサーの情報を取得する権限を確認してください。

一致するロードバランサーが複数表示される場合は、それらの VPC ID とデプロイ情報を使用して正しいものを特定するか、BYOC 管理者に確認を依頼してください。

## ステップ 2. ネットワーク接続を設定する {#step-2-configure-network-connectivity}

Grafana 環境は、メトリクスエンドポイントの DNS 名を解決でき、TCP ポート `443` の HTTPS 経由でそのエンドポイントにアクセスできる必要があります。

メトリクスエンドポイントには、信頼できる監視環境からのみアクセスできるようにしてください。必要な監視トラフィックのみを許可するようにセキュリティグループとネットワーク接続を設定し、エンドポイントをパブリックインターネットに公開しないでください。

### 同一 VPC {#same-vpc}

Grafana と BYOC observability (O11Y) エンドポイントが同じ VPC 内にある場合:

- Grafana からメトリクスエンドポイントへの送信 TCP `443` を許可します。
- ネットワーク ACL がリクエストと戻りトラフィックを許可していることを確認します。

### VPC 間接続: 同一または異なる AWS アカウント {#cross-vpc-same-or-different-aws-accounts}

以下の接続方法のいずれかを選択します。

- **VPC Peering**: Grafana VPC と BYOC メトリクスエンドポイントをホストする VPC の間でピアリングを確立します。関連するサブネット間のトラフィックを許可するように、両側のルートテーブルを更新します。
- **AWS PrivateLink**: プライベートエンドポイント接続を使用して BYOC メトリクスサービスにアクセスします。このオプションは、厳格なネットワーク分離要件がある環境に推奨されます。

どちらの方法でも、以下を確認してください。

- Grafana 環境が、設定した接続経由で到達可能なアドレスにメトリクスエンドポイントの DNS 名を解決できること。
- セキュリティグループが必要な送信 HTTPS トラフィックを許可していること。
- ネットワーク ACL がリクエストと戻りトラフィックを許可していること。

デフォルトの PingCAP 管理 BYOC セットアップでは、O11Y 側で管理される ingress セキュリティグループを変更する必要はありません。

## ステップ 3. 接続を確認する {#step-3-verify-connectivity}

Grafana のデータソースを設定する前に、Grafana ホストまたはそのランタイム環境から次のコマンドを実行してください。

1. DNS 解決を確認します。

    ```bash
    nslookup <metrics-ingress-host>
    ```

    名前が Grafana 環境から到達可能なアドレスに解決されることを確認します。

2. メトリクス読み取りエンドポイントを確認します。

    ```bash
    curl -sS -G \
      "https://<metrics-ingress-host>/multitenant/metrics/api/v1/query" \
      --data-urlencode 'query=count(tidb_server_maxprocs) by (component)'
    ```

    リクエストが成功すると、HTTP `200` と `"status": "success"` を含む Prometheus 互換の JSON レスポンスが返されます。`result` が空である場合は、クエリに一致するメトリクス系列がなかったことを意味し、ネットワーク接続の失敗を示すものではありません。

DNS 解決またはリクエストが失敗する場合は、続行する前にネットワーク接続、ルートテーブル、セキュリティグループ、およびネットワーク ACL を確認してください。

## ステップ 4. Grafana に Prometheus データソースを追加する {#step-4-add-a-prometheus-data-source-in-grafana}

1. Grafana で、**Connections** > **Data sources** > **Add data source** に移動します。
2. **Prometheus** を選択します。
3. データソースの名前を入力します。
4. Prometheus サーバー URL を次のように設定します。

    ```text
    https://<metrics-ingress-host>/multitenant/metrics
    ```

5. **Save & test** をクリックします。Grafana がデータソースが動作していると報告することを確認します。
6. **Explore** を開き、新しいデータソースを選択して、次のクエリを実行します。

    ```promql
    count(tidb_server_maxprocs) by (component)
    ```

    返された系列を確認し、Grafana がメトリクスを取得できることを検証します。

## ステップ 5. BYOC ダッシュボードをインポートする {#step-5-import-the-byoc-dashboards}

BYOC ダッシュボードの JSON テンプレートには、あらかじめ定義されたパネル、クエリ、およびフィルターが含まれています。各パネルを手動で作成しなくてもメトリクスを表示できるよう、これらを Grafana にインポートしてください。

どちらのテンプレートも、ステップ 4 で設定した Prometheus データソースを使用します。

| ダッシュボード | 説明 | ダウンロード |
|:---|:---|:---|
| インスタンスダッシュボード | 個々の BYOC インスタンスのメトリクスを表示します。監視するインスタンスを選択するには、**Instance ID** フィルターを使用します。 | [インスタンスダッシュボード JSON](https://github.com/pingcap/docs/blob/release-8.5/tidb-cloud/byoc/metrics-dashboard-instance.json) |
| Resource Pool ダッシュボード | リソースプールのメトリクスを表示します。監視するリソースプールを選択するには、**Resource Pool ID** フィルターを使用します。 | [Resource Pool ダッシュボード JSON](https://github.com/pingcap/docs/blob/release-8.5/tidb-cloud/byoc/metrics-dashboard-resource-pool.json) |

ダッシュボードをインポートするには、次の手順を実行します。

1. ダウンロードリンクを使用して対応する JSON ファイルを開き、その生の内容を `.json` ファイルとして保存します。
2. Grafana で、**Dashboards** > **New** > **Import** に移動します。
3. ダウンロードした JSON ファイルをアップロードします。
4. **Prometheus** データソースを選択するよう求められたら、ステップ 4 で作成したデータソースを選択します。
5. **Import** をクリックします。
6. 対象の **Instance ID** または **Resource Pool ID** を選択し、メトリクスを表示する時間範囲を選びます。

必要に応じて、もう一方のダッシュボードをインポートするためにこれらの手順を繰り返してください。どちらのテンプレートでも、データソース UID を手動で編集する必要はありません。

インポートしたダッシュボードは、パネルの追加または削除や表示オプションの調整によってカスタマイズできます。

## トラブルシューティング {#troubleshooting}

### Grafana がメトリクスエンドポイントに接続できない {#grafana-cannot-connect-to-the-metrics-endpoint}

Grafana 環境からエンドポイントの DNS 名が解決できること、および HTTPS トラフィックがエンドポイントに到達できることを確認してください。VPC 間接続の場合は、VPC ピアリングまたは PrivateLink の設定、必要に応じてルートテーブル、セキュリティグループ、およびネットワーク ACL を確認してください。

### ダッシュボードにデータが表示されない {#the-dashboard-shows-no-data}

- ダッシュボードが正しい Prometheus データソースを使用していることを確認します。
- 正しい **Instance ID** または **Resource Pool ID** を選択します。
- 対象のインスタンスまたはリソースプールが稼働していた時間範囲を選択します。
- **Explore** を使用して、データソースがメトリクスを返すかどうかを確認します。

問題を解決できない場合は、[TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md) にお問い合わせください。