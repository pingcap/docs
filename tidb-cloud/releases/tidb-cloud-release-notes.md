---
title: TiDB Cloud Release Notes in 2026
summary: TiDB Cloudの2026年のリリースノートについてご確認ください。
aliases: ['/ja/tidbcloud/supported-tidb-versions','/ja/tidbcloud/release-notes','/ja/ai/vector-search-changelogs/']
---

# TiDB Cloud 2026年のリリースノート

このページには、2026年の[TiDB Cloud](https://www.pingcap.com/tidb-cloud/)のリリースノートが掲載されています。

## 2026年12月29日 {#december-29-2026}

**一般的な変更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium で、必要に応じて TiFlash を有効化し、分析ワークロード向けにそのコンピューティング容量を選択できるようになりました。

        - **TiFlash の有効化と設定**: 新しい TiDB Cloud Premium インスタンスでは、TiFlash はデフォルトで無効になっています。TiDB Cloud Premium インスタンスの作成時または更新時に、**TiFlash (Columnar) Storage** を有効にし、そのコンピューティング容量を capacity units (CU) で指定できます。すべての TiFlash レプリカを削除した後は、コンソールで TiFlash を無効にすることもできます。
        - **設定した容量に対する課金**: TiFlash に固定のコンピューティング容量 (CU) を設定すると、設定した容量とその有効時間に基づいて、capacity unit hours (CU-hours) で課金されます。これにより、TiFlash のコンピューティングコストをより予測しやすくなります。Elastic (RCU billing) を使用している既存の対象インスタンスは、引き続きそれを使用できます。固定のコンピューティング容量に切り替えると、Elastic (RCU billing) に戻すことはできません。行ストアの RCU 課金とカラム型ストレージの料金は変更されません。
        - **今後のデータレプリケーション料金**: 今後のアップデートで、初回レプリカ作成時およびその後のデータ変更を含む、TiFlash へのデータレプリケーションの**課金対象**ボリュームに基づく個別料金が導入されます。これらの料金は、適用される免除条件に従い、CU ベースおよび RCU ベースの TiFlash 設定の両方に適用されます。料金と適用開始日は、課金開始前に発表されます。

      詳細は、[Manage TiFlash Capacity in TiDB Cloud Premium](https://docs.pingcap.com/tidbcloud/manage-tiflash-capacity/?plan=premium) を参照してください。

## 2026年12月15日 {#december-15-2026}

**一般的な変更**

- **TiDB Cloud Essential and Premium**

    - 自動テーブルマッピングにより、Amazon Aurora および RDS のスナップショットのインポートを簡素化しました。

        Amazon S3 から Amazon Aurora MySQL または Amazon RDS for MySQL のスナップショットファイルをインポートすると、TiDB Cloud がソースフォルダーのレイアウトを認識し、ソースからターゲットへのテーブルマッピングを自動的に生成します。インポートを開始する前に、マッピングを確認できます。

        この機能は、すべての {{{ .premium }}} インスタンス、および TiDB `CLOUD.202603.x` 以降を実行する {{{ .essential }}} インスタンスで利用できます。

        詳細は、[クラウドストレージから TiDB Cloud Essential または TiDB Cloud Premium にスナップショットファイルをインポートする](https://docs.pingcap.com/tidbcloud/import-snapshot-files-tidb-x/?plan=premium) を参照してください。

- **TiDB Cloud Filesystem**

    - TiDB Cloud Filesystem のイベントとアクセスの追跡をサポートしました。

        - [TiDB Cloud コンソール](https://tidbcloud.com/) で、各ファイルシステムに **Events** ページが提供されるようになりました。このページでは、実行されたファイルシステム管理操作について、そのステータス、発生時刻、実行者を確認できます。
        - [TiDB Cloud CLI v0.2.13](https://github.com/tidbcloud/ti-cli/releases) で [`ti fs list-file-system-events`](https://docs.pingcap.com/ai/ti-fs-list-file-system-events/) コマンドがサポートされるようになりました。これにより、記録されたファイルシステム管理操作を表示し、イベントタイプ、ステータス、作成者でフィルタリングできます。

      さらに、[コンソール監査ログ](https://docs.pingcap.com/tidbcloud-filesystem/tidb-cloud-console-auditing/) には、ファイルシステムのコントロールプレーンへのアクセスと、ユーザーが **Files** ページにアクセスした際の管理対象読み取り専用ファイルシステムトークンの自動生成も記録されます。

      詳細は、[TiDB Cloud Filesystem のイベント](https://docs.pingcap.com/tidbcloud-filesystem/filesystem-events/) を参照してください。

**API の変更**

- 2026年12月15日以降、TiDB Cloud は TiDB Cloud API v1beta の非推奨のインポートエンドポイントをサポートしなくなりました。

    この変更の影響を受けるのは v1beta のインポートエンドポイントのみです。TiDB Cloud API のその他すべての機能には影響ありません。

    TiDB Cloud API 経由でデータをインポートするには、代わりに [TiDB Cloud API v1beta1](https://docs.pingcap.com/api/tidb-cloud-api-v1beta1/) のインポートエンドポイントを使用してください。

## 2026年12月8日 {#december-8-2026}

**一般的な変更**

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated が、Google Cloud KMS を使用した顧客管理暗号化キー（CMEK）をサポートするようになりました。

        組織オーナーは、**Organization Settings** > **CMEK** で、CMEK が有効な Dedicated プロジェクト用の Google Cloud KMS キーを設定できます。そのプロジェクトでクラスターを作成すると、TiDB Cloud は選択した Google Cloud リージョン用に設定されたキーを自動的に使用して、クラスターのノードディスクとバックアップデータを暗号化します。

        キーはクラスターと同じリージョンに存在する必要があり、CMEK 設定は作成後に変更または削除できません。

        詳細については、[Google Cloud での顧客管理の暗号化キーを使用した保存時の暗号化](https://docs.pingcap.com/tidbcloud/tidb-cloud-encrypt-cmek-gcp) を参照してください。

## 2026年12月1日 {#december-1-2026}

**一般的な変更**

- **TiDB Cloud Essential と Premium**

    - Essential バックアップの Premium インスタンスへの復元をサポートしました。

        **Cross Plan Restore** を使用して、アクティブまたは削除済みの TiDB Cloud Essential インスタンスのバックアップスナップショットを、新しい TiDB Cloud Premium インスタンスに復元できるようになりました。これにより、Essential から Premium へのワークロード移行や、Premium でのデータ復旧が容易になります。この機能は、AWS でホストされ、TiDB バージョン `CLOUD.202603.x` 以降を実行している Essential インスタンスをサポートします。

        詳細は、[異なるプランタイプからバックアップを復元する](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type) を参照してください。

- **コンソールの変更**

    - TiDB Cloud で、パスワードサインインに対する組織レベルの多要素認証（MFA）の強制がサポートされるようになりました。

        組織オーナーは、**Organization Settings** > **Authentication** でこの設定を有効にすることで、パスワードでサインインするメンバーに対し、TiDB Cloud コンソールで組織にアクセスする前に、個人用 MFA の設定または MFA 検証の完了を必須にできます。

        詳細は、[組織に対して多要素認証を強制する](https://docs.pingcap.com/tidbcloud/tidb-cloud-password-authentication/#enforce-multi-factor-authentication-for-an-organization) を参照してください。

## 2026年11月24日 {#november-24-2026}

**全般的な変更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium では、AWS と Alibaba Cloud における Customer-Managed Encryption Keys (CMEK) の組織レベル管理が導入されました。さらに、コンソール内の **Dual-Layer Data Encryption** オプションは **Enhanced Data Encryption** に名称変更されました。

        - **Organization Settings** > **CMEK** で一度 CMEK を登録して認可すると、同じクラウドプロバイダーおよびリージョン内で、この CMEK を **Enhanced Data Encryption** に再利用できます。
        - TiDB Cloud Premium インスタンスの作成時、または既存の TiDB Cloud Premium インスタンスで **Enhanced Data Encryption** を有効にできます。

      CMEK で保護された Premium バックアップを復元する際、TiDB Cloud は元のキーを自動的に照合します。このキーは、元のクラウドプロバイダーおよびリージョンで登録済みかつ利用可能である必要があります。また、インスタンス、バックアップスナップショット、または進行中の復元で引き続き必要とされているキーは、TiDB Cloud によって削除できないようになっています。

      詳細については、[Enhanced Data Encryption](https://docs.pingcap.com/tidbcloud/enhanced-data-encryption-premium/?plan=premium)を参照してください。

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated では、インポート前の互換性チェックをインポート単位でスキップできるようになりました。

        - 各インポートで、インポートページの **Ignore compatibility checks** オプションを有効にすると、TiDB Cloud Support にクラスターレベルの回避策を依頼することなく、CDC および Point-in-time Restore (PITR) の互換性チェックをスキップできます。
        - **Ignore compatibility checks** オプションはデフォルトで無効になっており、有効にしたそのインポートにのみ適用されます。

      詳細については、以下のインポート関連ドキュメントを参照してください。

        - [クラウドストレージから TiDB Cloud Dedicated にサンプルデータ（SQL ファイル）をインポートする](https://docs.pingcap.com/tidbcloud/import-sample-data/)
        - [クラウドストレージから TiDB Cloud Dedicated に CSV ファイルをインポートする](https://docs.pingcap.com/tidbcloud/import-csv-files/)
        - [クラウドストレージから TiDB Cloud Dedicated に Apache Parquet ファイルをインポートする](https://docs.pingcap.com/tidbcloud/import-parquet-files/)

**コンソールの変更**

- TiDB Cloud では、統一されたエントリポイントと簡素化された 2 ステップのワークフローにより、Cross-Plan Restore の操作性が向上しました。

    AWS でホストされているアクティブまたは削除済みの TiDB Cloud Dedicated クラスターから、新しい TiDB Cloud Essential または Premium インスタンスにバックアップを簡単に復元できます。バックアップを選択し、復元先インスタンスのキャパシティ、暗号化、高可用性を設定してから、復元前に推定月額料金を確認できます。

    詳細については、以下のドキュメントを参照してください。

    - [異なるプランタイプのバックアップを新しい TiDB Cloud Essential インスタンスに復元する](https://docs.pingcap.com/tidbcloud/backup-and-restore-serverless/?plan=essential#restore-backups-from-a-different-plan-type)
    - [異なるプランタイプのバックアップを新しい TiDB Cloud Premium インスタンスに復元する](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type)

## 2026年11月10日 {#november-10-2026}

**コンソールの変更**

- TiDB Cloud で API キーの IP 許可リストがサポートされるようになりました。組織オーナーは、TiDB Cloud コンソールで各 API キーに対して許可する IPv4 アドレスまたは CIDR 範囲を指定できます。許可リストを設定すると、その API キーは指定された IP アドレスからのみコントロールプレーン API リクエストの送信に使用できるようになり、不正使用のリスクを低減できます。

    詳細については、[APIキー管理](https://docs.pingcap.com/tidbcloud/api/v1beta2/#section/Authentication/API-key-management) を参照してください。

## 2026年11月6日 {#november-6-2026}

**API の変更**

- **TiDB Cloud Essential**

    - [TiDB Cloud API v1beta2](https://docs.pingcap.com/tidbcloud/api/v1beta2/) で、TiDB バージョン `CLOUD.202603.x` 以降を実行する TiDB Cloud Essential インスタンスの管理がサポートされるようになりました。

        TiDB v8.5.3 以前を実行する TiDB Cloud Essential インスタンスについては、代わりに [v1beta1 API](https://docs.pingcap.com/tidbcloud/api/v1beta1/serverless/) を使用してください。

## 2026年10月27日 {#october-27-2026}

**一般的な変更**

- **TiDB Cloud Starter**

    - [TiDB Cloud Starter](https://docs.pingcap.com/tidbcloud/select-cluster-tier/?plan=starter#starter) の全文検索機能が拡張されました。

        これまでは、1 つのテーブルに `MULTILINGUAL` または `STANDARD` のフルテキストインデックスを 1 つしか作成できませんでした。各インデックスは 1 つのスコア付きカラムのみをサポートし、フィルタープッシュダウンはサポートしていませんでした。

        現在は次のことが可能です。

        - **フルテキストインデックススキャンにメタデータフィルターをプッシュできます。** インデックスにフィルターカラムを追加して、上位の結果を選択する前にフィルターを適用できます。`exact` 属性は `=` と `IN` をサポートします。`path_hierarchy` 属性は、`path LIKE '/src/%'` のように、パス区切り文字で終わる `LIKE` プレフィックスフィルターをサポートします。
        - **`NGRAM` パーサーを使用してプレフィックスと部分文字列を照合できます。** たとえば、`WITH PARSER NGRAM(min_gram=3, max_gram=3)` で定義されたインデックスでは、`handle` の検索で `HandleRequest`、`RequestHandler`、`handle_error` に一致させることができます。
        - **1 つのフルテキストインデックスで複数のカラムを検索できます。** `FTS_MATCH_WORD('query', col1, col2)` は、指定したいずれかのカラムがクエリに一致する行に一致し、それらの BM25 スコアを組み合わせます。
        - **クエリ時に各スコア付きカラムのパーサーを選択できます。** 1 つのフルテキストインデックス内で 1 つのカラムに対して複数のパーサーを定義し、その後クエリ内でカラム名の後にパーサー名を指定できます。たとえば、`FTS_MATCH_WORD('handle', content_text WITH PARSER ngram)` のように指定します。複数カラムのクエリでは、1 つのインデックスが要求されたすべてのカラムとパーサーの組み合わせを提供する必要があります。
        - **同じテーブルに複数のフルテキストインデックスを作成できます。** 同じカラムでも、インデックスごとに異なるパーサーを使用できます。インデックスを選択するには `USE_INDEX` オプティマイザーヒントを使用し、除外するには `IGNORE_INDEX` を使用します。

      詳細については、[SQLによる全文検索](/ai/guides/vector-search-full-text-search-sql.md) を参照してください。

- **TiDB Cloud Essential**

    - TiDB Cloud Essential は、`Tokyo (ap-northeast-1)` で **リージョン高可用性**（パブリックプレビュー）をサポートするようになりました。追加のリージョンのサポートは今後段階的に展開されます。

        サポートされているリージョンで新しい TiDB Cloud Essential インスタンスを作成する際に、**Zonal**（単一のアベイラビリティゾーン）高可用性と **Regional**（複数のアベイラビリティゾーン）高可用性のいずれかを選択できます。

        リージョン高可用性により、アベイラビリティゾーン障害に対する耐障害性が強化されます。TiDB Cloud Essential では、新しいリージョン RCU の価格は以前の価格より高くなり、ゾーン RCU の価格は変更されません。新しいリージョン価格の適用時期は次のとおりです。

        - 2026年10月26日より前に作成されたリージョン高可用性を備えた TiDB Cloud Essential インスタンスについては、新しい価格は 2027年1月に適用されます。
        - 2026年10月26日以降に作成された TiDB Cloud Essential インスタンスについては、新しい価格は作成時に直ちに適用されます。

      RCU の価格の詳細については、[TiDB Cloud Essential Pricing Details](https://www.pingcap.com/tidb-cloud-essential-pricing-details/) を参照してください。

## 2026年10月20日 {#october-20-2026}

**一般的な変更**

- **TiDB Cloud Starter**

    - [SQL Editor](https://docs.pingcap.com/tidbcloud/explore-data-with-sql-editor/?plan=starter&compatibility=mysql) と [Data Service](https://docs.pingcap.com/tidbcloud/data-service-overview/?plan=starter&compatibility=mysql) では、Chat2Query はサポートされなくなりました。

        2026年10月20日以降、TiDB Cloud は SQL Editor と Data Service で Chat2Query をサポートしなくなりました。この変更は Chat2Query と Chat2Query API にのみ影響します。SQL Editor と Data Service のその他のすべての機能は引き続き利用できます。

- **TiDB Cloud Essential と Premium**

    - TiDB Cloud Essential と Premium は、[New Relic](https://newrelic.com/) メトリクス統合をサポートしました（パブリックプレビュー）。

        TiDB Cloud Essential または Premium インスタンスの主要なパフォーマンスメトリクスを New Relic に送信し、既存の New Relic ダッシュボードで監視できます。

        詳細については、以下のドキュメントを参照してください。

        - [TiDB Cloud Essential と New Relic の統合（PREVIEW）](https://docs.pingcap.com/tidbcloud/monitor-new-relic-integration-for-tidb-x/?plan=essential)
        - [TiDB Cloud Premium と New Relic の統合（PREVIEW）](https://docs.pingcap.com/tidbcloud/monitor-new-relic-integration-for-tidb-x/?plan=premium)

- **TiDB Cloud Dedicated**

    - 新しく作成された TiDB Cloud Dedicated クラスターでは、パブリックエンドポイントがデフォルトで無効になりました。既存のクラスターでは、現在のパブリックエンドポイント設定が維持されます。

        新しく作成されたクラスターにパブリックインターネット経由で接続する前に、[TiDB Cloud コンソール](https://tidbcloud.com/) の **Settings > Networking** で **Public Endpoint** を有効にし、その後クライアント IP アドレスを IP アクセスリストに追加してください。

        詳細については、[Public Connection 経由で TiDB Cloud Dedicated に接続する](https://docs.pingcap.com/tidbcloud/connect-via-standard-connection/) を参照してください。

- **TiDB Cloud BYOC**

    - TiDB Cloud BYOC は、リソース使用量の監視強化とクラウドコストの管理に役立つ vCPU 制限アラートをサポートしました。

        TiDB Cloud BYOC は、プロビジョニングされた vCPU 使用量が設定されたリージョン制限に近づいたとき、または制限に達したためにスケールアップ操作がブロックされたときに通知するようになりました。

        これらのアラートにより、利用可能なスケーリング容量と推奨される対応について明確なガイダンスが提供されます。

        詳細については、[TiDB Cloud Built-in Alerting](https://docs.pingcap.com/tidbcloud/monitor-built-in-alerting/?plan=byoc) を参照してください。

## 2026年10月15日 {#october-15-2026}

**一般的な変更**

- **TiDB Cloud Starter**

    - PostgreSQL 互換の TiDB Cloud Starter が AWS でパブリックプレビューになりました。

      TiDB Cloud Starter インスタンスの作成時に、アプリケーションの要件と技術スタックに応じて、MySQL 互換と PostgreSQL 互換のいずれかを選択できるようになりました。

      PostgreSQL 互換の TiDB Cloud Starter インスタンスは、接続、モニタリング、バックアップ、復元など、インスタンス管理の中核となる操作をサポートします。また、pgvector 互換のベクトル検索と一部の PostgreSQL 拡張機能もサポートしており、使い慣れた PostgreSQL エコシステムのツールと機能を使用して、幅広いアプリケーションを構築できます。

      現在、PostgreSQL 互換の TiDB Cloud Starter のパブリックプレビューは、開発および評価を目的としており、本番ワークロードには推奨されません。

      使用を開始するには、[PostgreSQL 互換 TiDB Cloud Starter ドキュメント](https://docs.pingcap.com/tidbcloud/starter/?plan=starter&compatibility=postgresql)を参照してください。

- **TiDB Cloud BYOC**

    - TiDB Cloud BYOC が AWS でパブリックプレビューになりました。

        TiDB X カーネルを基盤とする [TiDB Cloud BYOC](https://docs.pingcap.com/tidbcloud/architecture-concepts/?plan=byoc#tidb-cloud-byoc) は、データプレーンを自社のクラウド環境内に維持しながら、スケーラブルで信頼性の高いデータベースプラットフォームを必要とするミッションクリティカルおよび AI ワークロード向けに特別に設計されています。

        TiDB Cloud BYOC は、顧客管理インフラストラクチャの柔軟性と、マネージドな TiDB Cloud サービスの運用のシンプルさを兼ね備えています。

        データプレーンが AWS アカウントと VPC 内で直接実行されるため、組織はクラウド環境をより細かく制御でき、厳格なデータ分離とシームレスなセキュリティ統合を実現できます。同時に、PingCAP がコントロールプレーンを管理します。これにより、プラットフォームを自ら全面的に運用管理する負担を負うことなく、TiDB の分散 SQL 機能、スケーラビリティ、互換性のメリットを得ることができます。

        TiDB Cloud BYOC は AWS アカウントにデプロイされるため、オンボーディングには TiDB Cloud チームとの調整が必要です。BYOC のオンボーディングを開始するには、[営業担当にお問い合わせください](https://www.pingcap.com/contact-us/)。

        詳細については、[TiDB Cloud BYOC ドキュメント](https://docs.pingcap.com/tidbcloud/byoc/?plan=byoc)を参照してください。

- **TiDB Cloud Filesystem**

    - TiDB Cloud Filesystem がパブリックプレビューになりました。

        TiDB Cloud Filesystem は、AI コーディングエージェント向けに特別に設計された分散ファイルシステムです。すでに本番環境で数百万の AI エージェントを支えている TiDB Cloud Starter と同じインフラストラクチャ上に構築されており、サンドボックスのライフサイクル全体にわたって Git を認識する永続的なワークスペースを提供し、常時利用可能でシームレスにスケールします。

        使用を開始するには、[TiDB Cloud Filesystem ドキュメント](https://docs.pingcap.com/tidbcloud-filesystem/)を参照してください。

## 2026年10月13日 {#october-13-2026}

**一般的な変更**

- **TiDB Cloud Essential**

    - TiDB Cloud Essential で、Max RCU を設定せずにインスタンスを作成したり、そのキャパシティを更新したりできるようになりました。この機能は、TiDB バージョン `CLOUD.202603.x` 以降を実行する TiDB Cloud Essential インスタンスで利用できます。

        - 新しい TiDB Cloud Essential インスタンスを作成するときのデフォルトモードは **Elastic Mode** です。このモードでは、TiDB Cloud がワークロードに基づいてバックエンドリソースを自動的に割り当てます。一貫して 100,000 RCU を超える RCU を必要とするワークロードの場合は、潜在的なパフォーマンスのボトルネックを回避するために TiDB Cloud Premium へのアップグレードを検討してください。
        - 最大キャパシティの制限を設定する必要がある場合は、**Limited Mode** に切り替えることができます。

      Max RCU が設定済みの既存の TiDB Cloud Essential インスタンスは、設定を変更しなくても引き続き実行されます。現在の値を維持することも、これをクリアして **Elastic Mode** に切り替えることもできます。

      詳細は、[TiDB Cloud Essentialインスタンスを作成する](https://docs.pingcap.com/tidbcloud/create-tidb-cluster-serverless/?plan=essential) を参照してください。

    - TiDB Cloud Essential で手動バックアップがサポートされるようになりました。これらの手動バックアップは、明示的に削除するまで保持されます。

      この機能は、TiDB バージョン `CLOUD.202603.x` 以降を実行する TiDB Cloud Essential インスタンスで利用できます。

      手動バックアップを作成するには、[Manual backups](https://docs.pingcap.com/tidbcloud/backup-and-restore-serverless/?plan=essential#manual-backups) を参照してください。

- **TiDB Cloud Premium**

    - TiDB Cloud Premium で、Max RCU を設定せずにインスタンスを作成したり、そのキャパシティを更新したりできるようになりました。

        - 新しい TiDB Cloud Premium インスタンスを作成するときのデフォルトモードは **Elastic Mode** です。このモードでは、TiDB Cloud がワークロードに基づいてバックエンドリソースを自動的に割り当てます。Elastic Mode では、ベースラインRCUを設定して、最小プロビジョニングキャパシティと最小課金キャパシティを指定できます。RCU 消費アラートがサポートされており、キャパシティのスケーリングに応じた使用量を監視するためにカスタムしきい値を設定できます。
        - 最大キャパシティの制限を設定する必要がある場合でも、引き続き **Limited Mode** を使用できます。

      Max RCU が設定済みの既存の TiDB Cloud Premium インスタンスは、設定を変更しなくても引き続き実行されます。現在の値を維持することも、これをクリアして **Elastic Mode** に切り替えることもできます。

      詳細は、[TiDB Cloud Premiumインスタンスを作成する](https://docs.pingcap.com/tidbcloud/create-tidb-instance-premium/?plan=premium) を参照してください。

## 2026年9月29日 {#september-29-2026}

**一般的な変更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium に、クエリのレイテンシー件数しきい値アラートが追加されました。

        TiDB Cloud Premium では、1 分以内に 20 件を超える SQL ステートメントが 256 ms、512 ms、または 4096 ms のレイテンシーしきい値を超えた場合に通知する、3 つの組み込みアラートルールが提供されるようになりました。これらのアラートは、低速な SQL ステートメントの数が異常に多い期間を検出するのに役立ちます。

        詳細は、[TiDB Cloudの組み込みアラート機能](https://docs.pingcap.com/tidbcloud/built-in-monitoring-premium/?plan=premium) を参照してください。

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated が、リージョン間の AWS PrivateLink 接続をサポートしました。

        この機能により、あるリージョンで AWS インターフェースエンドポイントを作成し、別のリージョンにある TiDB Cloud Dedicated クラスターにプライベート接続できます。リージョン間接続では、同じ接続文字列を使用します。

        現在、この機能はリクエストに応じて利用可能です。リージョン間 PrivateLink サービス料金は追加されたリージョンごとに適用され、リージョンを削除しても既存の接続には影響しません。この機能をリクエストするには、[TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md) にお問い合わせください。

        詳細は、[AWS PrivateLink を介して TiDB Cloud Dedicated クラスターに接続する](https://docs.pingcap.com/tidbcloud/set-up-private-endpoint-connections/) を参照してください。

## 2026年9月22日 {#september-22-2026}

**一般的な変更**

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) で、AWS PrivateLink 経由のインバウンド IPv6 接続がサポートされるようになり、IPv4 または IPv6 のいずれかを使用してクラスターに接続できるようになりました。

        現在、この機能はリクエストに応じて利用可能です。IPv6 接続を利用するには、[TiDB Cloud サポート](/tidb-cloud/tidb-cloud-support.md) に連絡してリクエストし、その後デュアルスタックの AWS インターフェースエンドポイントを作成してください。

        詳細は、[プライベートエンドポイント経由で IPv6 接続を使用する](https://docs.pingcap.com/tidbcloud/set-up-private-endpoint-connections#use-ipv6-connectivity-over-a-private-endpoint) を参照してください。

## 2026年9月15日 {#september-15-2026}

**一般的な変更**

- TiDB Cloud CLI

  [TiDB Cloud CLI (`ti`)](https://github.com/tidbcloud/ti-cli) は、[TiDB Cloud Starter](https://docs.pingcap.com/tidbcloud/select-cluster-tier/?plan=starter#starter) インスタンスと TiDB Cloud Filesystem 内のファイルシステムを管理するためのパブリックプレビューとして利用できるようになりました。TiDB Cloud Filesystem は、AI エージェントと自動化ワークロード向けに設計されたサーバーレスの分散ファイルシステムです。

  `ti` を直接使用することも、スクリプト、CI ジョブ、AI エージェントに実行させて TiDB Cloud ワークフローを自動化することもできます。`ti` を使用すると、TiDB Cloud Starter インスタンスの作成と管理、SQL ステートメントの実行、ファイルコマンドまたはサポートされているマウントを通じた永続的なファイルシステムワークスペースの作成とアクセスが可能です。デフォルトの JSON 出力、JMESPath 出力クエリ、および該当するコマンドでの `--wait` と `--dry-run` のサポートにより、自動化が簡素化されます。

  詳細は、[TiDB Cloud CLI を使い始める](/ai/ti/ti-quick-start.md) および [TiDB Cloud CLI (`ti`) の概要](/ai/ti/ti-overview.md) を参照してください。

## 2026年9月8日 {#september-8-2026}

**コンソールの変更**

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) インスタンスのうち、[2026 年 6 月 30 日](#june-30-2026) に発表された機能強化を含むものでは、TiDB Cloud コンソールのインスタンス概要ページに TiDB バージョンとして `CLOUD.202603.x` が表示されるようになりました。

        これらの機能強化の詳細については、[2026 年 6 月 30 日のリリースノート](#june-30-2026) を参照してください。

**API の変更**

- **TiDB Cloud Premium**

    - [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) 向けに changefeed API エンドポイントを導入し、change data capture (CDC) changefeed をプログラムで管理できるようになりました。

        これらのエンドポイントを使用すると、Apache Kafka、MySQL、Amazon S3、Alibaba Cloud OSS などのダウンストリームシステムへのリアルタイムデータレプリケーションのために、changefeed の作成、一覧表示、取得、削除、一時停止、再開、スケールを行えます。

        詳細については、[Changefeed API v1beta2 Reference](https://docs.pingcap.com/tidbcloud/api/v1beta2/#tag/Changefeed) を参照してください。

## 2026年9月1日 {#september-1-2026}

**一般的な変更**

- **TiDB Cloud Essential**

    - TiDB Cloud Essential で、SQL パフォーマンスのトラブルシューティングのために、TiDB Cloud Support に Plan Replayer ファイルへのアクセスを一時的に許可できるようになりました。

        アクセス期間を選択し、必要に応じて延長したり、いつでもアクセスを取り消したりできます。認可の有効期限が切れると、アクセスは自動的に取り消されます。

        Plan Replayer ファイルには SQL テキスト、テーブルスキーマ、オプティマイザー統計情報が含まれますが、実際のテーブル行データは含まれません。

        詳細は、[Plan Replayer を使用して SQL パフォーマンスをトラブルシュートする](https://docs.pingcap.com/tidbcloud/plan-replayer/?plan=essential) を参照してください。

- **TiDB Cloud Premium**

    - **Events** ページが TiDB Cloud Premium インスタンスで利用可能になりました。

        このページでは、Premium インスタンスへの変更を記録する過去のイベントを、イベントタイプ、ステータス、メッセージ、トリガー時刻、トリガーユーザーなどの情報とともに確認できます。イベントデータは 7 日間保持されます。

        詳細は、[Events](https://docs.pingcap.com/tidbcloud/tidb-cloud-events/?plan=premium) を参照してください。

    - TiDB Cloud Premium で、データベース監査ログのフィルタールールを設定できるようになりました。

        SQL ユーザー、イベントクラス、テーブル、実行ステータスで監査イベントをフィルタリングして、どのデータベースアクティビティをログに記録するかを制御できるため、セキュリティ監査とコンプライアンスに関連するイベントに集中できます。

        詳細は、[監査フィルタールールを指定する](https://docs.pingcap.com/tidbcloud/tidb-cloud-auditing-premium/?plan=premium#specify-audit-filter-rules) を参照してください。

    - TiDB Cloud Premium で、SQL パフォーマンスのトラブルシューティングのために、TiDB Cloud Support に Plan Replayer ファイルへのアクセスを一時的に許可できるようになりました。

        アクセス期間を選択し、必要に応じて延長したり、いつでもアクセスを取り消したりできます。認可の有効期限が切れると、アクセスは自動的に取り消されます。

        Plan Replayer ファイルには SQL テキスト、テーブルスキーマ、オプティマイザー統計情報が含まれますが、実際のテーブル行データは含まれません。

        詳細は、[Plan Replayer を使用して SQL パフォーマンスをトラブルシュートする](https://docs.pingcap.com/tidbcloud/plan-replayer/?plan=premium) を参照してください。

**課金の調整**

- **TiDB Cloud Essential**

    - 2026 年 9 月 1 日より、[TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) インスタンスのバックアップ使用量とネットワーク送信トラフィックの課金が段階的に適用されます。

        ネットワーク送信トラフィックは、RCU 料金に含まれるのではなく、個別の請求項目として課金されます。

        詳細は、[TiDB Cloud Essential Pricing Details](https://www.pingcap.com/tidb-cloud-essential-pricing-details/) を参照してください。

## 2026年8月28日 {#august-28-2026}

**一般的な変更**

- **TiDB Cloud Dedicated**

    - 新しい [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) クラスターのデフォルト TiDB バージョンを [v8.5.7](https://docs.pingcap.com/tidb/stable/release-8.5.7/) から [v8.5.8](https://docs.pingcap.com/tidb/stable/release-8.5.8/) にアップグレードしました。

## 2026年8月25日 {#august-25-2026}

**一般的な変更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium が、changefeed データを Amazon S3 および Alibaba Cloud Object Storage Service (OSS) に直接ストリーミングすることをサポートするようになりました。

        この機能により、中間メッセージキューが不要になることでコストを削減しながら、下流の分析や長期保持のために変更データをクラウドストレージにアーカイブできます。

        詳細については、[クラウドストレージへのシンク](https://docs.pingcap.com/tidbcloud/changefeed-sink-to-cloud-storage/?plan=premium) を参照してください。

## 2026年8月18日 {#august-18-2026}

**全般的な変更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium インスタンス向けに **Statement Insight** (PREVIEW) を導入しました。

        この機能は、TiDB Cloud Premium インスタンスにおける SQL のリソース消費を実用的に把握できるビューを提供します。

        これにより、DB User、SQL type、DB、table、SQL digest などの複数の次元で、SQL文の RU 消費量、レイテンシー、実行回数を分析できるようになりました。さらに、主な要因をひと目で確認できるため、高いリソース消費や処理遅延の原因を特定しやすくなります。

        現在、この機能はパブリックプレビュー段階であり、8月 19日以降に作成された一部の TiDB Cloud Premium インスタンスでのみ利用できます。

        詳細については、[Statement Insight (PREVIEW)](https://docs.pingcap.com/tidbcloud/statement-insight/?plan=premium) を参照してください。

- **TiDB Cloud Lake**

    - [TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/) が、日本 (Tokyo) の Alibaba Cloud (`ap-northeast-1`) で利用可能になりました。

        サポートされているその他のリージョンについては、[プラットフォームとリージョン](https://docs.pingcap.com/tidbcloudlake/platforms-regions/) を参照してください。

    - 新しい外部 Python UDF SDK と dbtアダプターにより、TiDB Cloud Lake の Python 拡張性と analytics engineering ワークフローを拡張しました。

        - 新しい外部 Python UDF SDK を使用すると、Python でカスタムのスカラー関数およびテーブル関数を実装し、それらを UDF サーバーにデプロイし、TiDB Cloud Lake にエンドポイントを登録して、SQL から直接これらの関数を呼び出せます。この SDK は、一般的なデータ型と複雑なデータ型、NULL 処理、I/O 並列処理、および関数ごとの同時実行制御をサポートします。
        - 新しい dbtアダプターを使用すると、dbt を TiDB Cloud Lake に接続して、データ変換ワークフローの構築、テスト、ドキュメント化を行えます。このアダプターは、table、view、incremental materialization に加え、seeds、sources、カスタムデータテスト、ドキュメント生成、snapshots、接続の再試行をサポートします。

      詳細については、以下のドキュメントを参照してください。

        - [外部関数](https://docs.pingcap.com/tidbcloudlake/external-function/)
        - [ユーザー定義関数タイプを選択する](https://docs.pingcap.com/tidbcloudlake/choose-a-udf-type/)
        - [dbt を使用したデータのロード](https://docs.pingcap.com/tidbcloudlake/load-with-dbt/)

## 2026年8月11日 {#august-11-2026}

**全般的な変更**

- **TiDB Cloud Essential、Premium、Dedicated**

    - [Lark](https://www.larksuite.com/) 経由で TiDB Cloud からのアラート通知を購読できるようになりました。

        組織の[サポートプラン](/tidb-cloud/connected-care-overview.md#connected-care)が **Enterprise** または **Premium** の場合、Lark 経由でアラート通知を受信できるようになりました。

        詳細については、以下のドキュメントを参照してください。

        - TiDB Cloud Essential: [Lark経由で購読する](https://docs.pingcap.com/tidbcloud/monitor-alert-lark/?plan=essential)
        - TiDB Cloud Premium: [Lark経由で購読する](https://docs.pingcap.com/tidbcloud/monitor-alert-lark/?plan=premium)
        - TiDB Cloud Dedicated: [Lark経由で購読する](https://docs.pingcap.com/tidbcloud/monitor-alert-lark/)

- **TiDB Cloud Lake**

    - 新しい MCP サーバーと SQLAlchemy dialect により、[TiDB Cloud Lake](https://docs.pingcap.com/tidbcloudlake/) の AI、Python、および BI との統合を拡張しました。

        - 新しい MCP サーバーにより、MCP 対応の AI ツールを接続して、データベースオブジェクトの探索、テーブルスキーマの確認、自然言語の指示を使用した SQL の実行ができるようになりました。組み込みのセッションサンドボックス保護はデフォルトで有効になっており、本番オブジェクトを読み取り専用に保ちながら、書き込みをセッション固有のサンドボックスオブジェクトに制限します。
        - 新しい SQLAlchemy dialect により、Python アプリケーションおよび SQLAlchemy 対応ツールを、この dialect を介して TiDB Cloud Lake に接続できます。Jupyter Notebook などのツールを使用してデータのクエリや可視化を行ったり、Apache Superset を使用してチャートやダッシュボードを構築したりできます。

      詳細については、以下のドキュメントを参照してください。

        - [TiDB Cloud Lake MCP サーバー](https://docs.pingcap.com/tidbcloudlake/mcp-server)
        - [MCP を使用して AI ツールを TiDB Cloud Lake に接続する](https://docs.pingcap.com/tidbcloudlake/mcp-client-integration)
        - [Jupyter Notebook で TiDB Cloud Lake に接続する](https://docs.pingcap.com/tidbcloudlake/jupyter-notebook)
        - [Apache Superset で TiDB Cloud Lake に接続する](https://docs.pingcap.com/tidbcloudlake/superset)

**コンソールの変更**

- [TiDB Cloud コンソール](https://tidbcloud.com/) で、TiDB Cloud の各プランにおけるネットワーキングの操作性を、以下の更新によって改善しました。

    - **Networking** ページでは、TiDB Cloud の各プランにわたるエンドポイント設定の命名がより一貫したものになりました。
    - 設定済みエンドポイントがないエンドポイントタイプについては、**Networking** ページに空のテーブルではなく、対応するアクションボタンのみが表示されるようになりました。
    - TiDB Cloud Starter および Essential インスタンスでは、ネットワークアクセスを設定した後、**Networking** ページの右上にある **Connect** をクリックしてインスタンスに接続できるようになりました。
    - TiDB Cloud Essential、Premium、および Dedicated では、パブリックエンドポイントの許可 IP アドレスの管理がより直感的になりました。**Add IP Address** をクリックして IP アドレスを追加するか、既存の IP アドレスの **...** をクリックして編集または削除できます。

## 2026年8月5日 {#august-5-2026}

**全般的な変更**

- **TiDB Cloud Premium**

    - TiDB Cloud Premium インスタンスの自動バックアップに **Custom Retention Mode** を導入しました。

        TiDB Cloud Premium では、2つの自動バックアップモードを利用できるようになりました。

        - **Custom Retention Mode:** 保持期間を 3日から 33日まで指定し、日次スナップショットを作成するタイミングを選択できます。
        - **Standard Bundle Mode:** PITR、時間単位のスナップショット、および日次スナップショットに対する従来のデフォルト自動バックアップ設定を維持します。

      詳細については、[自動バックアップモード](/tidb-cloud/premium/backup-and-restore-premium.md#automatic-backup-modes) を参照してください。

## 2026年8月4日 {#august-4-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - TiDB Cloud Essential から 汎用webhook経由でアラート通知を購読できるようになりました。

        組織の[サポートプラン](/tidb-cloud/connected-care-overview.md#connected-care)が **Enterprise** または **Premium** の場合、汎用webhook経由でアラート通知を受信できるようになりました。Telegram や Microsoft Teams など、カスタムペイロード形式を必要とするサービスについては、軽量なリレーを使用して通知を変換および転送してください。

        詳細については、[Webhook経由で購読する](https://docs.pingcap.com/tidbcloud/monitor-alert-webhook/?plan=essential) を参照してください。

- **TiDB Cloud Premium**

    - TiDB Cloud Premium インスタンスの changefeed シンクとして [Amazon MSK Provisioned](https://docs.aws.amazon.com/msk/latest/developerguide/msk-provisioned.html) クラスターをサポートしました。

        AWS でホストされる TiDB Cloud Premium インスタンスでは、AWS PrivateLink 経由で Amazon MSK Provisioned クラスターに行変更イベントをストリーミングできるようになりました。

        詳細については、[Changefeeds用のプライベートエンドポイントを設定する](/tidb-cloud/premium/set-up-sink-private-endpoint-premium.md) および [AWS PrivateLink を使用して Amazon MSK Provisioned クラスターをセットアップする](/tidb-cloud/setup-aws-msk-provisioned-private-link-service.md) を参照してください。

    - TiDB Cloud Premium から 汎用webhook経由でアラート通知を購読できるようになりました。

        組織の[サポートプラン](/tidb-cloud/connected-care-overview.md#connected-care)が **Enterprise** または **Premium** の場合、汎用webhook経由でアラート通知を受信できるようになりました。Telegram や Microsoft Teams など、カスタムペイロード形式を必要とするサービスについては、軽量なリレーを使用して通知を変換および転送してください。

        詳細については、[Webhook経由で購読する](https://docs.pingcap.com/tidbcloud/monitor-alert-webhook/?plan=premium) を参照してください。

- **TiDB Cloud Dedicated**

    - TiDB Cloud Dedicated クラスターの一時停止要件を更新しました。

        [TiDB Cloud Dedicated クラスターを一時停止する](/tidb-cloud/pause-or-resume-tidb-cluster.md)前に、[Point-in-Time Restore (PITR)](/tidb-cloud/backup-and-restore.md#turn-on-point-in-time-restore) をオフにし、実行中の Data Migration (DM) ジョブがないことを確認する必要があります。いずれかの条件が満たされていない場合、TiDB Cloud は一時停止リクエストを拒否し、エラーメッセージを表示します。

    - TiDB Cloud Dedicated から 汎用webhook経由でアラート通知を購読できるようになりました。

        組織の[サポートプラン](/tidb-cloud/connected-care-overview.md#connected-care)が **Enterprise** または **Premium** の場合、汎用webhook経由でアラート通知を受信できるようになりました。Telegram や Microsoft Teams など、カスタムペイロード形式を必要とするサービスについては、軽量なリレーを使用して通知を変換および転送してください。

        詳細については、[Webhook経由で購読する](https://docs.pingcap.com/tidbcloud/monitor-alert-webhook/) を参照してください。

## 2026年7月28日 {#july-28-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - TiDB v7.5.6 以降または v8.5.2 以降の [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) クラスターで、データベース監査ログがパブリックプレビューで利用可能になりました。

        この機能は、実行された SQL文を含むユーザーアクセスアクティビティを記録し、監査ログを Amazon S3、Google Cloud Storage (GCS)、または Azure Blob Storage に書き込むことをサポートし、特定の SQL ユーザーに対してどのイベントを取得するかを制御するフィルタールールを設定できます。

        詳細については、[TiDB Cloud Dedicatedデータベース監査ログ (Preview)](/tidb-cloud/tidb-cloud-auditing.md) を参照してください。

## 2026年7月21日 {#july-21-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - [Top RU](/tidb-cloud/top-ru.md)（パブリックプレビュー）が、[TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) で次の追加リージョンをサポートするようになりました。

        - Alibaba Cloud: `Jakarta (ap-southeast-5)`

      この機能は、分単位で RU 消費量の多い上位の SQL を表示し、最もリソースを消費するクエリをすばやく特定してコストを削減するのに役立ちます。

## 2026年7月14日 {#july-14-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) のクロスリージョンリストアを強化しました。

        リストア先のリージョンに事前割り当て済みの CIDR ブロックがない場合でも、**Restore** ページで直接 CIDR ブロックを作成できるようになり、リストアを開始する前にそのリージョンでクラスターを手動作成する必要がなくなりました。

## 2026年7月9日 {#july-9-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - 新しい [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) クラスターのデフォルト TiDB バージョンを [v8.5.6](https://docs.pingcap.com/tidb/stable/release-8.5.6/) から [v8.5.7](https://docs.pingcap.com/tidb/stable/release-8.5.7/) にアップグレードしました。

## 2026年7月7日 {#july-7-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - Datadog 統合をサポートしました（パブリックプレビュー）。

        [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) インスタンスの主要なメトリクスを [Datadog](https://www.datadoghq.com/) に送信し、一元的な監視とアラートを行うように TiDB Cloud を設定できるようになりました。

        詳細については、[TiDB CloudとDatadogを統合する](https://docs.pingcap.com/tidbcloud/monitor-datadog-integration-for-tidb-x/?plan=essential) を参照してください。

- **TiDB Cloud Premium**

    - Datadog 統合をサポートしました（パブリックプレビュー）。

        [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium) インスタンスの主要なメトリクスを [Datadog](https://www.datadoghq.com/) に送信し、一元的な監視とアラートを行うように TiDB Cloud を設定できるようになりました。

        詳細については、[TiDB CloudとDatadogを統合する](https://docs.pingcap.com/tidbcloud/monitor-datadog-integration-for-tidb-x/?plan=premium) を参照してください。

**コンソールの変更**

- [TiDB Cloud コンソール](https://tidbcloud.com/) でパブリックプレビュー機能に使用するラベルを `PREVIEW` に標準化し、これまで混在していた `BETA` と `PREVIEW` の使用を置き換えました。

**API の変更**

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 向けに changefeed API エンドポイントが導入され、change data capture (CDC) changefeed をプログラムで管理できるようになりました。

        これらのエンドポイントを使用して、Apache Kafka、MySQL、Amazon S3、Google Cloud Storage (GCS)、Azure Blob Storage などのダウンストリームシステムへのリアルタイムデータレプリケーションのために、changefeed の作成、一覧表示、取得、削除、一時停止、再開、スケールを行えます。

        詳細については、[Changefeed API v1beta1 Reference](https://docs.pingcap.com/tidbcloud/api/v1beta1/dedicated/#tag/Changefeed) を参照してください。

## 2026年6月30日 {#june-30-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) の安定性、セキュリティ、運用エクスペリエンスを強化しました。以下の機能強化と変更は、新しく作成された TiDB Cloud Essential インスタンスに段階的に展開されています。

        - **接続エクスペリエンスの改善**: 新しく作成された TiDB Cloud Essential インスタンスでスタンドアロンエンドポイントをサポートし、これらのインスタンスへの接続時に必須の[アカウントプレフィックス](/tidb-cloud/select-cluster-tier.md#user-name-prefix)を含める必要がなくなりました。
        - **root パスワードの変更をサポート**: TiDB Cloud コンソールから root パスワードを直接変更できます。
        - **データインポートエクスペリエンスの強化**: データインポートページでソースと宛先のフィールドを入力した後、**Test Bucket Access** をクリックして、データをインポートする前に指定したオブジェクトストレージバケットへのアクセスを確認できます。さらに、インポートページにインポート対象ファイルのサイズが表示されるようになり、インポート操作の可視性と管理性が向上しました。
        - **Branch 機能の提供状況を更新**: **2026年7月14日**以降、新しく作成された TiDB Cloud Essential インスタンスでは [Branch](/tidb-cloud/branch-overview.md) 機能がサポートされなくなります。この日付より前に作成された既存の TiDB Cloud Essential インスタンスは影響を受けません。Branch 機能は [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter) では引き続き利用可能です。
        - **インポートおよびエクスポート機能を更新**: セキュリティ強化のため、ローカルファイルからのデータインポートおよびローカルファイルへのデータエクスポートはサポートされなくなりました。
        - **DB 監査ログの保存要件を更新**: セキュリティおよびコンプライアンス上の理由により、監査ログ保持用の外部ストレージロケーションを指定する必要があります。
        - [Changefeed](/tidb-cloud/essential-changefeed-overview.md) は **2026年7月1日**から課金対象機能として利用可能になります。

      これらの機能は段階的に展開されています。早期アクセスについては [support@pingcap.com](mailto:support@pingcap.com) までお問い合わせください。

    - [Top RU](/tidb-cloud/top-ru.md) が、以下のリージョンの [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) でパブリックプレビューとして利用可能になりました。

        - Alibaba Cloud: `Singapore (ap-southeast-1)` および `Tokyo (ap-northeast-1)`

      この機能は、1分単位で RU 消費量が上位の SQL文を表示し、最もリソースを消費するクエリをすばやく特定してコスト削減に役立てることができます。

      この機能は段階的に展開されています。早期アクセスについては [support@pingcap.com](mailto:support@pingcap.com) までお問い合わせください。

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) クラスターのバックアップおよび復元フローを改善しました。

        - TiDB Cloud Dedicated の **Restore** ページには、**Restore From Region** オプションが含まれなくなりました。TiDB Cloud Dedicated ではバックアップデータがクラスターと同じリージョンに暗黙的に保存されるため、復元元のリージョンを選択する必要がなくなりました。
        - **Restore to Region** オプションの名前が **Cloud Provider & Region** に変更されました。

      詳細については、[データを新しいクラスターに復元する](/tidb-cloud/backup-and-restore.md) を参照してください。

- **TiDB Cloud Lake**

    - TiDB Cloud Lake がパブリックプレビューになりました。

        TiDB Cloud Lake は、モダンな分析および AI 指向のデータワークフロー向けの、TiDB Cloud におけるクラウドネイティブな分析ウェアハウスです。弾力的なウェアハウス、ANSI SQL 分析、オブジェクトストレージ、全文検索、ベクトル検索、地理空間分析を 1つのマネージドサービスで提供し、個別の分析インフラを管理することなく、構造化データおよび半構造化データを分析できるよう支援します。

        このパブリックプレビューでは、弾力的なウェアハウスで SQL 分析を実行し、組み込みの検索機能を BI、ログ分析、セマンティック検索、その他のモダンな分析および AI のユースケースに活用できます。

        TiDB Cloud Lake を試すには、[TiDB Cloud コンソール](https://tidbcloud.com/) にログインし、左側のナビゲーションペインで **My Lake** をクリックしてから、右上隅の **Try TiDB Cloud Lake** をクリックします。

        詳細については、[TiDB Cloud Lake ドキュメント](https://docs.pingcap.com/tidbcloudlake/) を参照してください。

**今後の課金調整**

- 以下の課金調整が [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential) に対して適用されます。

    - **最小 RCU 課金の更新**: **2026年8月1日**から、最小 RCU 値は設定された最大 RCU 値に基づいて自動的に決定されます（最小 RCU = 0.1 × 設定された最大 RCU、下限は 2,000 RCU）。実際の使用量が最小 RCU しきい値を下回る場合、TiDB Cloud は最小 RCU 値に基づいて料金を計算します。**2026年7月1日より前に作成された既存インスタンス**については、この最小 RCU 課金ポリシーの実施は延期され、正確な適用日は後日発表されます。
    - **追加の課金対象機能**: バックアップ使用量およびネットワーク外向きトラフィックの料金は **2026年9月1日** に適用開始となります。詳細については、[TiDB Cloud Essential pricing](https://www.pingcap.com/tidb-cloud-essential-pricing-details/) を参照してください。

## 2026年6月16日 {#june-16-2026}

**全般的な変更**

- [Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md) にドメイン検証を追加しました。

    次のシナリオでは、**Allowed Email Domains** フィールドが必須です。セキュリティを向上させるため、このフィールドに入力する前にドメインを検証する必要があります。

    - OIDC または SAML 認証方式の自動プロビジョニングを有効にする場合
    - SAML 認証方式の SCIM プロビジョニングを有効にする場合

  詳細については、[OIDC と SAML のドメインの追加と検証](/tidb-cloud/tidb-cloud-org-sso-authentication.md#add-and-verify-domains-for-oidc-and-saml) を参照してください。

## 2026年6月9日 {#june-9-2026}

**全般的な変更**

- **TiDB Cloud Starter**

    - [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter)に[全文検索](https://docs.pingcap.com/ai/vector-search-full-text-search-python/)（パブリックプレビュー）用の新しい AWS リージョンを追加しました: `N. Virginia (us-east-1)` 。この機能は、以下の AWS リージョンで利用可能になりました。

        - `Tokyo (ap-northeast-1)`
        - `Oregon (us-west-2)`
        - `N. Virginia (us-east-1)`
        - `Frankfurt (eu-central-1)`
        - `Singapore (ap-southeast-1)`

<CustomContent language="en,zh">

**高可用性の変更**

- **TiDB Cloud Essential**

    - 2026年6月9日以降に新たに作成される[TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)インスタンスは、単一のアベイラビリティゾーンにデプロイされ、リージョン高可用性はサポートされません。

        リージョン高可用性とクロスAZフェイルオーバーが必要な場合は、 [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium)を選択することを検討してください。

        この変更は、2026年6月9日より前に作成されたTiDB Cloud Essentialインスタンスには影響しません。

</CustomContent>

**APIの変更**

- **TiDB Cloud Premium**

    - [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium)向けに以下のバックアップAPIエンドポイントを導入し、組織内のアクティブなインスタンスと削除されたインスタンスの両方を一元的に管理できるようにします。

        - [バックアップの一覧を表示](https://docs.pingcap.com/tidbcloud/api/v1beta2/#tag/Backup/operation/BackupService_ListBackups): 組織内のアクティブなTiDB Cloud Premiumインスタンスと削除済み（ごみ箱内）インスタンスの両方のバックアップを一覧表示します。
        - [バックアップを削除する](https://docs.pingcap.com/tidbcloud/api/v1beta2/#tag/Backup/operation/BackupService_DeleteBackup): `backupId`によって組織内の特定のバックアップを削除します。

## 2026年6月2日 {#june-2-2026}

**全般的な変更**

- **TiDB Cloud Starter**

    - 多数の[TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter)インスタンスとブランチを必要とする組織向けに[Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)を導入します。

        デフォルトでは、 TiDB Cloud を有料で利用している組織ごとに、合計で最大 100 個のTiDB Cloud Starterインスタンスとブランチを作成できます。各ブランチは個別のインスタンスとしてカウントされます。この制限を超える場合は[Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)を申請してください。

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)の Top RU が、以下のリージョンでパブリックプレビューとして利用可能になりました。

        - AWS: `N. Virginia (us-east-1)` 、 `Tokyo (ap-northeast-1)`

        この機能は、RUを最も多く消費するSQL文を分単位で表示し、最もリソースを消費するクエリを迅速に特定してコスト削減に役立てます。

        この機能は段階的に展開されます。早期アクセスをご希望の場合は、 [support@pingcap.com](mailto:support@pingcap.com)までお問い合わせください。

- **TiDB Cloud Premium**

    - [TiDB Cloud Premium](/tidb-cloud/select-cluster-tier.md#premium)インスタンスの Alibaba Cloud で二重層データ暗号化をサポートします。

        Alibaba Cloud Key Management Service (KMS) にある独自のキーを使用して保存データを暗号化できるため、データセキュリティとコンプライアンスをより詳細に管理できます。

        この機能はリクエストに応じて利用できるようになりました。詳細については、 [Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md)を参照してください。

    - TiDB Cloud Premiumインスタンス向けに、**Metrics**ページ（**Instance Overview**タブ）に2つの新しいTTL監視メトリクスを追加します。

        - Table Count by TTL Schedule Delay
        - TTL Insert/Delete Rows by Day

        これらのメトリクスは、TTL ジョブの健全性を観察し、データ保持の問題を検出するのに役立ちます。詳細については、 [TiDB Cloud Premium の組み込みメトリクス](/tidb-cloud/premium/built-in-monitoring-premium.md)を参照してください。

**APIの変更**

- **TiDB Cloud Starter**

    - 有料で利用している組織のうち、[Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)に登録されていない組織の場合、 TiDB Cloud API では、 TiDB Cloud Starterインスタンスとブランチの合計数が 100 個という制限が適用され、各ブランチは個別のインスタンスとしてカウントされます。

        - 制限に達すると、新しいTiDB Cloud Starterインスタンスまたはブランチを作成するためのAPIリクエストは拒否されます。
        - この制限を超える場合は[Instance Capacity Plan](https://www.pingcap.com/programs/agentic-ai-instance-capacity)を申請してください。

## 2026年5月26日 {#may-26-2026}

**全般的な変更**

- **TiDB Cloud Starter**

    - [TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter)で[全文検索](https://docs.pingcap.com/ai/vector-search-full-text-search-python/)(パブリックプレビュー) 用の新しい AWS リージョンが 2つ追加されました: `Tokyo (ap-northeast-1)`と`Oregon (us-west-2)` 。この機能は、以下の AWS リージョンで利用可能になりました。

        - `Tokyo (ap-northeast-1)`
        - `Oregon (us-west-2)`
        - `Frankfurt (eu-central-1)`
        - `Singapore (ap-southeast-1)`

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)の Top RU が、以下のリージョンでパブリックプレビューとして利用可能になりました。

        - AWS: `Oregon (us-west-2)` 、 `Frankfurt (eu-central-1)` 、 `Singapore (ap-southeast-1)`

        この機能は、RUを最も多く消費しているSQL文を分単位の粒度で表示し、リソースを大量に消費するクエリを迅速に特定してコスト削減に役立てます。

        この機能は段階的に展開されます。早期アクセスをご希望の場合は、 [support@pingcap.com](mailto:support@pingcap.com)までお問い合わせください。

**APIの変更**

- TiDB Cloud IAM API（v1beta1）は、組織メンバーをプログラムで管理することをサポートします。

    新しい`/members`エンドポイントを使用すると、組織のメンバーシップと役割の割り当てを管理できます。これらのエンドポイントを使用して、特定の役割を持つ新規メンバーのオンボーディング、責任の変更に伴う権限の調整、組織を離れるメンバーの削除など、ユーザーライフサイクル管理タスクを自動化できます。

    詳細については、 [TiDB Cloud IAM API](https://docs.pingcap.com/tidbcloud/api/v1beta1/iam/#tag/Member)を参照してください。

## 2026年5月19日 {#may-19-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)で Recycle Bin 機能が利用可能になりました。Recycle Bin には、有効なバックアップが存在する削除済みTiDB Cloudリソースのデータが保存されます。

        バックアップが存在するTiDB Cloud Essentialインスタンスが削除されると、そのバックアップファイルは Recycle Bin に移動されます。自動バックアップによって作成されたバックアップファイルは、指定された期間、Recycle Bin に保持されます。データ損失を防ぐため、保持期間が終了する前に、新しいTiDB Cloud Essentialインスタンスにデータを復元してください。なお、 TiDB Cloud Essentialインスタンス**にバックアップがない**場合、削除されたインスタンスは Recycle Bin に表示されません。

        詳細については、 [バックアップと復元](/tidb-cloud/backup-and-restore-serverless.md#restore-from-recycle-bin)を参照してください。

    - [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)の Top RU が、以下のリージョンでパブリックプレビューとして利用可能になりました。

        - Alibaba Cloud: `Mexico (na-south-1)`

        この機能は、RUを最も多く消費しているSQL文を分単位の粒度で表示し、リソースを大量に消費するクエリを迅速に特定してコスト削減に役立てます。

        この機能は段階的に展開されます。早期アクセスをご希望の場合は、 [support@pingcap.com](mailto:support@pingcap.com)までお問い合わせください。

## 2026年5月12日 {#may-12-2026}

**全般的な変更**

- **TiDB Cloud Premium**

    - `AVG RU/s`メトリクスを[TiDB Cloud Premium](https://docs.pingcap.com/tidbcloud/premium/?plan=premium)の**Metrics**ページに追加します。

        `AVG RU/s`は、選択した時間範囲における1秒あたりの平均RU消費数を表示し、リソース消費をよりよく理解するのに役立ちます。

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)は、**Japan East** および **East US 2** の Microsoft Azure で一般提供 (GA) になりました。

        TiDB Cloud Dedicatedは、99.99%の稼働率SLAを備えた3つのAZ構成による高可用性、 TiFlashによる完全なHTAP、独立したコンピューティングとストレージのスケーリング、PingCAP SREによる完全マネージド運用、シームレスなデータインポートと移行、PITRによる継続的なバックアップ、エンタープライズグレードのセキュリティ、および統合された可観測性を提供します。また、一括データインポート、MySQLやその他のソースからの移行、ダウンストリームシステムへのリアルタイムレプリケーションもサポートしています。[Azure Marketplace](https://azuremarketplace.microsoft.com/)をご利用の場合は、Azure MarketplaceからTiDB Cloud Dedicatedをサブスクライブすることもできます。

        詳細については、 [プレビュー版から本番環境へ：Microsoft Azure 上のTiDB Cloud Dedicatedが一般提供開始](https://www.pingcap.com/blog/tidb-cloud-dedicated-ga-microsoft-azure/)を参照してください。

## 2026年4月28日 {#april-28-2026}

**全般的な変更**

- **TiDB Cloud Premium**

    - [TiDB Cloud Premium](https://docs.pingcap.com/tidbcloud/premium/?plan=premium)は、現在AWS<CustomContent language="en,zh">とAlibaba Cloud</CustomContent>でパブリックプレビュー中です。

        [TiDB X](/tidb-cloud/tidb-x-architecture.md)カーネルを搭載したTiDB Cloud Premiumは、ハイパースケール、妥協のないパフォーマンス、そしてクラウドネイティブな消費モデルによるコスト効率を必要とする、ミッションクリティカルなエンタープライズワークロード向けに特別に設計されています。

        TiDB Cloud Premium は[TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)と[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)の間のギャップを埋めるものです。

        - TiDB Cloud Essentialと比較して、 TiDB Cloud Premiumはコンピューティング、ストレージ、ネットワークの各レイヤーにおいて大幅に強化された分離性を提供し、重要なワークロードに対して予測可能なパフォーマンスを保証します。同時に、柔軟性の高いオンデマンドのスケーリングモデルを維持しており、運用上のオーバーヘッドなしにコンピューティングキャパシティを個別に拡張できます。
        - TiDB Cloud Dedicatedと比較して、 TiDB Cloud Premiumはアイドル状態の余裕を排除することでコスト効率を向上させ、実際に使用したパフォーマンスに対してのみ料金を支払えます。

        TiDB Cloud Premium の詳細については、 [TiDB Cloud Premium: ミッションクリティカルなSQLのパブリックプレビュー](https://www.pingcap.com/blog/tidb-cloud-premium-public-preview/)を参照してください。

        TiDB Cloud Premium を試すには、 [TiDB Cloudコンソール](https://tidbcloud.com/)に移動し、 **Create Resource**をクリックして、プランとして**Premium**を選択します。詳細については、 [TiDB Cloud Premiumインスタンスを作成します](/tidb-cloud/premium/create-tidb-instance-premium.md)を参照してください。

- **TiDB Cloud Dedicated**

    - TiProxyがAWS上の[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターで一般提供開始となりました。接続管理と負荷分散機能が強化され、データベースの信頼性とパフォーマンスが向上します。

        TiProxyの主な特徴：

        - スケーリング操作およびローリングアップグレード中も、クライアントとの永続的な接続を維持します。
        - リソース利用効率を向上させるため、TiDBノード全体にトラフィックを均等に分散します。

        実装の詳細については、 [TiProxyの概要](/tidb-cloud/tiproxy-overview-for-cloud.md)を参照してください。

**コンソールの変更**

- TiDB Cloud StarterおよびEssentialのパブリックエンドポイントにおけるファイアウォールルールの管理エクスペリエンスを改善します。

    TiDB Cloudコンソールに、 TiDB Cloud StarterおよびEssentialのパブリックエンドポイントのファイアウォールルールを管理するための簡素化されたダイアログが追加されました。現在のIPアドレスを追加したり、AWSホストインスタンスに対してすべてのAWS IPアドレスからのアクセスを許可したり、IPアドレスまたはIPアドレス範囲を1か所で手動で指定したりできます。

    詳細については、 [ファイアウォールルールの作成と管理](/tidb-cloud/configure-serverless-firewall-rules-for-public-endpoints.md#create-and-manage-a-firewall-rule)を参照してください。

**APIの変更**

- 以下のリソースを自動的かつ効率的に管理するためのTiDB Cloud Premium API（v1beta2）をご紹介します。

    - **TiDB Cloud Premium Instance**：パスワード、CA証明書、クラウドプロバイダー情報など、 TiDB Cloud Premiumインスタンスのライフサイクルと構成を管理します。
    - **Backup**： TiDB Cloud Premiumインスタンスのバックアップを管理します。バックアップベースのリストア機能も含まれます。
    - **Region**： TiDB Cloud Premiumインスタンスを作成するために利用可能なリージョンを取得します。

    詳細については、 [TiDB Cloud Premium API](https://docs.pingcap.com/tidbcloud/api/v1beta2/)を参照してください。

## 2026年4月14日 {#april-14-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - 新しい[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターのデフォルトの TiDB バージョンを[v8.5.5](https://docs.pingcap.com/tidb/stable/release-8.5.5/)から[v8.5.6](https://docs.pingcap.com/tidb/stable/release-8.5.6/)にアップグレードします。

    - [TiDB Cloud Clinic](/tidb-cloud/tidb-cloud-clinic.md)のTop SQLページは、AWS 上でホストされている[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターの TiKV ネットワークトラフィックと論理 I/O メトリックの収集と表示をサポートするようになりました。

**コンソールの変更**

- すべてのTiDB Cloudプラン ( TiDB Cloud Starter、 Essential、 Dedicatedなど) で[TiDB Cloudコンソール](https://tidbcloud.com)のエクスペリエンスを統一します。以下の機能が利用可能になりました。

    - **[My TiDB](https://tidbcloud.com/tidbs) ホームページ**：リソースビューとプロジェクトビューの両方を備えた、新しい組織レベルのホームページ。

        - リソースビューには、すべてのプランにわたるTiDB Cloudリソースが一覧表示されます。
        - プロジェクトビューでは、TiDB Cloudのリソースをプロジェクトごとに整理し、組織内のプロジェクトを管理できます。

    - **統一されたリソース作成ワークフロー**：単一の作成フローが、 TiDB Cloud Starter、 Essential、 Dedicatedを含むすべてのTiDB Cloudリソースタイプに適用されます。

    - **TiDB X プロジェクトのサポート**: TiDB X インスタンス ( [TiDB Xアーキテクチャ](/tidb-cloud/tidb-x-architecture.md)上に構築されたサービス指向のTiDB Cloudオファリング、 TiDB Cloud StarterやEssentialなど) は、作成後にプロジェクトにオプションで割り当てたり、プロジェクト間で移動したりできるようになりました。

    - **インスタンスレベルのロール**：ロールの割り当てを個々のTiDB Xインスタンスにスコープ設定できるようになり、プロジェクト内でのきめ細かなアクセス制御が可能になります。

    - **用語の更新**： TiDB Cloud StarterおよびEssential**クラスター**は、コンソール全体でTiDB Cloud StarterおよびEssential**インスタンス**に名称変更されました。

    - **変更案内ツアー**：既存ユーザー向けに、構造変更について説明するガイド付きウォークスルーを実施し、移行期間中の混乱を軽減します。

    詳細については、 [TiDB Cloudのリソースとプロジェクトを管理する](/tidb-cloud/manage-projects-and-resources.md)および[TiDB Xインスタンスのプロジェクト移行に関するFAQ](/tidb-cloud/tidbx-instance-move-faq.md)を参照してください。

**APIの変更**

- TiDB Cloud StarterおよびEssentialインスタンスの`project_id`の値は、 TiDB Cloudコンソールでプロジェクト間でインスタンスを移動できるため、**変更される可能性があります**。 `project_id`の値をハードコーディングしないでください。

- [アクセス可能なプロジェクトをすべて一覧表示します](https://docs.pingcap.com/tidbcloud/api/v1beta/#tag/Project/operation/ListProjects)エンドポイントに`type`フィールドを追加します。

    - アプリケーションがプロジェクト応答から`id`および`name`フィールドのみを読み取る場合は、変更は必要ありません。
    - [プロジェクトの種類](/tidb-cloud/tidbx-instance-move-faq.md#what-project-types-are-available-in-tidb-cloud)を区別する必要がある場合 (たとえば、Dedicated プロジェクト、TiDB X プロジェクト、または TiDB X 仮想プロジェクトをフィルターするため)、 `type`フィールドの読み取りを開始します。

詳細については、 [TiDB Cloud StarterおよびEssential向けプロジェクトAPI移行ガイド](/tidb-cloud/tidbx-starter-essential-project-api-migration-guide.md)を参照してください。

## 2026年4月8日 {#april-8-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターにおけるクラウドストレージデータのインポートエクスペリエンスを向上させます。

        インポートプロセスは、接続、宛先マッピング、事前チェックの3ステップウィザードに簡素化され、Amazon S3、Google Cloud Storage、Azure Blob Storageに対応した**Import data from Cloud Storage**のエントリポイントが統一されました。新しいフローでは、単一ファイルURIとワイルドカードパターンによる手動ファイルマッピングがサポートされ、事前チェックステップではインポート実行前にソースファイルをスキャンしてマッピングをプレビューするため、構成上の問題を早期に発見し、インポートの失敗を減らせます。

        詳細については、以下の資料を参照してください。

        - [クラウドストレージからTiDB Cloud DedicatedにCSVファイルをインポートする](/tidb-cloud/import-csv-files.md)
        - [クラウドストレージからTiDB Cloud DedicatedにApache Parquetファイルをインポートする](/tidb-cloud/import-parquet-files.md)

## 2026年3月31日 {#march-31-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - プライベートエンドポイントの許可リストの設定をサポートします。

        [TiDB Cloudコンソール](https://tidbcloud.com)で許可リストを設定することで、プライベートエンドポイントへのアクセスをより簡単に保護および管理できるようになりました。許可リストでは、接続を許可するAWS VPCエンドポイントIDとAlibaba CloudエンドポイントIDを指定できます。

        詳細については、以下の資料を参照してください。

        - [AWS のプライベートエンドポイント経由で接続します](/tidb-cloud/set-up-private-endpoint-connections-serverless.md)
        - [Alibaba Cloudとプライベートエンドポイント経由で接続](/tidb-cloud/set-up-private-endpoint-connections-on-alibaba-cloud.md)

    - Prometheusメトリクス統合を有効にする（PREVIEW）。

        [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)は、クラスターレベルでPrometheusとの連携を管理します。この機能により、 TiDB Cloud EssentialクラスターからPrometheusへメトリクスをシームレスに送信でき、統合プラットフォーム上で高度なアラート機能を実現できます。

        統合手順については、 [TiDB CloudをPrometheusおよびGrafanaと統合する](/tidb-cloud/prometheus-grafana-integration.md)を参照してください。

## 2026年3月24日 {#march-24-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - セキュリティ追跡を改善するために、 TiDB Cloudの [コンソール監査ログ](/tidb-cloud/tidb-cloud-console-auditing.md)に**Public Endpoint**ステータスを追加します。

**コンソールの変更**

- 値のばらつきが大きい指標の視覚化を向上させるため、対数Y軸をサポートします。高値域と低値域の変動が明確に表示されるため、異常値を特定しやすくなります。

## 2026年3月10日 {#march-10-2026}

**全般的な変更**

- **TiDB Cloud Essential**

    - データフローシナリオにおけるプライベートリンク接続でのAmazon MSK Provisionedをサポートします。

        [TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)は、 [Amazon MSK Provisioned](https://docs.aws.amazon.com/msk/latest/developerguide/msk-provisioned.html)クラスターへのプライベートリンク接続の作成をサポートするようになりました。この機能により、トラフィックを公共のインターネットに公開することなく、Amazon MSK Provisioned クラスターへの変更フィードのプライベートネットワーク接続が可能になります。

        詳細については、 [プライベートリンク接続を介してAmazon MSK Provisionedに接続します](/tidb-cloud/serverless-private-link-connection-to-amazon-msk.md)を参照してください。

## 2026年3月3日 {#march-3-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - Amazon S3シンクの変更フィードは、認証にAWSロールARNを使用することをサポートしています。

        [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターでは、既存の AK/SK 認証方法に加え、 IAMロール ARN を使用して Amazon S3 シンクの変更フィードを設定できるようになりました。この機能により、有効期限の短い認証情報と自動ローテーションが可能になり、セキュリティが強化されるとともに、シークレット管理が簡素化され、最小権限の原則がサポートされます。

        詳細については、 [クラウドストレージへのシンク](/tidb-cloud/changefeed-sink-to-cloud-storage.md)を参照してください。

    - TiKVおよびTiFlashのストレージ使用量計算を改善します。

        メトリクスおよびアラートシステムにおけるTiKVおよびTiFlashストレージ使用量の計算に、WALファイルと一時ファイルが組み込まれるようになり、より正確な容量および使用状況の監視が可能になりました。

        詳細については、 [TiDB Cloud の組み込みメトリクス](/tidb-cloud/built-in-monitoring.md)を参照してください。

## 2026年2月10日 {#february-10-2026}

**全般的な変更**

- **TiDB Cloud Starter**

    - 新しい[TiDB Cloud Starter](/tidb-cloud/select-cluster-tier.md#starter)クラスターのデフォルトの TiDB バージョンを[v7.5.6](https://docs.pingcap.com/tidb/stable/release-7.5.6)から[v8.5.3](https://docs.pingcap.com/tidb/stable/release-8.5.3)にアップグレードします。

- **TiDB Cloud Essential**

    - 組み込みアラート機能をサポートします。

        組み込みのアラート機能を使用すると、メール、Slack、Zoom、Flashduty、PagerDutyを通じて即座にアラートを受信できます。また、アラートの種類ごとに特定のしきい値を定義することで、アラートをカスタマイズすることも可能です。

        詳細については、 [TiDB Cloudの組み込みアラート機能](https://docs.pingcap.com/tidbcloud/monitor-built-in-alerting/?plan=essential)を参照してください。

- **TiDB Cloud Dedicated**

    - Azure Blob Storageからのデータインポートにおけるプライベートリンク接続をサポートします。

        Azure Blob Storage から[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターにデータをインポートする際、接続方法としてプライベートリンクを選択し、パブリックインターネットではなく Azure プライベートエンドポイント経由で接続できるようになりました。この機能により、パブリックアクセスが制限されているストレージアカウントでも、安全でネットワーク分離されたデータインポートが可能になります。

        詳細については、[クラウドストレージからサンプルデータ（SQLファイル）をインポートする](/tidb-cloud/import-sample-data.md)、[クラウドストレージからCSVファイルをインポートする](/tidb-cloud/import-csv-files.md)、および[クラウドストレージからApache Parquetファイルをインポートする](/tidb-cloud/import-parquet-files.md)を参照してください。

    - セキュリティ追跡を強化するため、 TiDB Cloudのコンソール監査ログに"Enable/Disable Public Endpoint"イベントを追加します。

## 2026年2月3日 {#february-3-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - 変更フィードデータをAzure Blob Storageにシンクすることをサポートします。

        [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)は、変更フィードデータをAzure Blob Storageに直接保存する機能をサポートするようになりました。この機能により、Azureベースのユーザーは、変更データを効率的にアーカイブして、下流の分析や長期保存に活用できます。また、中間メッセージキューが不要になるためコスト削減にもつながり、既存のAmazon S3およびGoogle Cloud Storage（GCS）シンクとのフォーマット互換性も維持されます。

        詳細については、 [クラウドストレージへのシンク](/tidb-cloud/changefeed-sink-to-cloud-storage.md)を参照してください。

## 2026年1月27日 {#january-27-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - FlashdutyとPagerDutyをアラート購読チャネルとしてサポートします。

        これらの統合機能は、インシデント管理プロセスを効率化し、運用上の信頼性を向上させるように設計されています。

        詳細については、 [Flashduty経由で購読する](/tidb-cloud/monitor-alert-flashduty.md)および[PagerDuty経由で購読する](/tidb-cloud/monitor-alert-pagerduty.md)を参照してください。

## 2026年1月20日 {#january-20-2026}

**全般的な変更**

- **TiDB Cloud Starter**

    - 実際のクライアント IP アドレスを [スロークエリ](/tidb-cloud/tune-performance.md#slow-query)と[`INFORMATION_SCHEMA.PROCESSLIST`](/information-schema/information-schema-processlist.md)テーブル (ベータ版) に表示します。

        TiDB CloudはクライアントIPパススルーをサポートするようになり、スロークエリビューと`INFORMATION_SCHEMA.PROCESSLIST`テーブルで、ロードバランサー（LB）のIPアドレスではなく、実際のクライアントIPアドレスを表示できるようになりました。この機能により、データベースリクエストの真の送信元を正確に特定し、トラブルシューティングと分析を改善できます。

        現在、この機能はベータ版であり、AWSリージョン`Frankfurt (eu-central-1)`でのみ利用可能です。

- **TiDB Cloud Essential**

    - データ移行をサポートします（ベータ版）。

        [TiDB Cloudコンソール](https://tidbcloud.com)のデータ移行機能を使用すると、MySQL 互換データベースから[TiDB Cloud Essential](/tidb-cloud/select-cluster-tier.md#essential)クラスターへデータをシームレスに移行できます。

        - サポートされているソースデータベースには、セルフホスト型MySQL、Amazon RDS、Alibaba Cloud RDS、PolarDBなど、さまざまなMySQL互換システムが含まれます。
        - データ移行にサポートされている接続方法には、使いやすさとエンタープライズグレードのセキュリティの両方を確保するために、パブリック接続とPrivateLinkが含まれます。

            - **パブリック接続**：安全で暗号化されたチャネルを使用して、インターネット経由でソースデータベースに迅速に接続します。
            - **PrivateLink** ：ソースVPCとTiDB Cloud間の安全でプライベートな接続を確立し、パブリックインターネットをバイパスすることで、最大限のデータプライバシーとネットワークレイテンシーの低減を実現します。

        現在、データ移行機能は論理モードのみをサポートしています。

        詳細については、 [データ移行を使用して既存データと増分データを移行する](/tidb-cloud/migrate-from-mysql-using-data-migration.md)および[データ移行を使用して増分データを移行する](/tidb-cloud/migrate-incremental-data-from-mysql-using-data-migration.md)を参照してください。

    - [スロークエリ](/tidb-cloud/tune-performance.md#slow-query)ビュー、[DB監査ログ](/tidb-cloud/essential-database-audit-logging.md)、および[`INFORMATION_SCHEMA.PROCESSLIST`](/information-schema/information-schema-processlist.md)テーブル (ベータ版) に実際のクライアント IP アドレスを表示

        TiDB CloudはクライアントIPパススルーをサポートするようになり、スロークエリビュー、DB監査ログ、および`INFORMATION_SCHEMA.PROCESSLIST`テーブルで、ロードバランサー（LB）のIPアドレスではなく、実際のクライアントIPアドレスを表示できるようになりました。この機能により、データベースリクエストの真の発生源を正確に特定し、トラブルシューティングと分析を改善できます。

        現在、この機能はベータ版であり、AWSリージョン`Frankfurt (eu-central-1)`でのみ利用可能です。

**コンソールの変更**

- プランに応じたサポートオプションにより、サポート体験を向上させます。

    [TiDB Cloudコンソール](https://tidbcloud.com/)では、すべてのサブスクリプションプランにおいてサポート体験を向上させるため、プランに応じたサポートオプションを提供開始しました。これらのアップデートには以下が含まれます。

    - **プランに応じたサポートのリダイレクト**：クラスター概要ページで、**Actions**列の**Get Support**を選択すると、サブスクリプションプランに基づいて最も適切なリソースにリダイレクトされます。Basicプランのユーザーは**Support Plan**パネルに、有料プランのユーザーは**Support Portal**に誘導されます。
    - **ヘルプセンターメニューの改善**：ヘルプメニュー項目名を**Support Options**と**Support Tickets**に変更し、利用可能なサービスをより適切に反映させます。また、有料プランでのみテクニカルサポートチケットが利用できることを明確にするツールチップを追加します。
    - **明確なコミュニティサポートアクセス**:**Support Plan**オプション内では、Slack と Discord がBasic プランユーザーの主要なテクニカルサポートチャネルとして明確に識別されます。次のドキュメントは、サポートチャネルポリシーとコミュニティアクセスを明確にするために合理化されています: [TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md)、[Connected Careの概要](/tidb-cloud/connected-care-overview.md)、および[Connected Careの詳細](/tidb-cloud/connected-care-detail.md)。
    - **アクション指向のSupport Plan UI** ：**Support Plan**ウィンドウを再設計し、一般的なプラン比較ではなく、現在ご利用のプランで利用可能なサポートオプションを優先的に表示するようにしました。この変更により、現在ご利用のプランに基づいてサポートを受ける方法をすばやく特定できます。

    詳細については、 [TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md)を参照してください。

## 2026年1月15日 {#january-15-2026}

**全般的な変更**

- **TiDB Cloud Dedicated**

    - 新しい[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated)クラスターのデフォルトの TiDB バージョンを[v8.5.4](https://docs.pingcap.com/tidb/stable/release-8.5.4/)から[v8.5.5](https://docs.pingcap.com/tidb/stable/release-8.5.5/)にアップグレードします。
