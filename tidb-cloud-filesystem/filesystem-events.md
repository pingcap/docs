---
title: TiDB Cloud Filesystem Events
summary: TiDB Cloud Filesystem のイベントを表示し、イベント履歴をフィルタリングし、サポートされているイベントタイプと保持ポリシーを確認する方法を説明します。
---

# TiDB Cloud Filesystem Events

TiDB Cloud Filesystem は、各ファイルシステムの過去のイベントを記録します。*イベント* には、ファイルシステム管理操作（使用量制限の更新やアクセストークンの生成など）に加え、その発生時刻と実行者が記録されます。

## イベントを表示する {#view-events}

これらのイベントは、TiDB Cloud コンソールまたは TiDB Cloud CLI のいずれかを使用して表示できます。

<SimpleTab groupId="console-cli">

<div label="Console" value="console">

ファイルシステムのイベントを表示するには、次の手順を実行します。

1. [**File Systems**](https://tidbcloud.com/filesystems) ページで、クラウドプロバイダーとリージョンを選択し、対象のファイルシステム名をクリックして概要ページに移動します。

    > **Tip:**
    >
    > 複数の組織に所属している場合は、最初に対象の組織に切り替えてください。

2. 左側のナビゲーションペインで **Events** をクリックします。

このページには、デフォルトで過去 2 日間のイベントが表示されます。イベントは、タイプ、ステータス、実行者、時間範囲でフィルタリングできます。

カスタムの時間範囲を指定するには、次の操作を行います。

1. デフォルトで **Past 2 days** と表示されている時間範囲メニューを開き、**Custom** を選択します。
2. **Start** と **End** の日時を設定します。メニュー下部に表示されるタイムゾーン情報を確認してください。
3. **Apply** をクリックして、その時間範囲のイベントを表示します。

</div>

<div label="CLI" value="cli">

開始する前に、[TiDB Cloud CLI をインストール](/tidb-cloud-filesystem/filesystem-quick-start.md#step-1-install-tidb-cloud-cli)し、[TiDB Cloud API keys を使用して設定](/tidb-cloud-filesystem/filesystem-quick-start.md#step-2-configure-tidb-cloud-cli)してください。イベントの表示には API keys が必要です。ファイルシステムトークンではイベント履歴へのアクセス権は付与されません。

ファイルシステムの最近のイベントを一覧表示します。`<file-system-id>` は実際の ID に置き換えてください。ID が不明な場合は、`ti fs list-file-systems` を実行して確認できます。

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --output text
```

> **Note:**
>
> ファイルシステムが CLI に設定されているリージョンとは異なるリージョンにある場合は、`ti fs list-file-systems` と `ti fs list-file-system-events` の両方で `--region "<region-code>"` を使用してリージョンを明示的に指定してください。

デフォルトでは、`ti fs list-file-system-events` コマンドは最大 50 件のイベントを新しい順に返します。各行には、イベントの発生時刻、タイプとステータス、実行者、変更内容の要約が表示されます。

`TI_FS_FILE_SYSTEM_ID` を設定している場合でも、このコマンドでは常に `--file-system-id` を指定してください。

失敗した操作を調査するには、`--status failed` を追加します。

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --status failed \
  --output text
```

さらにフィルタを追加して結果を絞り込むこともできます。

- 特定の操作タイプのみを表示するには、[記録されるイベント](#logged-events) に記載されているタイプ名の前に `Event` プレフィックスを付けて `--type` を使用します。たとえば、`--type EventGenerateFilesystemToken` はトークン生成イベントを表示します。
- 特定のユーザーによって実行されたイベントを表示するには、記録されたメールアドレスに完全一致させる `--author "user@example.com"` を使用するか、大文字小文字を区別せず一部一致させる `--author-contains "example.com"` を使用します。

最初のページだけでなく、条件に一致するすべてのイベントを取得するには、コマンドに `--all` を追加します。

特定の時間範囲のイベントを表示するには、`--start-time` と `--end-time` を使用します。例:

```shell
ti fs list-file-system-events \
  --file-system-id "<file-system-id>" \
  --start-time "2026-12-01T00:00:00Z" \
  --end-time "2026-12-02T00:00:00Z" \
  --all \
  --output text
```

日時は例のように指定してください。`T` は日付と時刻の区切りで、`Z` は UTC を意味します。別のタイムゾーンを使用する場合は、`Z` をそのオフセットに置き換えます。たとえば、`2026-12-01T08:00:00+08:00` は `2026-12-01T00:00:00Z` と同じ時刻を表します。

特定の時刻以降のイベントを表示するには `--start-time` のみを使用し、特定の時刻以前のイベントを表示するには `--end-time` のみを使用します。両方を指定する場合、開始時刻は終了時刻より後であってはなりません。

フィルタの完全な一覧、ページサイズのオプション、手動ページネーションの手順については、[`list-file-system-events` リファレンス](/ai/ti/reference/ti-fs-list-file-system-events.md)を参照してください。

</div>

</SimpleTab>

## 記録されるイベント {#logged-events}

TiDB Cloud Filesystem は、次の種類のイベントを記録します。

| イベントタイプ | 説明 |
| :--- | :--- |
| CreateFilesystem | ファイルシステムを作成する |
| DeleteFilesystem | ファイルシステムを削除する |
| UpdateFilesystem | 名前やラベルなどのファイルシステムメタデータを更新する |
| UpdateFilesystemQuota | ファイルシステムの使用量制限を更新する |
| UpdateFilesystemProject | ファイルシステムのプロジェクトラベルを更新する |
| UpdateFilesystemExtractConfig | コンテンツ抽出設定を更新する |
| UpdateFilesystemEmbeddingConfig | 埋め込み設定を更新する |
| UpdateFilesystemObjectNamespace | ファイルシステムが使用するオブジェクト名前空間を設定または変更する |
| DeleteFilesystemObjectNamespace | ファイルシステムからオブジェクト名前空間のバインディングを削除する |
| GenerateFilesystemToken | ファイルシステムトークンを生成する |
| RevokeFilesystemToken | ファイルシステムトークンを失効させる |
| ActivateFilesystemToken | ファイルシステムトークンを有効化する |
| DeactivateFilesystemToken | ファイルシステムトークンを無効化する |

> **Note:**
>
> 読み取り操作および操作開始前に拒否されたリクエストは記録されません。
>
> トークンイベントについては、次の点に注意してください。
>
> - ファイルシステム作成時に最初に発行されるトークンには、個別の `GenerateFilesystemToken` イベントはありません。
> - トークンのリフレッシュは記録されません。
> - **Files** ページを開くと、ファイル参照用の読み取り専用トークンが自動的に生成されることがあります。この操作は、手動でトークンを作成していなくても、あなたの名前で `GenerateFilesystemToken` イベントとして表示されます。

## イベントの詳細 {#event-details}

各イベントについて、次の情報が記録されます。

- **Event Type**: 変更の種類。
- **Status**: 操作のステータス。**Started**、**Succeeded**、**Failed**、**Cancelled**、または **Skipped** です。

    操作は最初に **Started** として表示されます。操作が完了すると、最終ステータスである **Succeeded**、**Failed**、**Cancelled**、または **Skipped** を示す別の行が表示されます（Skipped は、そのアクションで変更が行われなかったことを意味します。たとえば、リクエストが現在の設定をそのまま繰り返した場合です）。この 2 行は同じ操作を表します。**Started** しか表示されていない場合は、まだ最終ステータスが記録されていません。

- **Message**: 変更内容の要約。省略表示されたメッセージにカーソルを合わせると全文を確認できます。
- **Time**: イベントが記録された時刻。
- **Triggered by**: イベントを実行した主体。ユーザーのメールアドレス、API key identifier、または `workspace_token` などの呼び出し元タイプで識別されます。バックグラウンドジョブによって完了したイベントには `system` と表示されます。

## イベント保持ポリシー {#event-retention-policy}

既存のファイルシステムのイベントデータは 90 日間保持されます。ファイルシステムを削除すると、コンソールでその **Events** ページを表示できなくなります。