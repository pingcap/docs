---
title: Quick Start with TiDB Self-Managed
summary: TiUP Playgroundを使ってTiDB Self-Managedを素早く使い始める方法を学び、TiDBがあなたにとって最適な選択肢かどうかを確認しましょう。
---

# TiDB Self-Managedのクイックスタート {#quick-start-with-tidb-self-managed}

このガイドでは、TiDB Self-Managed を最も迅速に使い始める方法を説明します。非本番環境では、以下のいずれかの方法で TiDB データベースをデプロイできます。

- [ローカルテストクラスターをデプロイ](#deploy-a-local-test-cluster)(macOSおよびLinux用)
- [単一のマシン上で本番デプロイをシミュレートする](#simulate-production-deployment-on-a-single-machine)(Linux のみ)

さらに、 [TiDB Playground](https://play.tidbcloud.com/?utm_source=docs&utm_medium=tidb_quick_start)でTiDBの機能を試すこともできます。

> **Note:**
>
> このガイドで説明する導入方法は、クイックスタート**のみを目的として**おり、本番や包括的な機能・安定性テスト**には適していません**。
>
> - セルフホスト型実本番クラスターをデプロイするには、[本番インストールガイド](/production-deployment-using-tiup.md)ガイドを参照してください。
> - TiDB を Kubernetes にデプロイするには、 [Kubernetes 上で TiDB を使い始める](https://docs.pingcap.com/tidb-in-kubernetes/stable/get-started)を参照してください。
> - クラウドで TiDB を管理するには、 [TiDB Cloudクイックスタート](https://docs.pingcap.com/tidbcloud/tidb-cloud-quickstart)を参照してください。

## ローカルテストクラスターをデプロイ {#deploy-a-local-test-cluster}

このセクションでは、単一のmacOSまたはLinuxサーバー上でテスト用のローカルTiDBクラスターを迅速にデプロイする方法について説明します。このようなクラスターをデプロイすることで、TiDBデータベースの基本的なアーキテクチャと、TiDB、TiKV、PD、監視コンポーネントなどの各コンポーネントの動作を習得できます。

<SimpleTab>
<div label="macOS">

分散システムである基本的なTiDBテストクラスターは、通常、2つのTiDBインスタンス、3つのTiKVインスタンス、3つのPDインスタンス、およびオプションのTiFlashインスタンスで構成されます。TiUP Playgroundを使用すると、以下の手順に従ってテストクラスターをすばやくセットアップできます。

1. TiUPをダウンロードしてインストールしてください：

    ```shell
    curl --proto '=https' --tlsv1.2 -sSf https://tiup-mirrors.pingcap.com/install.sh | sh
    ```

    以下のメッセージが表示された場合、 TiUPのインストールは正常に完了しています。

    ```log
    Successfully set mirror to https://tiup-mirrors.pingcap.com
    Detected shell: zsh
    Shell profile:  /Users/user/.zshrc
    /Users/user/.zshrc has been modified to add tiup to PATH
    open a new terminal or source /Users/user/.zshrc to use it
    Installed path: /Users/user/.tiup/bin/tiup
    ===============================================
    Have a try:     tiup playground
    ===============================================
    ```

    上記の出力に表示されているシェルプロファイルのパスをメモしておいてください。次のステップでこのパスを使用する必要があります。

    > **Note:**
    >
    > TiDBはv5.2.0以降、Appleシリコンチップを使用するマシン上で`tiup playground`を実行することをサポートしています。

2. グローバル環境変数を宣言します。

    > **Note:**
    >
    > インストール後、 TiUP は対応するシェルプロファイルファイルの絶対パスを表示します。次のsourceコマンド内の`${your_shell_profile}`を、ステップ 1 で表示されたパスに置き換える必要があります。この場合、 `${your_shell_profile}`はステップ 1 の出力の`/Users/user/.zshrc`です。

    ```shell
    source ${your_shell_profile}
    ```

3. 現在のセッションでクラスターを起動します。

    > **Note:**
    >
    > - 以下の方法で運用されるPlaygroundの場合、デプロイとテストが完了すると、 TiUPは自動的にクラスターデータをクリーンアップします。コマンドを再実行すると、新しいクラスターが作成されます。
    > - データをストレージに保持する場合は、クラスターの起動時に`--tag`フラグを追加します。詳細については、 [TiDBクラスターの起動時に、データを保存するタグを指定します](/tiup/tiup-playground.md#specify-a-tag-when-starting-the-tidb-cluster-to-store-the-data)を参照してください。
    >
    >     ```shell
    >     tiup playground --tag ${tag_name}
    >     ```

    - 最新バージョンの TiDB クラスターを、TiDB インスタンス 1つ、TiKV インスタンス 1つ、PD インスタンス 1つ、 TiFlashインスタンス 1つで起動するには、次のコマンドを実行します。

        ```shell
        tiup playground
        ```

        このコマンドを初めて実行する場合、 TiUPは最新バージョンのTiDBをダウンロードし、クラスターを起動します。

        出力には、クラスターのエンドポイントのリストが表示されます。

        ```log
        🎉 TiDB Playground Cluster is started, enjoy!

        Connect TiDB:    mysql --comments --host 127.0.0.1 --port 4000 -u root
        TiDB Dashboard:  http://127.0.0.1:2379/dashboard
        Grafana:         http://127.0.0.1:3000
        ```

    - TiDBのバージョンと各コンポーネントのインスタンス数を指定するには、次のようなコマンドを実行します。

        ```shell
        tiup playground v8.5.4 --db 2 --pd 3 --kv 3
        ```

        このコマンドは、少なくとも10GiBのメモリと4つのCPUコアを搭載したマシンで実行することをお勧めします。リソースが不足している場合、システムがクラッシュする可能性があります。

        利用可能なすべてのバージョンを表示するには、 `tiup list tidb`を実行してください。

4. TiDBクラスターのエンドポイントにアクセスするには、新しいセッションを開始してください。

    - TiDBデータベースに接続します。

        - TiUPクライアントを使用してTiDBに接続してください。

            ```shell
            tiup client
            ```

        - あるいは、MySQLクライアントを使用してTiDBに接続することもできます。

            ```shell
            mysql --host 127.0.0.1 --port 4000 -u root
            ```

    - Prometheus: [http://127.0.0.1:9090](http://127.0.0.1:9090) 。

    - [TiDB Dashboard](/dashboard/dashboard-intro.md): [http://127.0.0.1:2379/dashboard](http://127.0.0.1:2379/dashboard) 。デフォルトのユーザー名は`root`で、パスワードは空です。

    - Grafana: [http://127.0.0.1:3000](http://127.0.0.1:3000) 。デフォルトのユーザー名とパスワードはどちらも`admin`です。

5. (オプション) 分析用に[TiFlashにデータをロードする](/tiflash/tiflash-overview.md#use-tiflash)。

6. テスト後にクラスターをクリーンアップしてください。

    1. 上記のTiDBサービスを停止するには、 <kbd>Control</kbd> + <kbd>C</kbd>を押してください。

    2. サービス停止後、以下のコマンドを実行してください。

        ```shell
        tiup clean --all
        ```

> **Note:**
>
> TiUP Playgroundはデフォルトでは`127.0.0.1`でリッスンし、サービスはローカルでのみアクセス可能です。サービスを外部からアクセス可能にするには、 `--host`パラメーターを使用してリッスンアドレスを指定し、ネットワークインターフェイスカード（NIC）を外部からアクセス可能なIPアドレスにバインドしてください。

</div>
<div label="Linux">

分散システムである基本的なTiDBテストクラスターは、通常、2つのTiDBインスタンス、3つのTiKVインスタンス、3つのPDインスタンス、およびオプションのTiFlashインスタンスで構成されます。TiUP Playgroundを使用すると、以下の手順に従ってテストクラスターをすばやくセットアップできます。

1. TiUPをダウンロードしてインストールしてください：

    ```shell
    curl --proto '=https' --tlsv1.2 -sSf https://tiup-mirrors.pingcap.com/install.sh | sh
    ```

    以下のメッセージが表示された場合、 TiUPのインストールは正常に完了しています。

    ```log
    Successfully set mirror to https://tiup-mirrors.pingcap.com
    Detected shell: bash
    Shell profile:  /home/user/.bashrc
    /home/user/.bashrc has been modified to add tiup to PATH
    open a new terminal or source /home/user/.bashrc to use it
    Installed path: /home/user/.tiup/bin/tiup
    ===============================================
    Have a try:     tiup playground
    ===============================================
    ```

    上記の出力に表示されているシェルプロファイルのパスをメモしておいてください。次のステップでこのパスを使用する必要があります。

2. グローバル環境変数を宣言します。

    > **Note:**
    >
    > インストール後、 TiUPは対応するシェルプロファイルファイルの絶対パスを表示します。パスに応じて、以下のsourceコマンド内の`${your_shell_profile}`を置き換える必要があります。

    ```shell
    source ${your_shell_profile}
    ```

3. 現在のセッションでクラスターを起動します。

    > **Note:**
    >
    > - 以下の方法で運用されるPlaygroundの場合、デプロイとテストが完了すると、 TiUPは自動的にクラスターデータをクリーンアップします。コマンドを再実行すると、新しいクラスターが作成されます。
    > - データをストレージに保持する場合は、クラスターの起動時に`--tag`フラグを追加します。詳細については、 [TiDBクラスターの起動時に、データを保存するタグを指定します](/tiup/tiup-playground.md#specify-a-tag-when-starting-the-tidb-cluster-to-store-the-data)を参照してください。
    >
    >     ```shell
    >     tiup playground --tag ${tag_name}
    >     ```

    - 最新バージョンの TiDB クラスターを、TiDB インスタンス 1つ、TiKV インスタンス 1つ、PD インスタンス 1つ、 TiFlashインスタンス 1つで起動するには、次のコマンドを実行します。

        ```shell
        tiup playground
        ```

        このコマンドを初めて実行する場合、 TiUPは最新バージョンのTiDBをダウンロードし、クラスターを起動します。

        出力には、クラスターのエンドポイントのリストが表示されます。

        ```log
        🎉 TiDB Playground Cluster is started, enjoy!

        Connect TiDB:    mysql --comments --host 127.0.0.1 --port 4000 -u root
        TiDB Dashboard:  http://127.0.0.1:2379/dashboard
        Grafana:         http://127.0.0.1:3000
        ```

    - TiDBのバージョンと各コンポーネントのインスタンス数を指定するには、次のようなコマンドを実行します。

        ```shell
        tiup playground v8.5.4 --db 2 --pd 3 --kv 3
        ```

        利用可能なすべてのバージョンを表示するには、 `tiup list tidb`を実行してください。

4. TiDBクラスターのエンドポイントにアクセスするには、新しいセッションを開始してください。

    - TiDBデータベースに接続します。

        - TiUPクライアントを使用してTiDBに接続してください。

            ```shell
            tiup client
            ```

        - あるいは、MySQLクライアントを使用してTiDBに接続することもできます。

            ```shell
            mysql --host 127.0.0.1 --port 4000 -u root
            ```

    - Prometheus: [http://127.0.0.1:9090](http://127.0.0.1:9090) 。

    - [TiDB Dashboard](/dashboard/dashboard-intro.md): [http://127.0.0.1:2379/dashboard](http://127.0.0.1:2379/dashboard) 。デフォルトのユーザー名は`root`で、パスワードは空です。

    - Grafana: [http://127.0.0.1:3000](http://127.0.0.1:3000) 。デフォルトのユーザー名とパスワードはどちらも`admin`です。

5. (オプション) 分析用に[TiFlashにデータをロードする](/tiflash/tiflash-overview.md#use-tiflash)。

6. テスト後にクラスターをクリーンアップしてください。

    1. <kbd>Control</kbd> + <kbd>C</kbd>を押してプロセスを停止します。

    2. サービス停止後、以下のコマンドを実行してください。

        ```shell
        tiup clean --all
        ```

> **Note:**
>
> TiUP Playgroundはデフォルトでは`127.0.0.1`でリッスンし、サービスはローカルでのみアクセス可能です。サービスを外部からアクセス可能にするには、 `--host`パラメーターを使用してリッスンアドレスを指定し、ネットワークインターフェイスカード（NIC）を外部からアクセス可能なIPアドレスにバインドしてください。

</div>
</SimpleTab>

## 単一のマシン上で本番へのデプロイをシミュレーションする {#simulate-production-deployment-on-a-single-machine}

このセクションでは、完全なトポロジーを持つ最小のTiDBクラスターをセットアップし、単一のLinuxサーバー上で本番へのデプロイ手順をシミュレートする方法について説明します。

以下では、 TiUPの最小トポロジーの YAML ファイルを使用して TiDB クラスターをデプロイする方法について説明します。

### 準備する {#prepare}

TiDBクラスターをデプロイする前に、ターゲットマシンが以下の要件を満たしていることを確認してください。

- TiDB でサポートされている Linux ディストリビューションがインストールされています。現在推奨されるオペレーティングシステムについては、[TiDBのソフトウェアおよびハードウェア要件](/hardware-and-software-requirements.md#os-and-platform-requirements) を参照してください。
- Linux OSはインターネットにアクセスできる環境にあり、TiDBおよび関連ソフトウェアのインストールパッケージをダウンロードするにはインターネット接続が必要です。

TiDBクラスターの最小トポロジーは、以下のインスタンスで構成されます。

| インスタンス      | 数 | IP       | 設定                     |
| :------ | :--- | :------- | :----------------------------- |
| TiKV    | 3    | 10.0.1.1 | 競合を避けるため、ポート番号には連番を使用してください。 |
| TiDB    | 1    | 10.0.1.1 | デフォルトのポートおよびその他の設定を使用する        |
| PD      | 1    | 10.0.1.1 | デフォルトのポートおよびその他の設定を使用する        |
| TiFlash | 1    | 10.0.1.1 | デフォルトのポートおよびその他の設定を使用する        |
| モニター    | 1    | 10.0.1.1 | デフォルトのポートおよびその他の設定を使用する        |

> **Note:**
>
> インスタンスのIPアドレスはあくまで例です。実際のデプロイメントでは、これらのIPアドレスを実際のIPアドレスに置き換えてください。

対象マシンに対するその他の要件は以下のとおりです。

- `root`ユーザーとそのパスワードが必要です。
- [対象マシンのファイアウォールサービスを停止します](/check-before-deployment.md#check-the-firewall-service-of-target-machines)、または、TiDB クラスターノードに必要なポートを開きます。
- 現在、 TiUPクラスターは、x86_64（AMD64）および ARM 64 アーキテクチャへの TiDB のデプロイをサポートしています。サポートされているオペレーティングシステムと CPU アーキテクチャの組み合わせについては、[OSおよびプラットフォームの要件](/hardware-and-software-requirements.md#os-and-platform-requirements) を参照してください。

### デプロイ {#deploy}

> **Note:**
>
> 対象マシンには、通常のユーザーまたは`root`ユーザーとしてログインできます。以下の手順で`root`ユーザーを例として使用します。

1. TiUPをダウンロードしてインストールしてください：

    ```shell
    curl --proto '=https' --tlsv1.2 -sSf https://tiup-mirrors.pingcap.com/install.sh | sh
    ```

2. グローバル環境変数を宣言します。

    > **Note:**
    >
    > インストール後、 TiUPは対応するシェルプロファイルファイルの絶対パスを表示します。パスに応じて、以下のsourceコマンド内の`${your_shell_profile}`を置き換える必要があります。

    ```shell
    source ${your_shell_profile}
    ```

3. TiUPのクラスターコンポーネントをインストールします。

    ```shell
    tiup cluster
    ```

4. TiUPクラスターが既にマシンにインストールされている場合は、ソフトウェアバージョンを更新してください。

    ```shell
    tiup update --self && tiup update cluster
    ```

5. rootユーザー権限を使用して、 `sshd`サービスの接続制限を増やしてください。これは、 TiUP が複数のマシンへのデプロイをシミュレートする必要があるためです。

    1. `/etc/ssh/sshd_config`を変更し、 `MaxSessions`を`20`に設定します。
    2. SSH サービスを再起動します。

        システム上の SSH サービス名が `sshd` の場合は、次のコマンドを実行して再起動します。

        ```shell
        service sshd restart
        ```

        システム上の SSH サービス名が異なる場合は、再起動コマンドで対応するサービス名を使用してください。

6. クラスターを作成して起動します。

    次のテンプレートに従って[トポロジー設定ファイル](/tiup/tiup-cluster-topology-reference.md)を作成および編集し、 `topo.yaml`という名前を付けます。

    ```yaml
    # # Global variables are applied to all deployments and used as the default value of
    # # the deployments if a specific deployment value is missing.
    global:
     user: "tidb"
     ssh_port: 22
     deploy_dir: "/tidb-deploy"
     data_dir: "/tidb-data"

    # # Monitored variables are applied to all the machines.
    monitored:
     node_exporter_port: 9100
     blackbox_exporter_port: 9115

    server_configs:
     tidb:
       instance.tidb_slow_log_threshold: 300
     tikv:
       readpool.storage.use-unified-pool: false
       readpool.coprocessor.use-unified-pool: true
     pd:
       replication.enable-placement-rules: true
       replication.location-labels: ["host"]
     tiflash:
       logger.level: "info"

    pd_servers:
     - host: 10.0.1.1

    tidb_servers:
     - host: 10.0.1.1

    tikv_servers:
     - host: 10.0.1.1
       port: 20160
       status_port: 20180
       config:
         server.labels: { host: "logic-host-1" }

     - host: 10.0.1.1
       port: 20161
       status_port: 20181
       config:
         server.labels: { host: "logic-host-2" }

     - host: 10.0.1.1
       port: 20162
       status_port: 20182
       config:
         server.labels: { host: "logic-host-3" }

    tiflash_servers:
     - host: 10.0.1.1

    monitoring_servers:
     - host: 10.0.1.1

    grafana_servers:
     - host: 10.0.1.1
    ```

    - `user: "tidb"` : `tidb`システムユーザー (デプロイ時に自動的に作成されます) を使用して、クラスターの内部管理を実行します。デフォルトでは、ポート 22 を使用して SSH 経由でターゲットマシンにログインします。
    - `replication.enable-placement-rules` : このPDパラメーターは、 TiFlashが正常に動作するように設定されます。
    - `host` : ターゲットマシンのIPアドレス。

7. クラスターデプロイコマンドを実行します。

    ```shell
    tiup cluster deploy <cluster-name> <version> ./topo.yaml --user root -p
    ```

    - `<cluster-name>` : クラスター名を設定します。
    - `<version>` : TiDB クラスターのバージョンを設定します (例`v8.5.4`)。サポートされているすべての TiDB バージョンは、`tiup list tidb`コマンドを実行することで確認できます。
    - `--user` : 環境を初期化するユーザーを指定します。
    - `-p` : ターゲットマシンへの接続に使用するパスワードを指定します。

        > **Note:**
        >
        > 秘密鍵を使用する場合は、 `-i`を使用して鍵のパスを指定できます。 `-i`と`-p`を同時に使用しないでください。

    デプロイを完了するには、"y"と`root`ユーザーのパスワードを入力してください。

    ```log
    Do you want to continue? [y/N]:  y
    Input SSH password:
    ```

8. クラスターを起動します。

    ```shell
    tiup cluster start <cluster-name>
    ```

9. クラスターエンドポイントにアクセスします。

    - MySQLクライアントをインストールしてください。既にインストール済みの場合は、この手順をスキップしてください。

        たとえば、システムでパッケージ管理に `yum` を使用している場合は、次のコマンドを使用して MySQL クライアントをインストールします。

        ```shell
        yum -y install mysql
        ```

        その他のシステムでは、Linux ディストリビューションに応じた適切なパッケージインストールコマンドを使用してください。

    - MySQLクライアントを使用してTiDBデータベースに接続します。パスワードは空欄です。

        ```shell
        mysql -h 10.0.1.1 -P 4000 -u root
        ```

    - Grafana: [http://{grafana-ip}:3000](http://%7Bgrafana-ip%7D:3000) 。デフォルトのユーザー名とパスワードはどちらも`admin`です。

    - TiDB [http://{pd-ip}:2379/dashboard](http://%7Bpd-ip%7D:2379/dashboard) [TiDB Dashboard](/dashboard/dashboard-intro.md)。デフォルトのユーザー名は`root`で、パスワードは空です。

10. （オプション）クラスター一覧とトポロジーを表示します。

    - クラスター一覧を表示するには：

        ```shell
        tiup cluster list
        ```

    - クラスターのトポロジーとステータスを表示するには：

        ```shell
        tiup cluster display <cluster-name>
        ```

    `tiup cluster`コマンドの詳細については、 [TiUPクラスターコマンド](/tiup/tiup-component-cluster.md)を参照してください。

11. テスト後にクラスターをクリーンアップしてください。

    1. クラスターを停止します。

        ```shell
        tiup cluster stop <cluster-name>
        ```

    2. クラスターの停止後に破棄します。

        > **Warning:**
        >
        > このコマンドは、クラスター内の各サービスのログ、デプロイ、およびデータディレクトリを削除します。クラスターのデータを保持したい場合は、この手順をスキップしてください。

        ```shell
        tiup cluster destroy <cluster-name>
        ```

## 次は？ {#what-s-next}

ローカルテスト環境用にTiDBクラスターをデプロイしたばかりの場合は、次の手順を実行してください。

- TiDB における基本的な SQL 操作については、 [TiDBにおける基本的なSQL操作](/basic-sql-operations.md)を参照してください。
- データをTiDBに移行するを参照して、TiDBにデータを[データをTiDBに移行する](/migration-overview.md)することもできます。
- TiUPを使用して TiDB クラスターを管理する方法について詳しくは、 [TiUPの概要](/tiup/tiup-overview.md)を参照してください。

本番環境にTiDBクラスターをデプロイする準備が整ったら、次の手順に進んでください。

- [TiUPを使用してTiDBをデプロイ](/production-deployment-using-tiup.md)
- あるいは、 [Kubernetes 上の TiDB](https://docs.pingcap.com/tidb-in-kubernetes/stable)ドキュメントを参照して、 TiDB Operator を使用してクラウド上に TiDB をデプロイすることもできます。

アプリケーション開発者で、TiDBを使用してアプリケーションを迅速に構築したい場合は、以下の手順に従ってください。

- [開発者ガイドの概要](https://docs.pingcap.com/developer/)
- [{{{ .starter }}}インスタンスを作成する](/develop/dev-guide-build-cluster-in-cloud.md)
- [応用例](/develop/dev-guide-sample-application-java-jdbc.md)

TiFlashを使った分析ソリューションをお探しの場合は、以下の手順に従ってください。

- [TiFlashの概要](/tiflash/tiflash-overview.md)
- [TiFlashを使用する](/tiflash/tiflash-overview.md#use-tiflash)
