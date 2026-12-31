---
title: Deploy and Maintain TiCDC
summary: TiCDCの導入と実行に関するハードウェアおよびソフトウェアの推奨事項、ならびに導入と保守の方法について学びましょう。
---

# TiCDCのデプロイと管理 {#deploy-and-maintain-ticdc}

このドキュメントでは、ハードウェアとソフトウェアに関する推奨事項を含め、TiCDCクラスターのデプロイと保守方法について説明します。TiCDCは、新しいTiDBクラスターと同時にデプロイすることも、既存のTiDBクラスターにTiCDCコンポーネントを追加することもできます。

## ソフトウェアとハードウェアの推奨事項 {#software-and-hardware-recommendations}

本番環境におけるTiCDCの推奨ハードウェア構成は以下のとおりです。

| CPU    | メモリ    | ディスク        | ネットワーク                 | TiCDCクラスターインスタンスの数（本番環境における最小要件） |
| :----- | :----- | :---------- | :--------------------- | :------------------------------ |
| 16コア以上 | 64GB以上 | 500GB以上のSSD | 10ギガビットネットワークカード（2枚推奨） | 2                               |

詳細については、[ソフトウェアおよびハードウェアに関する推奨事項](/hardware-and-software-requirements.md)を参照してください。

## TiUPを使用してTiCDCを含む新しいTiDBクラスターをデプロイ {#deploy-a-new-tidb-cluster-that-includes-ticdc-using-tiup}

TiUPを使用して新しい TiDB クラスターをデプロイする場合、同時に TiCDC もデプロイできます。TiUPが TiDB クラスターの起動に使用する設定ファイルに`cdc_servers`セクションを追加するだけで済みます。以下に例を示します。

```shell
cdc_servers:
  - host: 10.0.1.20
    gc-ttl: 86400
    data_dir: "/cdc-data"
  - host: 10.0.1.21
    gc-ttl: 86400
    data_dir: "/cdc-data"
```

その他の参考文献：

- 詳しい操作については、 [初期化設定ファイルを編集します](/production-deployment-using-tiup.md#step-3-initialize-the-cluster-topology-file)をご覧ください。
- 設定可能なフィールドの詳細については、 [TiUPを使用して`cdc_servers`を設定する](/tiup/tiup-cluster-topology-reference.md#cdc_servers)を参照してください。
- TiDB クラスターをデプロイする詳細な手順については、 [TiUPを使用してTiDBクラスターをデプロイ](/production-deployment-using-tiup.md)を参照してください。

> **Note:**
>
> TiCDC をインストールする前に、 TiUPコントロールマシンと TiCDC ホストの間に[SSH相互信頼とパスワードなしのsudoを手動で設定](/check-before-deployment.md#manually-configure-the-ssh-mutual-trust-and-sudo-without-password)していることを確認してください。

## TiUPを使用して、既存のTiDBクラスターにTiCDCを追加またはスケールアウトする {#add-or-scale-out-ticdc-to-an-existing-tidb-cluster-using-tiup}

TiCDCクラスターのスケールアウト方法は、新規デプロイ方法と同様です。スケールアウトにはTiUPを使用することをお勧めします。

1. TiCDCノード情報を追加する`scale-out.yml`ファイルを作成します。以下に例を示します。

    ```shell
    cdc_servers:
      - host: 10.1.1.1
        gc-ttl: 86400
        data_dir: /tidb-data/cdc-8300
      - host: 10.1.1.2
        gc-ttl: 86400
        data_dir: /tidb-data/cdc-8300
      - host: 10.0.1.4
        gc-ttl: 86400
        data_dir: /tidb-data/cdc-8300
    ```

2. TiUP制御マシンでスケールアウトコマンドを実行します。

    ```shell
    tiup cluster scale-out <cluster-name> scale-out.yml
    ```

その他の使用例については、 [TiCDCクラスターをスケールアウトする](/scale-tidb-using-tiup.md#scale-out-a-ticdc-cluster)を参照してください。

## TiUPを使用して既存のTiDBクラスターからTiCDCを削除またはスケールインする {#delete-or-scale-in-ticdc-from-an-existing-tidb-cluster-using-tiup}

TiCDCノードのスケールインにはTiUPを使用することをお勧めします。スケールインのコマンドは以下のとおりです。

```shell
tiup cluster scale-in <cluster-name> --node 10.0.1.4:8300
```

その他の使用例については、 [TiCDCクラスタースケールイン](/scale-tidb-using-tiup.md#scale-in-a-ticdc-cluster)を参照してください。

## TiUPを使用してTiCDCをアップグレードする {#upgrade-ticdc-using-tiup}

TiUPを使用すると TiDB クラスターをアップグレードできます。この際、TiCDC も同時にアップグレードされます。アップグレードコマンドを実行すると、 TiUP は自動的に TiCDCコンポーネントをアップグレードします。以下に例を示します。

```shell
tiup update --self && \
tiup update --all && \
tiup cluster upgrade <cluster-name> <version> --transfer-timeout 600
```

> **Note:**
>
> 上記のコマンドでは、 `<cluster-name>`と`<version>`を実際のクラスター名とクラスターバージョンに置き換える必要があります。たとえば、バージョンは v8.5.4 です。

### アップグレードに関する注意事項 {#upgrade-cautions}

TiCDCクラスターをアップグレードする際には、以下の点に注意してください。

- TiCDC v4.0.2 は`changefeed`を再構成しました。詳細については、 [設定ファイルの互換性に関する注意事項](/ticdc/ticdc-compatibility.md#cli-and-configuration-file-compatibility)を参照してください。
- アップグレード中に問題が発生した場合は、解決策について[アップグレードに関するよくある質問](/upgrade-tidb-using-tiup.md#faq)を参照してください。
- v6.3.0 以降、TiCDC はローリングアップグレードをサポートしています。マイナーバージョン間のローリングアップグレードを直接実行できます (たとえば、v8.5.0 -> v8.5.3 はマイナーバージョンアップグレードであり、v8.1.x -> v8.5.x はメジャーバージョンアップグレードです)。 TiCDC クラシックアーキテクチャの場合、メジャーバージョン間のアップグレード中に変更フィードを実行しないでください。クラシックアーキテクチャをアップグレードする前に、変更フィードを一時停止してください。新しい TiCDCアーキテクチャは、ローリングアップグレードプロセス中の変更フィードの実行をサポートします。詳細については、 [以前のTiCDCバージョンからのローリングアップグレードに関する互換性に関する注意事項](/ticdc/ticdc-compatibility.md#compatibility-notes-for-upgrading-from-earlier-versions)を参照してください。次の条件が満たされる場合、ローリングアップグレードは自動的に有効になります。

    - TiCDCはバージョン6.3.0以降です。
    - TiUPはバージョン1.11.3以降です。
    - クラスター内では、少なくとも2つのTiCDCインスタンスが稼働しています。

## TiUPを使用してTiCDCクラスター構成を変更する {#modify-ticdc-cluster-configurations-using-tiup}

このセクションでは[`tiup cluster edit-config`](/tiup/tiup-component-cluster-edit-config.md)コマンドを使用して TiCDC の設定を変更する方法について説明します。次の例では、 `gc-ttl`のデフォルト値を`86400`から`172800` (48時間) に変更する必要があると想定しています。

1. `tiup cluster edit-config`コマンドを実行します。 `<cluster-name>`を実際のクラスター名に置き換えてください。

    ```shell
    tiup cluster edit-config <cluster-name>
    ```

2. viエディターで`cdc` [`server-configs`](/tiup/tiup-cluster-topology-reference.md#server_configs)を変更します。

    ```shell
    server_configs:
      tidb: {}
      tikv: {}
      pd: {}
      tiflash: {}
      tiflash-learner: {}
      cdc:
        gc-ttl: 172800
    ```

    `cdc_servers`内の個々のインスタンスに設定された`gc-ttl`の値は、 `server_configs.cdc.gc-ttl`を上書きします。すべての TiCDC ノードで`gc-ttl`を 48 時間に設定するには、各インスタンスの`gc-ttl`を`172800`に設定するか、インスタンスレベルの`gc-ttl`設定を削除します。

3. `tiup cluster reload <cluster-name> -R cdc`コマンドを実行して設定を再読み込みします。

## TiUPを使用してTiCDCを停止および起動する {#stop-and-start-ticdc-using-tiup}

TiUPを使用すると、TiCDCノードを簡単に停止および起動できます。コマンドは次のとおりです。

- TiCDCを停止します： `tiup cluster stop <cluster-name> -R cdc`
- TiCDC を起動します: `tiup cluster start <cluster-name> -R cdc`
- TiCDCを再起動します: `tiup cluster restart <cluster-name> -R cdc`

## TiCDCでTLSを有効にする {#enable-tls-for-ticdc}

[TiDBコンポーネント間でTLSを有効にする](/enable-tls-between-components.md)を参照してください。

## コマンドラインツールを使用してTiCDCのステータスを表示する {#view-ticdc-status-using-the-command-line-tool}

TiCDCクラスターの状態を確認するには、次のコマンドを実行します。 `v<CLUSTER_VERSION>`を、 `v8.5.4`などのTiCDCクラスターのバージョンに置き換える必要があることに注意してください。

```shell
tiup cdc:v<CLUSTER_VERSION> cli capture list --server=http://10.0.10.25:8300
```

```shell
[
  {
    "id": "806e3a1b-0e31-477f-9dd6-f3f2c570abdd",
    "is-owner": true,
    "address": "127.0.0.1:8300",
    "cluster-id": "default"
  },
  {
    "id": "ea2a4203-56fe-43a6-b442-7b295f458ebc",
    "is-owner": false,
    "address": "127.0.0.1:8301",
    "cluster-id": "default"
  }
]
```

- `id` : サービスプロセスのIDを示します。
- `is-owner` : サービスプロセスがオーナーノードであるかどうかを示します。
- `address` : サービスプロセスが外部とのインターフェースを提供するアドレスを示します。
- `cluster-id` : TiCDC クラスターの ID を示します。デフォルト値は`default`です。
