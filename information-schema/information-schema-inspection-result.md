---
title: INSPECTION_RESULT
summary: "`INSPECTION_RESULT` 診断結果テーブルを確認します。"
---

# INSPECTION_RESULT {#inspection-result}

TiDB には、システム内の障害や隠れた問題を検出するための診断ルールがいくつか組み込まれています。

`INSPECTION_RESULT`診断テーブルは、問題を迅速に発見し、手作業の繰り返しを削減するのに役立ちます。`select * from information_schema.inspection_result`ステートメントを使用して、内部診断をトリガーできます。

> **Note:**
>
> このテーブルは TiDB Self-Managed にのみ適用され、 [TiDB Cloud](https://docs.pingcap.com/tidbcloud/)では使用できません。

`information_schema.inspection_result`診断結果テーブル`information_schema.inspection_result`の構造は以下のとおりです。

```sql
USE information_schema;
DESC inspection_result;
```

```sql
+----------------+--------------+------+------+---------+-------+
| Field          | Type         | Null | Key  | Default | Extra |
+----------------+--------------+------+------+---------+-------+
| RULE           | varchar(64)  | YES  |      | NULL    |       |
| ITEM           | varchar(64)  | YES  |      | NULL    |       |
| TYPE           | varchar(64)  | YES  |      | NULL    |       |
| INSTANCE       | varchar(64)  | YES  |      | NULL    |       |
| STATUS_ADDRESS | varchar(64)  | YES  |      | NULL    |       |
| VALUE          | varchar(64)  | YES  |      | NULL    |       |
| REFERENCE      | varchar(64)  | YES  |      | NULL    |       |
| SEVERITY       | varchar(64)  | YES  |      | NULL    |       |
| DETAILS        | varchar(256) | YES  |      | NULL    |       |
+----------------+--------------+------+------+---------+-------+
9 rows in set (0.00 sec)
```

フィールドの説明:

- `RULE` : 診断ルールの名前。現在、以下のルールが利用可能です。
    - `config` : 構成が一貫していて適切かどうかを確認します。異なるインスタンス間で同じ構成が不一致の場合、診断結果`warning`が生成されます。
    - `version` : バージョンの整合性チェック。異なるインスタンス間で同じバージョンが一致しない場合は、診断結果`warning`が生成されます。
    - `node-load` :サーバーの負荷をチェックします。現在のシステム負荷が高すぎる場合は、対応する`warning`診断結果が生成されます。
    - `critical-error` ：システムの各モジュールは重大なエラーを定義します。重大なエラーが対応する時間内にしきい値を超えた場合、警告診断結果が生成されます。
    - `threshold-check` ：診断システムは主要な指標のしきい値をチェックします。しきい値を超えた場合、対応する診断情報が生成されます。
- `ITEM` : 各ルールは異なる項目を診断します。このフィールドは、各ルールに対応する具体的な診断項目を示します。
- `TYPE` : 診断のインスタンスタイプ。オプションの値は`tidb` 、 `pd` 、 `tikv`です。
- `INSTANCE` : 診断されたインスタンスの特定のアドレス。
- `STATUS_ADDRESS` : インスタンスの HTTP API サービスアドレス。
- `VALUE` : 特定の診断項目の値。
- `REFERENCE` ：この診断項目の基準値（閾値）。`VALUE`が閾値を超えると、対応する診断情報が生成されます。
- `SEVERITY` : 重大度レベル。オプションの値は`warning`と`critical`です。
- `DETAILS` : 診断の詳細。追加の診断のための SQL文またはドキュメントリンクも含まれる場合があります。

## 診断例 {#diagnostics-example}

クラスター内に現在存在する問題を診断します。

```sql
SELECT * FROM information_schema.inspection_result\G
```

```sql
***************************[ 1. row ]***************************
RULE      | config
ITEM      | log.slow-threshold
TYPE      | tidb
INSTANCE  | 172.16.5.40:4000
VALUE     | 0
REFERENCE | not 0
SEVERITY  | warning
DETAILS   | slow-threshold = 0 will record every query to slow log, it may affect performance
***************************[ 2. row ]***************************
RULE      | version
ITEM      | git_hash
TYPE      | tidb
INSTANCE  |
VALUE     | inconsistent
REFERENCE | consistent
SEVERITY  | critical
DETAILS   | the cluster has 2 different tidb version, execute the sql to see more detail: select * from information_schema.cluster_info where type='tidb'
***************************[ 3. row ]***************************
RULE      | threshold-check
ITEM      | storage-write-duration
TYPE      | tikv
INSTANCE  | 172.16.5.40:23151
VALUE     | 130.417
REFERENCE | < 0.100
SEVERITY  | warning
DETAILS   | max duration of 172.16.5.40:23151 tikv storage-write-duration was too slow
***************************[ 4. row ]***************************
RULE      | threshold-check
ITEM      | rocksdb-write-duration
TYPE      | tikv
INSTANCE  | 172.16.5.40:20151
VALUE     | 108.105
REFERENCE | < 0.100
SEVERITY  | warning
DETAILS   | max duration of 172.16.5.40:20151 tikv rocksdb-write-duration was too slow
```

上記の診断結果から、次の問題が検出されます。

- 最初の行は、TiDB の`log.slow-threshold`値が`0`に設定されており、パフォーマンスに影響する可能性があることを示しています。
- 2 行目は、クラスター内に 2つの異なる TiDB バージョンが存在することを示します。
- 3行目と4行目は、TiKVの書き込み遅延が長すぎることを示しています。予想される遅延は0.1秒以内ですが、実際の遅延は予想よりもはるかに長くなっています。

"2020-03-26 00:03:00"から"2020-03-26 00:08:00"までなど、指定した範囲内にある問題を診断することもできます。時間範囲を指定するには、SQLヒントに`/*+ time_range() */`を指定します。次のクエリ例をご覧ください。

```sql
select /*+ time_range("2020-03-26 00:03:00", "2020-03-26 00:08:00") */ * from information_schema.inspection_result\G
```

```sql
***************************[ 1. row ]***************************
RULE      | critical-error
ITEM      | server-down
TYPE      | tidb
INSTANCE  | 172.16.5.40:4009
VALUE     |
REFERENCE |
SEVERITY  | critical
DETAILS   | tidb 172.16.5.40:4009 restarted at time '2020/03/26 00:05:45.670'
***************************[ 2. row ]***************************
RULE      | threshold-check
ITEM      | get-token-duration
TYPE      | tidb
INSTANCE  | 172.16.5.40:10089
VALUE     | 0.234
REFERENCE | < 0.001
SEVERITY  | warning
DETAILS   | max duration of 172.16.5.40:10089 tidb get-token-duration is too slow
```

上記の診断結果から、次の問題が検出されます。

- 最初の行は、 `172.16.5.40:4009` TiDB インスタンスが`2020/03/26 00:05:45.670`で再起動されることを示しています。
- 2 行目は、 `172.16.5.40:10089` TiDB インスタンスの最大`get-token-duration`時間は 0.234秒ですが、予想時間は 0.001秒未満であることを示しています。

条件を指定して、たとえばレベル`critical`の診断結果を照会することもできます。

```sql
select * from information_schema.inspection_result where severity='critical';
```

`critical-error`ルールの診断結果のみを照会します。

```sql
select * from information_schema.inspection_result where rule='critical-error';
```

## 診断ルール {#diagnostic-rules}

診断モジュールには一連のルールが含まれています。これらのルールは、既存の監視テーブルとクラスター情報テーブルを照会した後、結果をしきい値と比較します。結果がしきい値を超えた場合、 `warning`または`critical`診断が生成され、対応する情報が`details`列に表示されます。

`inspection_rules`システムテーブルをクエリすることによって、既存の診断ルールをクエリできます。

```sql
select * from information_schema.inspection_rules where type='inspection';
```

```sql
+-----------------+------------+---------+
| NAME            | TYPE       | COMMENT |
+-----------------+------------+---------+
| config          | inspection |         |
| version         | inspection |         |
| node-load       | inspection |         |
| critical-error  | inspection |         |
| threshold-check | inspection |         |
+-----------------+------------+---------+
```

### `config`診断ルール {#config-diagnostic-rule}

`config`診断ルールでは、 `CLUSTER_CONFIG`のシステムテーブルをクエリすることによって、次の2つの診断ルールが実行されます。

- 同じコンポーネントの設定値が一貫しているかどうかを確認します。すべての設定項目でこの整合性チェックが実行されるわけではありません。整合性チェックの許可リストは次のとおりです。

    ```go
    // The allowlist of the TiDB configuration consistency check
    port
    status.status-port
    host
    path
    advertise-address
    status.status-port
    log.file.filename
    log.slow-query-file
    tmp-storage-path

    // The allowlist of the PD configuration consistency check
    advertise-client-urls
    advertise-peer-urls
    client-urls
    data-dir
    log-file
    log.file.filename
    metric.job
    name
    peer-urls

    // The allowlist of the TiKV configuration consistency check
    server.addr
    server.advertise-addr
    server.status-addr
    log-file
    raftstore.raftdb-path
    storage.data-dir
    storage.block-cache.capacity
    ```

- 以下の設定項目の値が期待どおりであるかどうかを確認します。

    | コンポーネント   | 設定項目       | 期待される値      |
    | ---- | ------------------ | -------- |
    | TiDB | log.slow-threshold | `0`より大きい |

### `version`診断ルール {#version-diagnostic-rule}

`version`診断ルールは、 `CLUSTER_INFO`システムテーブルをクエリして、同じコンポーネントのバージョンハッシュが一致しているかどうかを確認します。次の例をご覧ください。

```sql
SELECT * FROM information_schema.inspection_result WHERE rule='version'\G
```

```sql
***************************[ 1. row ]***************************
RULE      | version
ITEM      | git_hash
TYPE      | tidb
INSTANCE  |
VALUE     | inconsistent
REFERENCE | consistent
SEVERITY  | critical
DETAILS   | the cluster has 2 different tidb versions, execute the sql to see more detail: SELECT * FROM information_schema.cluster_info WHERE type='tidb'
```

### `critical-error`診断ルール {#critical-error-diagnostic-rule}

`critical-error`診断ルールでは、次の2つの診断ルールが実行されます。

- メトリックスキーマ内の関連する監視システムテーブルをクエリして、クラスターに次のエラーがあるかどうかを検出します。

    | コンポーネント   | エラー名                    | 監視テーブル                             | エラーの説明                                       |
    | ---- | ----------------------- | ---------------------------------- | -------------------------------------------- |
    | TiDB | panic-count             | tidb_panic_count_total_count       | TiDB でパニックが発生します。                            |
    | TiKV | critical-error          | tikv_critical_error_total_count    | TiKV の重大なエラー。                                |
    | TiKV | scheduler-is-busy       | tikv_scheduler_is_busy_total_count | TiKV スケジューラーがビジー状態のため、TiKV が一時的に使用できなくなっています。 |
    | TiKV | coprocessor-is-busy     | tikv_coprocessor_is_busy_total_count | TiKVコプロセッサーがビジー状態です。                         |
    | TiKV | channel-is-full         | tikv_channel_full_total_count      | TiKV で"channel full"というエラーが発生します。             |
    | TiKV | tikv_engine_write_stall | tikv_engine_write_stall            | TiKV で"stall"エラーが発生します。                       |

- `metrics_schema.up`監視テーブルと`CLUSTER_LOG`システムテーブルを照会して、コンポーネントが再起動されているかどうかを確認します。

### `threshold-check`診断ルール {#threshold-check-diagnostic-rule}

`threshold-check`診断ルールは、メトリックスキーマ内の関連する監視システムテーブルを照会して、クラスター内の次のメトリックがしきい値を超えているかどうかを確認します。

| コンポーネント   | 監視メトリック              | 監視テーブル                              | しきい値       | 説明                                                                                                               |
| :--- | :------------------- | :---------------------------------- | :-------- | :--------------------------------------------------------------------------------------------------------------- |
| TiDB | tso-duration              | pd_tso_wait_duration                | 50ミリ秒未満   | トランザクションの TSO を取得するまでの待機時間。                                                                                      |
| TiDB | get-token-duration        | tidb_get_token_duration             | 1ミリ秒未満    | トークンの取得にかかる時間を照会します。関連するTiDB設定項目は[`token-limit`](/command-line-flags-for-tidb-configuration.md#--token-limit)です。 |
| TiDB | load-schema-duration      | tidb_load_schema_duration           | 1秒未満      | TiDB がスキーマメタデータを更新するのにかかる時間。                                                                                    |
| TiKV | scheduler-cmd-duration    | tikv_scheduler_command_duration     | 0.1秒未満    | TiKV が KV `cmd`リクエストを実行するのにかかる時間。                                                                                   |
| TiKV | handle-snapshot-duration  | tikv_handle_snapshot_duration       | 30秒未満     | TiKV がスナップショットを処理するのにかかる時間。                                                                                      |
| TiKV | storage-write-duration    | tikv_storage_async_request_duration | 0.1秒未満    | TiKV の書き込みレイテンシー。                                                                                                |
| TiKV | storage-snapshot-duration | tikv_storage_async_request_duration | 50ミリ秒未満   | TiKV がスナップショットを取得するのにかかる時間。                                                                                      |
| TiKV | rocksdb-write-duration    | tikv_engine_write_duration          | 100ミリ秒未満  | TiKV RocksDB の書き込みレイテンシー。                                                                                        |
| TiKV | rocksdb-get-duration | tikv_engine_max_get_duration        | 50ミリ秒未満   | TiKV RocksDB の読み取りレイテンシー。                                                                                        |
| TiKV | rocksdb-seek-duration     | tikv_engine_max_seek_duration       | 50ミリ秒未満   | TiKV RocksDB が`seek`を実行するレイテンシー。                                                                                  |
| TiKV | scheduler-pending-cmd-count | tikv_scheduler_pending_commands     | 1000未満    | TiKV で停止したコマンドの数。                                                                                                |
| TiKV | index-block-cache-hit     | tikv_block_index_cache_hit          | > 0.95   | TiKV のインデックスブロックキャッシュのヒット率。                                                                                      |
| TiKV | filter-block-cache-hit    | tikv_block_filter_cache_hit         | > 0.95   | TiKV のフィルターブロックキャッシュのヒット率。                                                                                       |
| TiKV | data-block-cache-hit      | tikv_block_data_cache_hit           | > 0.80   | TiKV のデータブロックキャッシュのヒット率。                                                                                         |
| TiKV | leader-score-balance      | pd_scheduler_store_status           | &lt; 0.05 | 各TiKVインスタンスのリーダースコアが均衡しているかどうかを確認します。インスタンス間の期待される差は5%未満です。                                                      |
| TiKV | region-score-balance      | pd_scheduler_store_status           | &lt; 0.05 | 各TiKVインスタンスのリージョンスコアが均衡しているかどうかを確認します。インスタンス間の期待される差は5%未満です。                                                     |
| TiKV | store-available-balance   | pd_scheduler_store_status           | &lt; 0.2  | 各TiKVインスタンスの利用可能なストレージのバランスを確認します。インスタンス間の差は20%未満であることが想定されています。                                                 |
| TiKV | region-count              | pd_scheduler_store_status           | 20000未満   | 各 TiKV インスタンスのリージョン数を確認します。1つのインスタンスあたりのリージョン数は 20,000 未満と想定されています。                                               |
| PD   | region-health             | pd_region_health                    | 100未満     | クラスター内でスケジュール処理中のリージョンの数を検出します。想定される数は合計で100未満です。                                                                |

さらに、このルールは、TiKV インスタンス内の次のスレッドの CPU 使用率が高すぎるかどうかもチェックします。

- scheduler-worker-cpu
- coprocessor-normal-cpu
- coprocessor-high-cpu
- coprocessor-low-cpu
- grpc-cpu
- raftstore-cpu
- apply-cpu
- storage-readpool-normal-cpu
- storage-readpool-high-cpu
- storage-readpool-low-cpu
- split-check-cpu

組み込みの診断ルールは常に改善されています。さらに診断ルールをお持ちの場合は、 [`tidb`リポジトリ](https://github.com/pingcap/tidb)に PR または Issue を作成してください。
