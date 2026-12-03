---
title: TiDB Distributed eXecution Framework (DXF)
summary: TiDB Distributed eXecution Framework (DXF) のユースケース、制限、使用法、実装の原則について学習します。
---

# TiDB 分散実行フレームワーク (DXF) {#tidb-distributed-execution-framework-dxf}

> **Note:**
>
> この機能は、[TiDB Cloud Starter](https://docs.pingcap.com/tidbcloud/select-cluster-tier#starter)および[TiDB Cloud Essential](https://docs.pingcap.com/tidbcloud/select-cluster-tier#essential)クラスターでは利用できません。

TiDBは、優れたスケーラビリティと弾力性を備えたコンピューティングとストレージの分離アーキテクチャを採用しています。v7.1.0以降、TiDBは分散アーキテクチャのリソースの利点をさらに活用するために、**分散実行フレームワーク（DXF）**を導入しました。DXFの目標は、タスクの統一されたスケジューリングと分散実行を実装し、全体タスクと個別タスクの両方に対して統一されたリソース管理機能を提供することで、ユーザーのリソース利用に対する期待をより適切に満たすことです。

このドキュメントでは、DXF の使用例、制限事項、使用方法、実装原則について説明します。

## ユースケース {#use-cases}

データベース管理システムでは、コアとなるトランザクション処理（TP）と分析処理（AP）のワークロードに加えて、DDL操作、 [`IMPORT INTO`](/sql-statements/sql-statement-import-into.md) [`ANALYZE`](/sql-statements/sql-statement-analyze-table.md)バックアップ/リストアといった重要なタスクが存在します。これらのタスクは、データベースオブジェクト（テーブル）内の大量のデータを処理する必要があるため、通常[TTL](/time-to-live.md)次のような特性を持ちます。

- スキーマまたはデータベースオブジェクト (テーブル) 内のすべてのデータを処理する必要があります。
- 定期的に実行する必要があるかもしれませんが、頻度は低くなります。
- リソースが適切に制御されていない場合、TP および AP タスクに影響を与え、データベースサービスの品質が低下する可能性があります。

DXF を有効にすると上記の問題が解決され、次の3つの利点があります。

- このフレームワークは、高いスケーラビリティ、高い可用性、および高いパフォーマンスを実現する統合された機能を提供します。
- DXF はタスクの分散実行をサポートしており、TiDB クラスター全体の利用可能なコンピューティングリソースを柔軟にスケジュールできるため、TiDB クラスター内のコンピューティングリソースをより有効に活用できます。
- DXF は、全体的タスクと個々のタスクの両方に対して、統合されたリソースの使用および管理機能を提供します。

現在、DXF は[`ADD INDEX`](/sql-statements/sql-statement-add-index.md)と[`IMPORT INTO`](/sql-statements/sql-statement-import-into.md)ステートメントの分散実行をサポートしています。

- [`ADD INDEX`](/sql-statements/sql-statement-add-index.md)はインデックスを作成するために使用されるDDL文です。例:

    ```sql
    ALTER TABLE t1 ADD INDEX idx1(c1);
    CREATE INDEX idx1 ON table t1(c1);
    ```

- [`IMPORT INTO`](/sql-statements/sql-statement-import-into.md)は、CSV、SQL、Parquet などの形式のデータを空のテーブルにインポートするために使用されます。

## 制限 {#limitation}

DXF では、同時にスケジュールできるのは最大 16 個のタスク ( [`ADD INDEX`](/sql-statements/sql-statement-add-index.md)タスクと[`IMPORT INTO`](/sql-statements/sql-statement-import-into.md)タスクを含む) のみです。

## 前提条件 {#prerequisites}

DXF を使用する場合、[`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740) の設定に関係なく、クラスター内のすべての TiDB ノードで同じ CPU コア数と同じメモリ容量を使用してください。これは、DXF スケジューラがこれらのノードのリソース容量が同じであることを前提としているためです。

DXF を使用して[`ADD INDEX`](/sql-statements/sql-statement-add-index.md)タスクを実行する前に、 [高速オンラインDDL](/system-variables.md#tidb_ddl_enable_fast_reorg-new-in-v630)モードを有効にする必要があります。

<CustomContent platform="tidb">

1. 高速オンライン DDL に関連する次のシステム変数を調整します。

    - [`tidb_ddl_enable_fast_reorg`](/system-variables.md#tidb_ddl_enable_fast_reorg-new-in-v630) : 高速オンラインDDLモードを有効にするために使用されます。TiDB v6.5.0以降ではデフォルトで有効になっています。
    - [`tidb_ddl_disk_quota`](/system-variables.md#tidb_ddl_disk_quota-new-in-v630) : 高速オンライン DDL モードで使用できるローカルディスクの最大クォータを制御するために使用されます。

2. 高速オンライン DDL に関連する次の設定項目を調整します。

    - [`temp-dir`](/tidb-configuration-file.md#temp-dir-new-in-v630) : 高速オンライン DDL モードで使用できるローカルディスクパスを指定します。

> **Note:**
>
> TiDB `temp-dir`ディレクトリ用に少なくとも 100 GiB の空き領域を用意することをお勧めします。

</CustomContent>

<CustomContent platform="tidb-cloud">

高速オンライン DDL に関連する次のシステム変数を調整します。

- [`tidb_ddl_enable_fast_reorg`](/system-variables.md#tidb_ddl_enable_fast_reorg-new-in-v630) : 高速オンラインDDLモードを有効にするために使用されます。TiDB v6.5.0以降ではデフォルトで有効になっています。
- [`tidb_ddl_disk_quota`](/system-variables.md#tidb_ddl_disk_quota-new-in-v630) : 高速オンライン DDL モードで使用できるローカルディスクの最大クォータを制御するために使用されます。

</CustomContent>

## 使用法 {#usage}

1. DXFを有効にするには、 [`tidb_enable_dist_task`](/system-variables.md#tidb_enable_dist_task-new-in-v710)の値を`ON`に設定します。v8.1.0以降では、この変数はデフォルトで有効になっています。v8.1.0以降のバージョンで新しく作成されたクラスターでは、この手順をスキップできます。

    ```sql
    SET GLOBAL tidb_enable_dist_task = ON;
    ```

    DXFタスクの実行中、フレームワークでサポートされているステートメント（ [`ADD INDEX`](/sql-statements/sql-statement-add-index.md)や[`IMPORT INTO`](/sql-statements/sql-statement-import-into.md)など）が分散的に実行されます。すべてのTiDBノードはデフォルトでDXFタスクを実行します。

2. 一般に、DDL タスクの分散実行に影響を与える可能性のある次のシステム変数については、デフォルト値を使用することをお勧めします。

    - [`tidb_ddl_reorg_worker_cnt`](/system-variables.md#tidb_ddl_reorg_worker_cnt) : デフォルト値`4`を使用します。推奨される最大値は`16`です。
    - [`tidb_ddl_reorg_priority`](/system-variables.md#tidb_ddl_reorg_priority)
    - [`tidb_ddl_error_count_limit`](/system-variables.md#tidb_ddl_error_count_limit)
    - [`tidb_ddl_reorg_batch_size`](/system-variables.md#tidb_ddl_reorg_batch_size) : デフォルト値を使用します。推奨される最大値は`1024`です。

## タスクのスケジュール {#task-scheduling}

デフォルトでは、DXFはすべてのTiDBノードを分散タスクの実行対象としてスケジュールします。v7.4.0以降、TiDB Self-Managedクラスターでは、 [`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)を設定することで、DXFが分散タスクの実行対象としてスケジュールするTiDBノードを制御できます。

- バージョンv7.4.0からv8.0.0までの場合、 [`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)のオプション値は`''`または`background`です。現在のクラスターに`tidb_service_scope = 'background'`のTiDBノードがある場合、DXFはこれらのノードにタスクの実行をスケジュールします。障害または通常のスケールインにより、現在のクラスターに`tidb_service_scope = 'background'` TiDBノードがない場合、DXFは`tidb_service_scope = ''`のノードにタスクの実行をスケジュールします。

- v8.1.0以降では、 [`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)任意の有効な値に設定できます。分散タスクが送信されると、タスクは現在接続されているTiDBノードの[`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)値にバインドされ、DXFは同じ[`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)値を持つTiDBノードにのみタスクの実行をスケジュールします。ただし、以前のバージョンとの設定互換性を保つため、分散タスクが`tidb_service_scope = ''`ノードに送信され、現在のクラスターに`tidb_service_scope = 'background'`のTiDBノードがある場合、DXFは`tidb_service_scope = 'background'`のTiDBノードにタスクの実行をスケジュールします。

v8.1.0以降、タスク実行中に新しいノードが追加された場合、DXFは前述のルールに基づいて、新しいノードにタスクを実行するかどうかをスケジュールするかどうかを決定します。新しく追加されたノードにタスクを実行させたくない場合は、事前にそれらのノードに異なる[`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)を設定することをお勧めします。

> **Note:**
>
> - バージョンv7.4.0からv8.0.0まで、複数のTiDBノードを持つクラスターでは、2つ以上のTiDBノードで[`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)を`background`に設定することを強くお勧めします。この変数を1つのTiDBノードにのみ設定した場合、そのノードが再起動または障害を起こした場合、タスクは`tidb_service_scope = ''`が設定されているTiDBノードに再スケジュールされ、これらのTiDBノードで実行されているアプリケーションに影響を及ぼします。
> - 分散タスクの実行中、 [`tidb_service_scope`](/system-variables.md#tidb_service_scope-new-in-v740)構成への変更は現在のタスクには適用されませんが、次のタスクからは適用されます。

## 実装原理 {#implementation-principles}

DXF のアーキテクチャは次のとおりです。

![Architecture of the DXF](/media/dist-task/dist-task-architect.jpg)

上の図に示すように、DXF でのタスクの実行は主に次のモジュールによって処理されます。

- ディスパッチャー: 各タスクの分散実行計画を生成し、実行プロセスを管理し、タスクの状態を変換し、実行時のタスク情報を収集してフィードバックします。
- スケジューラー: TiDB ノード間で分散タスクの実行を複製し、タスク実行の効率を向上させます。
- サブタスクエグゼキューター：分散サブタスクの実際の実行者。また、サブタスクエグゼキューターはサブタスクの実行状況をスケジューラーに返し、スケジューラーはサブタスクの実行状況を一元的に更新します。
- リソースプール: 上記のモジュールのコンピューティングリソースをプールすることにより、リソースの使用状況と管理を定量化する基礎を提供します。

## 参照 {#see-also}

<CustomContent platform="tidb">

- [DDL文の実行原則とベストプラクティス](/best-practices/ddl-introduction.md)

</CustomContent>
<CustomContent platform="tidb-cloud">

- [DDL文の実行原則とベストプラクティス](https://docs.pingcap.com/tidb/stable/ddl-introduction)

</CustomContent>
