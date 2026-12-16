---
title: ti fs list-file-system-events
summary: 時間範囲、タイプ、ステータス、作成者でファイルシステムの変更イベントを確認し、TiDB Cloud CLI で変更ログをページネーションしながら参照します。
---

# ti fs list-file-system-events

1 つのファイルシステムについて記録された変更イベントを、新しいものから順に一覧表示します。`--file-system-id` でその ID を指定し、TiDB Cloud API 認証情報で認証してください。ファイルシステムトークンではこのコマンドを認可できません。

> **Note:**
>
> TiDB Cloud CLI (`ti`) は現在パブリックプレビューです。機能およびコマンドラインインターフェースは、予告なく変更される場合があります。

## 構文 {#syntax}

```text
ti fs list-file-system-events
  --file-system-id <string>
  [--type <string>]
  [--status <string>]
  [--author <string>]
  [--author-contains <string>]
  [--start-time <string>]
  [--end-time <string>]
  [--limit <int32>]
  [--before-id <int64>]
  [--all]
  [--help]
  [--version]
```

## オプション {#options}

| オプション | 必須 | 説明 |
| --- | --- | --- |
| `--file-system-id <string>` | はい | 変更ログを読み取る対象のファイルシステムです。このオプションは明示的に指定する必要があります。`TI_FS_FILE_SYSTEM_ID` では置き換えられません。 |
| `--type <string>` | いいえ | [イベントタイプ](#event-types)でフィルタリングします。フラグを繰り返して指定するか、値をカンマで区切って指定します。省略した場合は、すべてのタイプが含まれます。 |
| `--status <string>` | いいえ | `started`、`succeeded`、`failed`、`cancelled`、または `skipped` でフィルタリングします。 |
| `--author <string>` | いいえ | 記録された作成者に完全一致させます。例として、API キー認証では `apikey-<public-key>`、コンソールユーザーでは `user@example.com` のようなメールアドレス、workspace token では `workspace_token` があります。 |
| `--author-contains <string>` | いいえ | 記録された作成者に対して、大文字小文字を区別しない部分一致を行います。 |
| `--start-time <string>` | いいえ | この時刻以降（この時刻を含む）に記録されたイベントを含めます。`2026-12-01T00:00:00Z` のように、日付、時刻、タイムゾーンを指定してください。省略した場合、開始時刻フィルタは適用されません。 |
| `--end-time <string>` | いいえ | この時刻以前（この時刻を含む）に記録されたイベントを含めます。`2026-12-02T00:00:00Z` のように、日付、時刻、タイムゾーンを指定してください。省略した場合、終了時刻フィルタは適用されません。 |
| `--limit <int32>` | いいえ | 0 から 200 までのページサイズです。デフォルトは `0` で、この場合はサービスのデフォルトである 50 イベントが使用されます。 |
| `--before-id <int64>` | いいえ | このイベント ID より古いイベントを返します。デフォルトは `0` で、最新ページから開始します。負の値は拒否されます。 |
| `--all` | いいえ | ページをまたいで一致するすべてのイベントを取得します。各ページサイズは `--limit` で制御されます。 |
| `--help` | いいえ | ヘルプ情報を表示します。 |
| `--version` | いいえ | バージョン情報を表示します。 |

すべてのコマンドで共通のオプションについては、[グローバルオプション](/ai/ti/reference/ti-cli-reference.md#global-options)を参照してください。

時刻の値では、`T` は日付と時刻の区切りを表し、`Z` は UTC を意味します。`Z` はタイムゾーンオフセットに置き換えることもできます。たとえば、`2026-12-01T08:00:00+08:00` は `2026-12-01T00:00:00Z` と同じ時刻を表します。

`--start-time` のみを使用すると特定時刻以降のイベントを表示でき、`--end-time` のみを使用すると特定時刻以前のイベントを表示できます。両方を指定する場合、開始時刻は終了時刻より後であってはなりません。CLI は、リクエストを送信する前に無効なタイムスタンプや逆転した範囲を拒否します。

## イベントタイプ {#event-types}

サービスは現在、以下のイベントタイプを記録します。`--type` には正確な値を使用してください。

| イベントタイプ | 操作 |
| --- | --- |
| `EventCreateFilesystem` | ファイルシステムを作成します。 |
| `EventDeleteFilesystem` | ファイルシステムを削除します。 |
| `EventUpdateFilesystem` | ファイルシステムのメタデータを更新します。 |
| `EventUpdateFilesystemQuota` | 使用量制限を更新します。 |
| `EventUpdateFilesystemProject` | 関連付けられたプロジェクトを変更します。 |
| `EventUpdateFilesystemExtractConfig` | コンテンツ抽出設定を更新します。 |
| `EventUpdateFilesystemEmbeddingConfig` | 埋め込み設定を更新します。 |
| `EventUpdateFilesystemObjectNamespace` | オブジェクトストレージの namespace バインディングを更新します。 |
| `EventDeleteFilesystemObjectNamespace` | オブジェクトストレージの namespace バインディングをクリアします。 |
| `EventGenerateFilesystemToken` | ファイルシステムトークンを生成します。 |
| `EventRevokeFilesystemToken` | ファイルシステムトークンを失効させます。 |
| `EventActivateFilesystemToken` | ファイルシステムトークンを有効化します（`ti fs enable-file-system-token`）。 |
| `EventDeactivateFilesystemToken` | ファイルシステムトークンを無効化します（`ti fs disable-file-system-token`）。 |
| `EventUpdateMigrationFilesystemState` | ファイルシステムの移行状態を更新します。 |

新しいイベントタイプが追加される場合があります。ファイルシステムでどのタイプが記録されているかを確認するには、`--type` を省略し、すべてのページにわたって `events[].type` を確認してください。古いタイプ名で記録されたイベントは、要約として `Filesystem changed.` が表示され、タイプではフィルタリングできません。

## 例 {#examples}

- 最近の失敗した操作を確認します。

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --status failed --limit 20 --output text
    ```

- トークン生成および失効イベントを確認します。

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --type EventGenerateFilesystemToken,EventRevokeFilesystemToken \
      --output text
    ```

- 時間範囲内のすべてのイベントを取得します。

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --start-time "2026-12-01T00:00:00Z" \
      --end-time "2026-12-02T00:00:00Z" \
      --all --output text
    ```

- 特定の TiDB Cloud API キーペアで実行された操作に関するすべてのイベントを取得します。`<public-key>` は公開キーに置き換え、`apikey-` プレフィックスはそのまま保持してください。

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --author "apikey-<public-key>" --all \
      --query 'events[].{type: type, status: status, summary: summary}'
    ```

- 最初の例のカーソルを使用して、失敗した操作の次のページを読み取ります。

    ```bash
    ti fs list-file-system-events \
      --file-system-id "<file-system-id>" \
      --status failed --before-id <next-before-id> --limit 20 --output text
    ```

## 出力 {#output}

JSON 出力には、`file_system_id`、`events`、`total`、およびオプションの `next_before_id` カーソルが含まれます。各イベントには `id`、`created_at`、`type`、`status`、`summary` が含まれ、利用可能な場合は `author`、`resource`、`detail` も含まれます。

`resource` オブジェクトが存在する場合、その `kind` によって影響を受けたリソースを識別し、利用可能な場合はその `id` と `name` も含まれます。

`total` は、すべてのページにわたる一致イベント数を表します。1 つの操作で、`started` の後に `succeeded` または `failed` が続くように複数のイベントが生成されることがあるため、この数は操作数を上回る場合があります。同じ操作のイベントをグループ化するには、`detail.operation_id` を使用してください。

一致するすべてのイベントを自動的に取得するには `--all` を使用します。手動でページネーションするには、`next_before_id` を `--before-id` に渡し、元のフィルタを繰り返してください。古いイベントが残っていない場合でも、サービスは完全なページに対してカーソルを返すため、次のページが空になることがあります。`next_before_id` が省略されたら停止してください。

テキスト出力には、`TIME`、`TYPE`、`STATUS`、`AUTHOR`、`SUMMARY` の各カラム、イベント数、および存在する場合は次ページのカーソルが表示されます。

このログには、上記の管理操作が記録されます。読み取り、トークン更新、およびイベント開始前に拒否されたリクエストは記録されません。[アプリケーションジャーナル](/tidb-cloud-filesystem/use-filesystem-journals.md)には、アプリケーションまたはエージェントによって書き込まれたエントリが含まれており、このログとは別です。

## 関連ドキュメント {#related-documentation}

- [TiDB Cloud Filesystem でファイルシステムを管理する](/tidb-cloud-filesystem/manage-filesystem-resources.md)
- [TiDB Cloud Filesystem CLI コマンドリファレンス](/ai/ti/reference/ti-filesystem.md)