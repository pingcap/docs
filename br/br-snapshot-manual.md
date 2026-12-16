---
title: TiDB Snapshot Backup and Restore Command Manual
summary: TiDBスナップショットのバックアップと復元コマンドマニュアルでは、クラスタースナップショット、データベース、およびテーブルのバックアップと復元に使用するコマンドについて説明しています。また、バックアップデータの暗号化と暗号化されたスナップショットの復元についても説明しています。BRはGCへの自己適応をサポートし、統計情報のバックアップと復元に--ignore-statsパラメーターを導入しています。さらに、バックアップデータの暗号化と、指定されたデータベースまたはテーブルの部分的なデータ復元もサポートしています。
---

# TiDB スナップショットのバックアップと復元コマンドマニュアル {#tidb-snapshot-backup-and-restore-command-manual}

このドキュメントでは、次のようなアプリケーションシナリオに応じて、TiDB スナップショットのバックアップと復元のコマンドについて説明します。

- [クラスターのスナップショットをバックアップする](#back-up-cluster-snapshots)
- [データベースまたはテーブルをバックアップする](#back-up-a-database-or-a-table)
    - [データベースをバックアップする](#back-up-a-database)
    - [テーブルをバックアップする](#back-up-a-table)
    - [テーブルフィルターを使用して複数のテーブルをバックアップする](#back-up-multiple-tables-with-table-filter)
- [統計のバックアップ](#back-up-statistics)
- [バックアップデータを暗号化する](#encrypt-the-backup-data)
- [クラスタースナップショットを復元する](#restore-cluster-snapshots)
- [データベースまたはテーブルを復元する](#restore-a-database-or-a-table)
    - [データベースを復元する](#restore-a-database)
    - [テーブルを復元する](#restore-a-table)
    - [テーブルフィルターを使用して複数のテーブルを復元する](#restore-multiple-tables-with-table-filter)
    - [`mysql`スキーマから実行プランバインディングを復元する](#restore-execution-plan-bindings-from-the-mysql-schema)
- [暗号化されたスナップショットを復元する](#restore-encrypted-snapshots)

スナップショットのバックアップと復元の詳細については、以下を参照してください。

- [スナップショットのバックアップと復元ガイド](/br/br-snapshot-guide.md)
- [バックアップと復元のユースケース](/br/backup-and-restore-use-cases.md)

## クラスターのスナップショットをバックアップする {#back-up-cluster-snapshots}

`tiup br backup full`コマンドを使用して、TiDB クラスターの最新または指定したスナップショットをバックアップできます。コマンドの詳細については、 `tiup br backup full --help`コマンドを実行してください。

```shell
tiup br backup full \
    --pd "${PD_IP}:2379" \
    --backupts '2024-06-28 13:30:00 +08:00' \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file backupfull.log
```

上記のコマンドでは、次のようになります。

- `--backupts` : スナップショットの時点。形式は[TSO](/tso.md)またはタイムスタンプ（例： `400036290571534337` 、 `2024-06-28 13:30:00 +08:00` ）です。このスナップショットのデータがガベージコレクションされた場合、 `tiup br backup`コマンドはエラーを返し、 'br' は終了します。このパラメーターを指定しない場合、 `br`はバックアップ開始時刻に対応するスナップショットを選択します。
- `--log-file` : `br`ログが書き込まれる対象ファイル。

> **Note:**
>
> - v8.5.0 以降、 BRツールは、バックアップパフォーマンスを向上させるために、フルバックアップ中のテーブルレベルのチェックサム計算をデフォルトで無効にします ( `--checksum=false` )。
> - BRツールは既にGCへの自己適応をサポートしています。バックアップ中にTiDBのGCセーフポイントが先に進まないように、PDのタイムスタンプ`backupTS` （デフォルトでは最新のPDタイムスタンプ）をPDの`safePoint`に自動的に登録することで、GC設定を手動で設定する必要がなくなります。

バックアップ中は、ターミナルに以下のようにプログレスバーが表示されます。プログレスバーが100%に達すると、バックアップが完了します。

```shell
Full Backup <---------/................................................> 17.12%.
```

## データベースまたはテーブルをバックアップする {#back-up-a-database-or-a-table}

バックアップ＆リストア（BR）は、クラスタースナップショットまたは増分データバックアップから、指定されたデータベースまたはテーブルの部分的なデータのバックアップをサポートします。この機能により、スナップショットバックアップおよび増分データバックアップから不要なデータを除外し、ビジネスクリティカルなデータのみをバックアップできます。

### データベースをバックアップする {#back-up-a-database}

クラスター内のデータベースをバックアップするには、 `tiup br backup db`コマンドを実行します。

次の例では、 `test`データベースを Amazon S3 にバックアップします。

```shell
tiup br backup db \
    --pd "${PD_IP}:2379" \
    --db test \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file backuptable.log
```

上記のコマンドでは、 `--db`はデータベース名を指定し、その他のパラメーターは[TiDB クラスターのスナップショットをバックアップする](#back-up-cluster-snapshots)と同じです。

### テーブルをバックアップする {#back-up-a-table}

クラスター内のテーブルをバックアップするには、 `tiup br backup table`コマンドを実行します。

次の例では、 `test.usertable`テーブルを Amazon S3 にバックアップします。

```shell
tiup br backup table \
    --pd "${PD_IP}:2379" \
    --db test \
    --table usertable \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file backuptable.log
```

上記のコマンドでは、 `--db`と`--table`はそれぞれデータベース名とテーブル名を指定し、その他のパラメーターは[TiDB クラスターのスナップショットをバックアップする](#back-up-cluster-snapshots)と同じです。

### テーブルフィルターを使用して複数のテーブルをバックアップする {#back-up-multiple-tables-with-table-filter}

より多くの条件で複数のテーブルをバックアップするには、 `tiup br backup full`コマンドを実行し、 [テーブルフィルター](/table-filter.md)を`--filter`または`-f`に指定します。

次の例では、 `db*.tbl*`フィルタールールに一致するテーブルを Amazon S3 にバックアップします。

```shell
tiup br backup full \
    --pd "${PD_IP}:2379" \
    --filter 'db*.tbl*' \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file backupfull.log
```

## 統計のバックアップ {#back-up-statistics}

TiDB v7.5.0以降、 `br`コマンドラインツールに`--ignore-stats`パラメーターが導入されました。このパラメーターを`false`に設定すると、 `br`コマンドラインツールは列、インデックス、およびテーブルの統計情報のバックアップをサポートします。この場合、バックアップから復元されたTiDBデータベースの統計情報収集タスクを手動で実行したり、自動収集タスクの完了を待ったりする必要はありません。この機能により、データベースのメンテナンス作業が簡素化され、クエリパフォーマンスが向上します。

`--ignore-stats`パラメーターのデフォルト値は`true`です。つまり、BRはデフォルトでは統計情報をJSONとしてエクスポートしません。このパラメーターは、フルバックアップにおける統計テーブルデータのバックアップを制御しません。以下で説明する条件を満たす場合、BRはこれらのテーブルを物理的に復元できます。

以下は、クラスタースナップショットデータをバックアップし、テーブル統計を`--ignore-stats=false`でバックアップする例です。

```shell
tiup br backup full \
--storage local:///br_data/ --pd "${PD_IP}:2379" --log-file restore.log \
--ignore-stats=false
```

上記の構成でデータをバックアップした後、データを復元すると、バックアップにテーブル統計が含まれている場合、 `br`コマンドラインツールによってテーブル統計が自動的に復元されます (v8.0.0 以降、 `br`コマンドラインツールに`--load-stats`パラメーターが導入され、バックアップ統計を復元するかどうかが制御されます。デフォルトの動作では、バックアップ統計が復元されます。ほとんどの場合、 `false`に設定する必要はありません)。

```shell
tiup br restore full \
--storage local:///br_data/ --pd "${PD_IP}:2379" --log-file restore.log
```

> **Note:**
>
> v8.5.5以降、パラメーター`--load-stats`を`false`に設定すると、 BRは復元されたテーブルの統計情報をテーブル`mysql.stats_meta`に書き込まなくなります。復元が完了したら、SQL文[`ANALYZE TABLE`](/sql-statements/sql-statement-analyze-table.md)を手動で実行して関連する統計情報を更新できます。

論理インポートの場合、バックアップ時に`--ignore-stats=false`を設定すると、BRは統計情報をJSON形式でバックアップに含めます。復元時に、BRはJSON形式の統計情報をクラスターにインポートします。詳細については、 [LOAD STATS](/sql-statements/sql-statement-load-stats.md)を参照してください。

v8.5.5以降、 BRは`--fast-load-sys-tables`パラメーターを導入し、デフォルトで有効になっています。`br`コマンドラインツールを使用して新しいクラスターにデータを復元する場合、上流クラスターと下流クラスター間のテーブルとパーティションのIDを再利用できる場合（そうでない場合、 BRは自動的に統計の論理的なロードにフォールバックします）、 `--fast-load-sys-tables`を有効にすると、 BRはまず統計関連のシステムテーブルを一時システムデータベース`__TiDB_BR_Temporary_mysql`に復元し、次に`RENAME TABLE`文を使用してこれらのテーブルを`mysql`データベース内の対応するテーブルとアトミックにスワップします。

次に例を示します。

```shell
tiup br restore full \
--storage local:///br_data/ --pd "${PD_IP}:2379" --log-file restore.log --load-stats --fast-load-sys-tables
```

## バックアップデータを暗号化する {#encrypt-the-backup-data}

BRはバックアップ側でのバックアップデータの暗号化と[Amazon S3にバックアップする際のストレージ側](/br/backup-and-restore-storages.md#amazon-s3-server-side-encryption)での暗号化をサポートしています。必要に応じていずれかの暗号化方式を選択できます。

TiDB v5.3.0 以降では、次のパラメーターを設定することでバックアップデータを暗号化できます。

- `--crypter.method` : 暗号化アルゴリズム`aes128-ctr` `aes192-ctr`または`aes256-ctr`のいずれかになります。デフォルト値は`plaintext`で、データは暗号化されません。
- `--crypter.key` : 16進文字列形式の暗号化キー。アルゴリズム`aes128-ctr`の場合は128ビット（16バイト）、アルゴリズム`aes192-ctr`の場合は24バイト、アルゴリズム`aes256-ctr`の場合は32バイトのキーです。
- `--crypter.key-file` : キーファイル。`crypter.key`を渡さずに、キーが保存されているファイルパスをパラメーターとして直接渡すこともできます。

次に例を示します。

```shell
tiup br backup full\
    --pd ${PD_IP}:2379 \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --crypter.method aes128-ctr \
    --crypter.key 0123456789abcdef0123456789abcdef
```

> **Note:**
>
> - キーが失われると、バックアップデータをクラスターに復元できなくなります。
> - 暗号化機能は、 `br`および TiDB クラスター v5.3.0 以降で使用する必要があります。暗号化されたバックアップデータは、v5.3.0 より前のクラスターでは復元できません。

## クラスタースナップショットを復元する {#restore-cluster-snapshots}

`tiup br restore full`コマンドを実行すると、TiDB クラスターのスナップショットを復元できます。

```shell
tiup br restore full \
    --pd "${PD_IP}:2379" \
    --with-sys-table \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --ratelimit 128 \
    --log-file restorefull.log
```

上記のコマンドでは、次のようになります。

- `--with-sys-table` : BR は、アカウント権限データやSQL バインディングを含む**一部のシステムテーブルのデータ**を復元しますが、システム変数テーブル（ `mysql.tidb`および`mysql.global_variables` ）は除外されます。`--load-stats`オプションのデフォルト値は`true`で、 `--with-sys-table`とは独立して、バックアップから統計情報を復元するかどうかを制御します。論理インポートでは、バックアップ時に`--ignore-stats=false`を設定する必要があります。詳細については、 [統計のバックアップ](#back-up-statistics)および[`mysql`スキーマ内のテーブルを復元する](/br/br-snapshot-guide.md#restore-tables-in-the-mysql-schema)を参照してください。
- `--ratelimit` : 復元タスクを実行する**TiKVあたりの**最大速度。単位はMiB/sです。
- `--log-file` : `br`ログが書き込まれる対象ファイル。

復元中は、ターミナルに以下のプログレスバーが表示されます。プログレスバーが100%に達すると、復元タスクが完了します。 `br` 、データのセキュリティを確保するため、復元されたデータの検証を行います。

```shell
Split&Scatter Region <--------------------------------------------------------------------> 100.00%
Download&Ingest SST <---------------------------------------------------------------------> 100.00%
Restore Pipeline <-------------------------/...............................................> 17.12%
```

TiDB v8.5.5 以降では、 BRで`--fast-load-sys-tables`を指定して、新しいクラスターで統計を物理的に復元できるようになりました。

```shell
tiup br restore full \
    --pd "${PD_IP}:2379" \
    --with-sys-table \
    --fast-load-sys-tables \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --ratelimit 128 \
    --log-file restorefull.log
```

> **Note:**
>
> `REPLACE INTO` SQL文を使用したシステムテーブルの論理的な復元とは異なり、物理的な復元ではシステムテーブル内の既存のデータが完全に上書きされます。

## データベースまたはテーブルを復元する {#restore-a-database-or-a-table}

`br`を使用すると、バックアップデータから指定したデータベースまたはテーブルの部分的なデータを復元できます。この機能により、復元中に不要なデータを除外できます。

### データベースを復元する {#restore-a-database}

データベースをクラスターに復元するには、 `tiup br restore db`コマンドを実行します。

次の例では、バックアップデータから`test`データベースをターゲットクラスターに復元します。

```shell
tiup br restore db \
    --pd "${PD_IP}:2379" \
    --db "test" \
    --ratelimit 128 \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file restore_db.log
```

上記のコマンドでは、 `--db`は復元するデータベースの名前を指定し、その他のパラメーターは[TiDB クラスターのスナップショットを復元する](#restore-cluster-snapshots)と同じです。

> **Note:**
>
> バックアップデータをリストアする際、 `--db`で指定したデータベース名は、バックアップコマンドの`-- db`で指定したデータベース名と一致している必要があります。一致しない場合、リストアは失敗します。これは、バックアップデータのメタファイル（ `backupmeta`ファイル）にデータベース名が記録されており、同じ名前のデータベースにしかリストアできないためです。推奨される方法は、別のクラスターにある同じ名前のデータベースにバックアップデータをリストアすることです。

### テーブルを復元する {#restore-a-table}

単一のテーブルをクラスターに復元するには、 `tiup br restore table`コマンドを実行します。

次の例では、 `test.usertable`テーブルを Amazon S3 からターゲットクラスターに復元します。

```shell
tiup br restore table \
    --pd "${PD_IP}:2379" \
    --db "test" \
    --table "usertable" \
    --ratelimit 128 \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file restore_table.log
```

上記のコマンドでは、 `--table`は復元するテーブルの名前を指定し、その他のパラメーターは[データベースを復元する](#restore-a-database)と同じです。

### テーブルフィルターを使用して複数のテーブルを復元する {#restore-multiple-tables-with-table-filter}

より複雑なフィルタールールを使用して複数のテーブルを復元するには、 `tiup br restore full`コマンドを実行し、 [テーブルフィルター](/table-filter.md)を`--filter`または`-f`に指定します。

次の例では、 `db*.tbl*`フィルタールールに一致するテーブルを Amazon S3 からターゲットクラスターに復元します。

```shell
tiup br restore full \
    --pd "${PD_IP}:2379" \
    --filter 'db*.tbl*' \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file restorefull.log
```

### `mysql`スキーマから実行プランバインディングを復元する {#restore-execution-plan-bindings-from-the-mysql-schema}

クラスターの実行プランバインディングを復元するには、 `--with-sys-table`オプションと、復元する`mysql`スキーマを指定する`--filter`または`-f`オプションを含む`tiup br restore full`コマンドを実行します。

以下は`mysql.bind_info`テーブルを復元する例です。

```shell
tiup br restore full \
    --pd "${PD_IP}:2379" \
    --filter 'mysql.bind_info' \
    --with-sys-table \
    --ratelimit 128 \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --log-file restore_system_table.log
```

復元が完了したら、実行計画のバインディング情報を[`SHOW GLOBAL BINDINGS`](/sql-statements/sql-statement-show-bindings.md)で確認できます。

```sql
SHOW GLOBAL BINDINGS;
```

復元後の実行プランバインディングの動的ロードは、まだ最適化中です（関連する問題は[#46527](https://github.com/pingcap/tidb/issues/46527)と[#46528](https://github.com/pingcap/tidb/issues/46528)です）。復元後、実行プランバインディングを手動で再ロードする必要があります。

```sql
-- Ensure that the mysql.bind_info table has only one record for builtin_pseudo_sql_for_bind_lock. If there are more records, you need to manually delete them.
SELECT count(*) FROM mysql.bind_info WHERE original_sql = 'builtin_pseudo_sql_for_bind_lock';
DELETE FROM bind_info WHERE original_sql = 'builtin_pseudo_sql_for_bind_lock' LIMIT 1;

-- Force to reload the binding information.
ADMIN RELOAD BINDINGS;
```

## 暗号化されたスナップショットを復元する {#restore-encrypted-snapshots}

バックアップデータを暗号化した後、データを復元するには、対応する復号パラメーターを渡す必要があります。復号アルゴリズムとキーが正しいことを確認してください。復号アルゴリズムまたはキーが正しくない場合、データを復元できません。以下は例です。

```shell
tiup br restore full\
    --pd "${PD_IP}:2379" \
    --storage "s3://${backup_collection_addr}/snapshot-${date}?access-key=${access-key}&secret-access-key=${secret-access-key}" \
    --crypter.method aes128-ctr \
    --crypter.key 0123456789abcdef0123456789abcdef
```
