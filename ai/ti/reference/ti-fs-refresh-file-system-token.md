---
title: ti fs refresh-file-system-token
summary: 1 つのファイルシステムトークンをローテーションし、その置き換え用の平文値を 1 回だけ返します。
---

# ti fs refresh-file-system-token

指定したオーナートークンまたはスコープ付きトークンをローテーションし、その置き換え値を 1 回だけ返します。トークン ID と権限は変わりません。デフォルトでは、以前の値は認証の変更が反映された後に機能しなくなります。反映には約 10 秒かかる場合があります。`--grace` を使用すると、アプリケーションを新しい値に更新している間も古いトークン値を引き続き使用できます。

> **Warning:**
>
> 更新は冪等ではありません。リクエストが成功してもレスポンスを受信できなかった場合は、古いトークンを使って再試行しないでください。代わりに、別のトークンを生成し、アプリケーションがそれを使用するように更新してください。

> **Note:**
>
> TiDB Cloud CLI (`ti`) は現在パブリックプレビューです。その機能およびコマンドラインインターフェースは、予告なく変更される場合があります。

## 構文 {#syntax}

```text
ti fs refresh-file-system-token
  [--file-system-id <string>]
  [--fs-token <string>]
  [--ttl <duration>]
  [--grace <duration>]
  [--dry-run]
  [--help]
  [--version]
```

## オプション {#options}

- `--file-system-id <string>`: 指定したトークンからデコードされたファイルシステム ID を検証します。ローカルで選択されたトークンを読み込む場合、このオプションは必須です。
- `--fs-token <string>`: 現在のトークンを指定します。シェル履歴やプロセス一覧への露出を避けるため、`TI_FS_TOKEN` の使用を推奨します。デフォルトでは、まず `TI_FS_TOKEN` を使用し、次に選択されたローカル認証情報を使用します。
- `--ttl <duration>`: 新しい有効期間は、秒に換算した値が正の整数になるように、オーナートークンの場合は 365 日間以内、スコープ付きトークンの場合は 7 日間（`168h`）以内で指定します。このオプションを省略すると、以前の有効期間が引き継がれますが、スコープ付きトークンの有効期間は最長 7 日間に制限されます。
- `--dry-run`: トークンをローテーションせずに、トークンの選択、リージョン、TTL、および既知のローカルマウント競合を検証します。
- `--help`: ヘルプ情報を表示します。
- `--version`: バージョン情報を表示します。
- `--grace <duration>`: 以前の値を、指定した期間（0 以上の整数秒、最大 24 時間）だけ有効なままにします。猶予期間を設けない場合は、省略するか `0s` を設定してください。サービスは、この期間を古いトークンと新しいトークンの有効期限のうち早い方までに短縮します。負の値、1 秒未満の値、および 24 時間を超える値はローカルで拒否されます。

すべてのコマンドで共通のオプションについては、[グローバルオプション](/ai/ti/reference/ti-cli-reference.md#global-options) を参照してください。

`--dry-run` は、トークンをローテーションせずに、要求された猶予期間を検証します。`rotation_grace` チェックは、`--grace` が `0s` より大きい場合にのみ含まれます。

## 例 {#examples}

マウントされたファイルシステムでは、トークンを更新する前に、書き込み側を停止し、開いているファイルを閉じて、正常にアンマウントしてください。その後、新しい値で再度マウントします。猶予期間を設定しても、実行中のマウント内の認証情報は更新されません。

- アプリケーションを新しいトークンに更新するために 5 分を要求します。

    ```bash
    # Inject the current TI_FS_TOKEN from a secret manager before running this command.
    refresh_result=$(mktemp "${TMPDIR:-/tmp}/ti-refreshed-token.XXXXXX") &&
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token --grace 5m > "$refresh_result"
    ```

    `mktemp` は、現在のユーザーだけがアクセスできる新しいファイルを作成します。`$refresh_result` に保存された `fs_token` を使用して、[猶予期間中にアプリケーションを更新](#update-applications-during-the-grace-period)してください。新しいトークンを認証情報ストアに保存したら、一時ファイルを削除してください。

- 選択されたローカル認証情報を更新します。

    ```bash
    # ti atomically replaces the local credential after receiving the new token.
    ti fs refresh-file-system-token --file-system-id "<file-system-id>"
    ```

- シークレットマネージャーから提供されたトークンを更新します。

    ```bash
    # Read the current token without echoing it or storing it in shell history.
    printf 'Current FS token: ' >&2
    read -r -s TI_FS_TOKEN
    printf '\n' >&2
    export TI_FS_TOKEN

    # Capture the one-time replacement in a fresh private file.
    refresh_result=$(mktemp "${TMPDIR:-/tmp}/ti-refreshed-token.XXXXXX") &&
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token > "$refresh_result"
    unset TI_FS_TOKEN
    ```

    `fs_token` を `$refresh_result` からシークレットマネージャーに保存し、アプリケーションで使用される認証情報を更新してください。その後、一時ファイルを削除してください。

- 更新中にトークンの有効期間を変更します。

    ```bash
    # Read the current token without echoing it or storing it in shell history.
    printf 'Current FS token: ' >&2
    read -r -s TI_FS_TOKEN
    printf '\n' >&2
    export TI_FS_TOKEN

    # Rotate the token and set its new lifetime to 30 days.
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token --ttl 720h
    unset TI_FS_TOKEN
    ```

## 出力 {#output}

`ti fs refresh-file-system-token` の JSON 出力には、新しいトークン値が `fs_token` に含まれます。次のフィールドは、アプリケーションが古い値をどれくらいの期間使い続けられるかを示します。

| フィールド | 説明 |
| --- | --- |
| `grace_seconds` | 実際の猶予期間（秒）です。いずれかのトークンの有効期限がより早い場合、要求した期間より短くなることがあります。`0` は、古い値に猶予期間がないことを意味します。 |
| `previous_expires_at` | 古い値が機能しなくなる時刻です。`grace_seconds` が `0` の場合は省略されます。 |

ローカルに保存されたトークンを更新する場合、`ti` はローカル認証情報を自動的に更新します。`TI_FS_TOKEN` または `--fs-token` でトークンを指定する場合は、そのソースを自分で更新する必要があります。このコマンドは、外部シークレットマネージャーや他のアプリケーションが保持している認証情報は更新しません。

## 猶予期間中にアプリケーションを更新する {#update-applications-during-the-grace-period}

猶予期間中、アプリケーションは古いトークン値または新しいトークン値のどちらでも、同じ権限で使用できます。更新コマンドが返す `previous_expires_at` の期限までに、次の手順を完了してください。

1. 新しい `fs_token` をシークレットマネージャーまたはアプリケーションの認証情報ストアに保存します。
2. 古いトークンを使用している各アプリケーション、スクリプト、または CI ジョブを更新します。たとえば、その `TI_FS_TOKEN` の値を置き換えます。起動時にのみ認証情報を読み取るプロセスは再起動してください。
3. これらのアプリケーションが、新しい値で必要なパスにアクセスできることを確認します。期限を過ぎると、古い値は機能しなくなります。

以後の更新コマンドでは新しい値を使用してください。猶予期間中に古い値で更新しようとすると、`token refresh conflict` で失敗します。再度更新する前に、アプリケーションが新しい値に切り替わるまで待ってください。別の更新を行うと、最初の猶予期間で保持されていた古い値は無効になります。

古い値は `previous_expires_at` に自動的に機能しなくなります。これを廃止するために `delete-file-system-token` を実行しないでください。両方の値は同じトークン ID を共有しているため、新しい値も取り消されます。トークンを無効化すると、期限前でも両方の値がブロックされます。認証の変更が反映されるまでには約 10 秒かかる場合があります。

## 関連ドキュメント {#related-documentation}

- [`ti fs generate-file-system-token`](/ai/ti/reference/ti-fs-generate-file-system-token.md)
- [TiDB Cloud CLI のトラブルシューティング](/ai/ti/reference/ti-troubleshooting.md)
