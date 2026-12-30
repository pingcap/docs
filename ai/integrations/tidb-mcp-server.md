---
title: TiDB MCP Server
summary: TiDB MCPサーバーを使用すると、自然言語による指示でTiDBデータベースを管理できます。
---

# TiDB MCPサーバー {#tidb-mcp-server}

TiDB MCP Serverは、自然言語による指示を用いてTiDBデータベースとやり取りできるオープンソースツールです。

## MCPとTiDB MCPサーバーの理解 {#understanding-mcp-and-tidb-mcp-server}

[モデルコンテキストプロトコル（MCP）](https://modelcontextprotocol.io/introduction)は、LLMと外部ツール間の通信を標準化するプロトコルです。

MCPはクライアント/サーバーアーキテクチャを採用しており、ホストアプリケーションが複数の外部サーバーに接続できるようになっています。

- **ホスト**：Claude DesktopやCursorなどのIDEといった、MCPサーバーへの接続を開始するAI搭載アプリケーション。

- **クライアント**：ホストアプリケーションに組み込まれたコンポーネントで、個々のMCPサーバーと1対1の接続を確立します。

- **サーバー**： **TiDB MCPサーバー**などの外部サービスで、クライアントが外部システムとやり取りするためのツール、コンテキスト、およびプロンプトを提供します。

**TiDB MCPサーバー**は、MCP互換サーバーであり、MCPクライアントがTiDBデータベースとやり取りするためのツールとコンテキストを提供します。

## 前提条件 {#prerequisites}

始める前に、以下のものを用意してください。

- **MCP 互換クライアント**: 例:[Cursor](/ai/integrations/tidb-mcp-cursor.md)や[Claude Desktop](/ai/integrations/tidb-mcp-claude-desktop.md)。
- **Python (&gt;=3.10) と uv** : Python (3.10 以降) と`uv`がインストールされていることを確認します。 [インストールガイド](https://docs.astral.sh/uv/getting-started/installation/)に従って`uv`をインストールします。
- **{{{ .starter }}}インスタンス**: [TiDB Cloud](https://tidbcloud.com/free-trial)で無料の{{{ .starter }}}インスタンスを作成できます。

## サポートされているMCPクライアント {#supported-mcp-clients}

TiDB MCPサーバーを特定のMCPクライアントで使用する詳細な例については、以下のガイドを参照してください。

- [Cursor](/ai/integrations/tidb-mcp-cursor.md)
- [Claude Desktop](/ai/integrations/tidb-mcp-claude-desktop.md)

上記のリストにMCPクライアントが含まれていない場合は、以下のセットアップ手順に従ってください。

## セットアップ手順 {#setup-steps}

TiDB MCPサーバーは、MCPクライアント向けに以下のトランスポートをサポートしています。

- 標準入出力（STDIO）トランスポート（デフォルト）
- Server-Sent Events（SSE）トランスポート
- Streamable HTTPトランスポート。`pytidb[mcp]` v0.0.15以降でサポートされています

TiDB MCPサーバーはデフォルトでSTDIOを使用するため、事前にスタンドアロンサーバーを起動する必要はありません。

ネットワークトランスポートでは、以下のCLIオプションまたは環境変数を使用して、リッスンするインターフェースとポートを設定できます。

- `--transport [stdio|sse|streamable-http]` または `TIDB_MCP_TRANSPORT`
- `--host` または `TIDB_MCP_HOST` でリッスンホストを設定します。デフォルト値は `127.0.0.1` です。
- `--port` または `TIDB_MCP_PORT` でリッスンポートを設定します。デフォルト値は `8000` です。

ネットワークトランスポートをリモートクライアントに公開する場合、現在の `tidb-mcp-server` CLIには組み込みの認証オプションがありません。可能な場合はデフォルトのループバックバインディングを使用してください。リモートアクセスの場合は、認証を行うリバースプロキシまたはその他のネットワークアクセス制御の背後にサーバーを配置してください。

デフォルトのループバックバインディングでは、サーバーは `Host` ヘッダーと、存在する場合は `Origin` ヘッダーを検証します。アップストリームの `Host` ヘッダーにループバックアドレスとポート（たとえば `127.0.0.1:8000`）を送信するようにリバースプロキシを設定してください。`Host` にポートが含まれていない場合や外部ホスト名を使用している場合、サーバーは `421 Invalid Host header` を返します。`Origin` がループバック許可リスト外の場合は、`403 Invalid Origin header` を返します。

`0.0.0.0` のような非ループバックバインディングでは、CLIはこれらのチェックを無効のままにします。リッスンポートに直接接続できるクライアントは、設定されたTiDBユーザーの権限でツールを実行できます。

MCPクライアントに合ったトランスポートを選択してください。

### STDIOモード {#stdio-mode}

STDIOモードを使用してMCPクライアントにTiDB MCPサーバーを設定するには、以下の手順を実行してください。

1. MCPサーバーの設定方法については、MCPクライアントのドキュメントを参照してください。

2. TiDB Cloudコンソールで、[**My TiDB**](https://tidbcloud.com/tidbs)ページに移動し、対象の{{{ .starter }}}インスタンスの名前をクリックして概要ページに移動します。

3. 接続パラメーターを取得するには、右上隅の**Connect**をクリックしてください。

4. AIアプリケーションの設定ファイルの`mcpServers`セクションで、接続パラメーターを使用してTiDB MCPサーバーを設定します。

    MCP設定ファイルの例：

    ```json
    {
      "mcpServers": {
        "TiDB": {
          "command": "uvx --from pytidb[mcp]==0.0.15 tidb-mcp-server",
          "env": {
            "TIDB_HOST": "localhost",
            "TIDB_PORT": "4000",
            "TIDB_USERNAME": "root",
            "TIDB_PASSWORD": "",
            "TIDB_DATABASE": "test"
          }
        }
      }
    }
    ```

### Server-Sent Events（SSE）モード {#server-sent-events-sse-mode}

MCP仕様では、HTTP+SSEはstreamable HTTPに置き換えられ、非推奨になっています。TiDB MCP Serverは引き続きSSEをサポートしていますが、新しいリモートデプロイでは、MCPクライアントが対応している場合はstreamable HTTPを使用してください。

MCPクライアントでSSEモードを使用してTiDB MCPサーバーを設定するには、以下の手順を実行してください。

1. MCPサーバーの設定方法については、MCPクライアントのドキュメントを参照してください。

2. TiDB Cloudコンソールで、[**My TiDB**](https://tidbcloud.com/tidbs)ページに移動し、対象の{{{ .starter }}}インスタンスの名前をクリックして概要ページに移動します。

3. 接続パラメーターを取得するには、右上隅の**Connect**をクリックしてください。

4. Bashまたはzshで、既存の `TIDB_DATABASE_URL` をクリアして、サーバーが個別の接続パラメーターを使用するようにします。`{host}` は **Connect** ダイアログの完全なホスト名に、`{prefix}` はユーザー名プレフィックスに、`test` はデータベース名に置き換えてください。プロンプトが表示されたらTiDBパスワードを入力します。

    ```bash
    unset TIDB_DATABASE_URL
    export TIDB_HOST='{host}'
    export TIDB_PORT=4000
    export TIDB_USERNAME='{prefix}.root'
    export TIDB_DATABASE='test'
    printf 'TiDB password: '
    IFS= read -r -s TIDB_PASSWORD
    printf '\n'
    export TIDB_PASSWORD
    ```

5. 同じシェルセッションで、`--transport sse`オプションを指定して TiDB MCP サーバーを起動します。

    ```bash
    uvx --from "pytidb[mcp]==0.0.15" tidb-mcp-server --transport sse
    ```

6. `TiDB` MCPサーバー構成を、AIアプリケーション設定ファイルの`mcpServers`セクションに追加します。

    ```json
    {
      "mcpServers": {
        "TiDB": {
          "url": "http://localhost:8000/sse"
        }
      }
    }
    ```

### Streamable HTTPモード {#streamable-http-mode}

streamable HTTPモードを使用してMCPクライアントにTiDB MCPサーバーを設定するには、以下の手順を実行してください。

1. `pytidb[mcp]` v0.0.15以降を使用していることを確認してください。

2. TiDB Cloudコンソールで、[**My TiDB**](https://tidbcloud.com/tidbs)ページに移動し、対象の{{{ .starter }}}インスタンスの名前をクリックして概要ページに移動します。

3. 接続パラメーターを取得するには、右上隅の**Connect**をクリックしてください。

4. Bashまたはzshで、既存の `TIDB_DATABASE_URL` をクリアして、サーバーが個別の接続パラメーターを使用するようにします。`{host}` は **Connect** ダイアログの完全なホスト名に、`{prefix}` はユーザー名プレフィックスに、`test` はデータベース名に置き換えてください。プロンプトが表示されたらTiDBパスワードを入力します。

    ```bash
    unset TIDB_DATABASE_URL
    export TIDB_HOST='{host}'
    export TIDB_PORT=4000
    export TIDB_USERNAME='{prefix}.root'
    export TIDB_DATABASE='test'
    printf 'TiDB password: '
    IFS= read -r -s TIDB_PASSWORD
    printf '\n'
    export TIDB_PASSWORD
    ```

5. 同じシェルセッションで、`--transport streamable-http`オプションを指定してTiDB MCPサーバーを起動します。

    ```bash
    uvx --from "pytidb[mcp]==0.0.15" tidb-mcp-server --transport streamable-http --host 127.0.0.1 --port 8000
    ```

    デフォルトのstreamable HTTPエンドポイントは `http://127.0.0.1:8000/mcp` です。

6. `TiDB` MCPサーバー構成を、AIアプリケーション設定ファイルの`mcpServers`セクションに追加します。

    ```json
    {
      "mcpServers": {
        "TiDB": {
          "url": "http://127.0.0.1:8000/mcp"
        }
      }
    }
    ```

## サポートされている操作（ツール） {#supported-actions-tools}

TiDB MCPサーバーは、MCPクライアントに以下の操作（ツール）を提供します。これらのツールを使用すると、自然言語による指示でTiDBプロジェクトやデータベースを操作できます。

**データベース管理**

- `show_databases` - {{{ .starter }}}インスタンス内のすべてのデータベースを表示します

    - `username` : データベースユーザー名（文字列、オプション）
    - `password` : データベースパスワード（文字列、オプション）

- `switch_database` - 特定のデータベースに切り替える

    - `db_name` : 切り替え先のデータベース名（文字列、必須）
    - `username` : データベースユーザー名（文字列、オプション）
    - `password` : データベースパスワード（文字列、オプション）

    CLIはstreamable HTTPをステートレスモードで実行します。各リクエストは個別のデータベース接続を使用するため、`switch_database` の呼び出しはそのリクエストにのみ影響します。別のデータベース内のテーブルにアクセスするには、SQL文でテーブル名を `<db_name>.<table_name>` として修飾してください。後続のリクエストのデフォルトデータベースを変更するには、streamable HTTPのセットアップで示したように、サーバーを起動する前に `TIDB_DATABASE` を設定してください。

- `show_tables` - 現在のデータベース内のすべてのテーブルを表示します

**SQLクエリと実行**

- `db_query` - 読み取り専用のSQLクエリを実行します

    - `sql_stmt` : SQLクエリステートメント（文字列、必須）

- `db_execute` - SQL文（DMLまたはDDL）を実行します

    - `sql_stmts` : 単一のSQL文、またはSQL文の配列（文字列または配列、必須）

**ユーザー管理**

- `db_create_user` - 新しいデータベースユーザーを作成します

    - `username` : 新規ユーザーの名前（文字列、必須）
    - `password` : 新規ユーザーのパスワード（文字列、必須）

- `db_remove_user` - 既存のデータベースユーザーを削除します

    - `username` : 削除するユーザーの名前（文字列、必須）
