---
title: Full-Text Search with SQL
summary: 全文検索では、正確なキーワードに基づいて文書を検索できます。検索拡張生成（RAG）シナリオでは、全文検索とベクトル検索を組み合わせて使用することで、検索精度を向上させることができます。
aliases: ['/ja/tidb/stable/vector-search-full-text-search-sql/','/ja/tidbcloud/vector-search-full-text-search-sql/']
---

# SQLによる全文検索 {#full-text-search-with-sql}

意味的な類似性に焦点を当てる[ベクトル検索](/ai/guides/vector-search-overview.md)とは異なり、全文検索では正確なキーワードに基づいて文書を取得できます。検索拡張生成（RAG）シナリオでは、全文検索とベクトル検索を組み合わせて使用することで、検索品質を向上させることができます。

TiDBの全文検索機能は、以下の機能を提供します。

- **テキストデータを直接クエリする**：埋め込み処理を行わずに、任意の文字列列を直接検索できます。

- **多言語対応**：高品質な検索のために言語を指定する必要はありません。TiDBのテキストアナライザーは、同一テーブル内に複数の言語で記述された文書が混在する場合でも対応し、各文書に最適なアナライザーを自動的に選択します。

- **関連性順に並べる**: 広く採用されている[BM25ランキング](https://en.wikipedia.org/wiki/Okapi_BM25)アルゴリズムを使用して、検索結果を関連性順に並べ替えることができます。

- **複数カラム検索**: 1 つのフルテキストインデックスに複数のスコア付きカラムを定義し、単一のクエリでそれらをまたいで検索できます。BM25 スコアはインデックスレベルで融合されます。

- **フィルタープッシュダウン**: フルテキストインデックスにフィルターカラム（テナント ID、ステータス、ファイルパスなど）を追加できます。これらのカラムに対するフィルター条件は、テーブル行にアクセスせずにインデックススキャン中に評価されます。

- **部分文字列マッチング**: NGRAM パーサーを使用すると、クエリはプレフィックスや部分文字列に一致できます。たとえば、`panic` を検索したときに `panic_handler` に一致させることができます。

- **SQL ネイティブ**: 別個の検索エンジンを維持することなく、通常の SQL 文の中で全文検索をフィルター条件、集計、内部結合、サブクエリと組み合わせることができます。

> **Tip:**
>
> - Python の使い方については、 [Pythonによる全文検索](/ai/guides/vector-search-full-text-search-python.md)をご覧ください。
> - AI アプリで全文検索とベクトル検索を併用するには、 [ハイブリッド検索](/ai/guides/vector-search-hybrid-search.md)を参照してください。

## さあ始めましょう {#get-started}

現在、全文検索はパブリックプレビューであり、{{{ .starter }}}でのみ利用できます。

全文検索を使用する前に、 {{{ .starter }}}インスタンスが作成されていることを確認してください。お持ちでない場合は、 [{{{ .starter }}}インスタンスを作成する](/develop/dev-guide-build-cluster-in-cloud.md)に従って作成してください。

全文検索を実行するには、以下の手順に従ってください。

1. [**フルテキストインデックスを作成する**](#create-a-full-text-index): フルテキストインデックスを持つテーブルを作成するか、既存のテーブルにフルテキストインデックスを追加します。

2. [**テキストデータを挿入する**](#insert-text-data): テーブルにテキストデータを挿入します。

3. [**全文検索を実行する**](#perform-a-full-text-search): テキストクエリと全文検索関数を使用して全文検索を実行します。

### フルテキストインデックスを作成する {#create-a-full-text-index}

全文検索を実行するには、効率的な検索とランキングに必要なデータ構造を提供するフルテキストインデックスが必要です。フルテキストインデックスは、新規テーブルに作成することも、既存のテーブルに追加することもできます。

フルテキストインデックス付きのテーブルを作成します。

```sql
CREATE TABLE stock_items(
    id INT,
    title TEXT,
    FULLTEXT INDEX (title) WITH PARSER MULTILINGUAL
);
```

または、既存のテーブルにフルテキストインデックスを追加します。

```sql
CREATE TABLE stock_items(
    id INT,
    title TEXT
);

-- You might insert some data here.
-- The full-text index can be created even if data is already in the table.

-- ADD_COLUMNAR_REPLICA_ON_DEMAND is optional. If you omit it,
-- make sure that a TiFlash replica is already created for the table.
ALTER TABLE stock_items ADD FULLTEXT INDEX (title) WITH PARSER MULTILINGUAL ADD_COLUMNAR_REPLICA_ON_DEMAND;
```

`WITH PARSER <PARSER_NAME>`句では、以下のパーサーが受け入れられます。

- `STANDARD` : 高速で、英語コンテンツに対応し、スペースと句読点によって単語を分割します。インデックス作成と検索では、すべてのテキストが小文字化されます（大文字と小文字を区別しないマッチング）。

- `MULTILINGUAL` : 英語、中国語、日本語、韓国語など、複数の言語をサポートしています。

- `NGRAM`: 文字レベルの n-gram を構築するため、クエリはプレフィックスや部分文字列に一致できます。パラメーターについては [NGRAM パーサー](/ai/reference/full-text-search-index.md#the-ngram-parser) を参照してください。

#### インデックス名を指定する {#specify-an-index-name}

`CREATE TABLE` 文と `ALTER TABLE` 文のどちらでも、`FULLTEXT INDEX` または `FULLTEXT KEY` の後にインデックス名を指定できます。

```sql
-- Specifying a name in CREATE TABLE
CREATE TABLE users (
    id INT,
    name TEXT,
    FULLTEXT INDEX ft_name (name) WITH PARSER STANDARD
);

-- Specifying a name in ALTER TABLE
ALTER TABLE users ADD FULLTEXT INDEX ft_name (name) WITH PARSER STANDARD;

-- Using standalone CREATE FULLTEXT INDEX (an index name is required)
CREATE FULLTEXT INDEX ft_name ON users (name) WITH PARSER STANDARD;
```

#### 複数カラムのフルテキストインデックスを作成する {#create-a-multi-column-full-text-index}

フルテキストインデックスには複数のスコア付きカラムを含めることができます。1 つのクエリでそれらをまたいで検索すると、BM25 スコアがインデックスレベルで融合されるため、カラムごとに単一カラムのインデックスを 1 つずつスキャンして `UNION ALL` で結果をマージする必要がなくなります。

```sql
ALTER TABLE articles ADD FULLTEXT INDEX ft_article (title, body) WITH PARSER MULTILINGUAL;

SELECT * FROM articles
    WHERE fts_match_word('database', title, body)
    ORDER BY fts_match_word('database', title, body) DESC LIMIT 10;
```

1 回の呼び出し内のカラムは OR セマンティクスで結合されます。つまり、いずれかのカラムがクエリに一致すれば、そのドキュメントは一致と見なされます。AND セマンティクスとその他の詳細については、[複数カラム検索](/ai/reference/full-text-search-functions-tidb.md#multi-column-search)を参照してください。

### テキストデータを挿入する {#insert-text-data}

フルテキストインデックスを持つテーブルにデータを挿入する方法は、他のテーブルにデータを挿入する方法と全く同じです。

例えば、以下のSQL文を実行することで、複数の言語でデータを挿入できます。TiDBの多言語パーサーがテキストを自動的に処理します。

```sql
INSERT INTO stock_items VALUES (1, "イヤホン bluetooth ワイヤレスイヤホン ");
INSERT INTO stock_items VALUES (2, "完全ワイヤレスイヤホン/ウルトラノイズキャンセリング 2.0 ");
INSERT INTO stock_items VALUES (3, "ワイヤレス ヘッドホン Bluetooth 5.3 65時間再生 ヘッドホン 40mm HD ");
INSERT INTO stock_items VALUES (4, "楽器用 オンイヤーヘッドホン 密閉型【国内正規品】");
INSERT INTO stock_items VALUES (5, "ワイヤレスイヤホン ハイブリッドANC搭載 40dBまでアクティブノイズキャンセル");
INSERT INTO stock_items VALUES (6, "Lightweight Bluetooth Earbuds with 48 Hours Playtime");
INSERT INTO stock_items VALUES (7, "True Wireless Noise Cancelling Earbuds - Compatible with Apple & Android, Built-in Microphone");
INSERT INTO stock_items VALUES (8, "In-Ear Earbud Headphones with Mic, Black");
INSERT INTO stock_items VALUES (9, "Wired Headphones, HD Bass Driven Audio, Lightweight Aluminum Wired in Ear Earbud Headphones");
INSERT INTO stock_items VALUES (10, "LED Light Bar, Music Sync RGB Light Bar, USB Ambient Lamp");
INSERT INTO stock_items VALUES (11, "无线消噪耳机-黑色 手势触控蓝牙降噪 主动降噪头戴式耳机（智能降噪 长久续航）");
INSERT INTO stock_items VALUES (12, "专业版USB7.1声道游戏耳机电竞耳麦头戴式电脑网课办公麦克风带线控");
INSERT INTO stock_items VALUES (13, "投影仪家用智能投影机便携卧室手机投影");
INSERT INTO stock_items VALUES (14, "无线蓝牙耳机超长续航42小时快速充电 流光金属耳机");
INSERT INTO stock_items VALUES (15, "皎月银 国家补贴 心率血氧监测 蓝牙通话 智能手表 男女表");
```

### 全文検索を実行する {#perform-a-full-text-search}

全文検索を実行するには、 `FTS_MATCH_WORD()`関数を使用できます。

**例：最も関連性の高い10件の文書を検索する**

```sql
SELECT * FROM stock_items
    WHERE fts_match_word("bluetoothイヤホン", title)
    ORDER BY fts_match_word("bluetoothイヤホン", title)
    DESC LIMIT 10;

-- Results are ordered by relevance, with the most relevant documents first.

+------+-----------------------------------------------------------------------------------------------------------+
| id   | title                                                                                                     |
+------+-----------------------------------------------------------------------------------------------------------+
|    1 | イヤホン bluetooth ワイヤレスイヤホン                                                                         |
|    6 | Lightweight Bluetooth Earbuds with 48 Hours Playtime                                                      |
|    2 | 完全ワイヤレスイヤホン/ウルトラノイズキャンセリング 2.0                                                           |
|    3 | ワイヤレス ヘッドホン Bluetooth 5.3 65時間再生 ヘッドホン 40mm HD                                               |
|    5 | ワイヤレスイヤホン ハイブリッドANC搭載 40dBまでアクティブノイズキャンセル                                            |
+------+-----------------------------------------------------------------------------------------------------------+

-- Try searching in another language:
SELECT * FROM stock_items
    WHERE fts_match_word("蓝牙耳机", title)
    ORDER BY fts_match_word("蓝牙耳机", title)
    DESC LIMIT 10;

-- Results are ordered by relevance, with the most relevant documents first.

+------+---------------------------------------------------------------------------------------------------------------+
| id   | title                                                                                                         |
+------+---------------------------------------------------------------------------------------------------------------+
|   14 | 无线蓝牙耳机超长续航42小时快速充电 流光金属耳机                                                                      |
|   11 | 无线消噪耳机-黑色 手势触控蓝牙降噪 主动降噪头戴式耳机（智能降噪 长久续航）                                                |
|   15 | 皎月银 国家补贴 心率血氧监测 蓝牙通话 智能手表 男女表                                                                 |
+------+---------------------------------------------------------------------------------------------------------------+
```

> **Note:**
>
> `fts_match_word()` で結果を並べ替える場合、ステートメントには `LIMIT` 句を含める必要があります。完全なランキングを返すには、大きな `LIMIT` 値を指定してください。詳細は [クエリの制限事項](/ai/reference/full-text-search-limitations.md#query-limitations) を参照してください。

**例：ユーザーのクエリに一致するドキュメントの数をカウントする**

```sql
SELECT COUNT(*) FROM stock_items
    WHERE fts_match_word("bluetoothイヤホン", title);

+----------+
| COUNT(*) |
+----------+
|        5 |
+----------+
```

#### 複数語検索: トークン化とクエリのセマンティクス {#multi-word-search-tokenization-and-query-semantics}

`fts_match_word()` を使用すると、クエリ文字列はパーサーのルールに従ってトークン化され、各トークンが独立して照合されます。

STANDARD パーサーは、スペースと句読点を区切り文字として文字列を単語にトークン化します。MULTILINGUAL パーサーは、言語固有の分割ルールに従って文字列をトークン化します。

```sql
-- This query is tokenized into two tokens: "Alice" and "Smith"
SELECT * FROM users WHERE fts_match_word('Alice Smith', name);
```

`fts_match_word()` は **OR** セマンティクスを使用します。つまり、いずれかのトークンを含むドキュメントが一致し、一致するトークンが多いほど関連性スコアが高くなります。

```sql
-- The query below returns all rows where the name column contains
-- "Alice" or "Smith" or both
SELECT * FROM users WHERE fts_match_word('Alice Smith', name);
```

よくある誤解として、`fts_match_word('Alice X', name)` が `"Alice X"` を完全一致のための単一の実体として扱うというものがあります。実際には、これは `Alice` と `X` にトークン化され、OR セマンティクスが使用されます。`X` は非常に短いクエリ語であるため、無関係な多くのドキュメントに一致する可能性があります。非常に短いクエリ語や単一文字の使用は避けてください。

> **Note:**
>
> TiDB 全文検索は、すべてのクエリトークンが連続して指定された順序で出現する必要がある完全なフレーズ一致をサポートしていません。

#### プレフィックスと部分文字列検索 {#prefix-and-substring-search}

プレフィックスまたは部分文字列に一致させるには、`NGRAM` パーサーを使用したフルテキストインデックスを使用します。`/src/` のようなパスプレフィックスに一致させるには、`path_hierarchy` 属性を持つフィルターカラムを使用します。[フィルタープッシュダウン](#filter-pushdown) を参照してください。

`STANDARD` パーサーと `MULTILINGUAL` パーサーは完全なトークンにのみ一致します。コード検索のような部分一致のシナリオでは、プレフィックスと部分文字列に一致させるために、`NGRAM` パーサーを使用したフルテキストインデックスを作成してください。

```sql
ALTER TABLE code_files ADD FULLTEXT INDEX idx_fts_ngram (content_text)
    WITH PARSER NGRAM(min_gram=3, max_gram=3);

-- Matches HandleRequest, RequestHandler, and handle_error
SELECT /*+ USE_INDEX(code_files, idx_fts_ngram) */ *
FROM code_files
    WHERE fts_match_word('handle', content_text)
    ORDER BY fts_match_word('handle', content_text) DESC LIMIT 10;
```

テーブルは複数のフルテキストインデックスを持つことができ、同じカラムが異なるパーサーで複数のインデックスに含まれることもできます。特定のパーサーでカラムを検索するには、クエリ内でそのカラムの後に `WITH PARSER parser_name` 句を付けます。あるいは、各パーサーがそれぞれ独自のインデックスを持つ場合は、`USE_INDEX` ヒントでインデックスを選択します。これは、ヒントで指定されたインデックスがパーサーを決定し、したがって結果セットも決定するためです。どちらも指定しない場合、オプティマイザーは自動的にインデックスを選択し、パーサーの比較は行いません。パラメーターとクエリセマンティクスについては、[NGRAM パーサー](/ai/reference/full-text-search-index.md#the-ngram-parser)、[スコア付きカラムのパーサーを選択する](/ai/reference/full-text-search-functions-tidb.md#select-a-parser-for-a-scored-column)、および [クエリ時にフルテキストインデックスを選択する](/ai/reference/full-text-search-functions-tidb.md#choose-a-full-text-index-at-query-time) を参照してください。

#### フィルタープッシュダウン {#filter-pushdown}

スコア付きカラムに加えて、フルテキストインデックスにはフィルターカラムを含めることができます。これらのカラムに対するフィルター条件はインデックススキャン中に評価されるため、グローバル Top-K の後でフィルタリングするのではなく、正しいスコープ付き Top-K の結果を取得できます。フィルターカラムは、カラムプロパティ構文で定義します。

```sql
ALTER TABLE files ADD FULLTEXT INDEX idx_fts (
    content_text WITH (multilingual),
    path         WITH (exact, path_hierarchy),
    ext          WITH (exact)
);

SELECT * FROM files
    WHERE fts_match_word('database', content_text)
      AND path LIKE '/src/%'
      AND ext IN ('go', 'rs')
    ORDER BY fts_match_word('database', content_text) DESC LIMIT 10;
```

- `exact` 属性は、インデックススキャン中の `=` および `IN` マッチングをサポートします。テナント ID、ステータス、タグ、その他の低カーディナリティのカラムに適しています。
- `path_hierarchy` 属性は、`path LIKE '/src/%'` のような階層プレフィックスマッチングをサポートします。このとき、プレフィックスは `/` 区切り境界に揃っている必要があります。

属性の完全なリファレンス、構文ルール、およびプッシュダウンの制限については、[全文検索インデックス](/ai/reference/full-text-search-index.md) と [フィルタープッシュダウンの制限事項](/ai/reference/full-text-search-limitations.md#filter-pushdown-limitations) を参照してください。

#### 繰り返し語が関連性スコアに与える影響 {#effect-of-repeated-terms-on-relevance-scores}

`fts_match_word()` が返す関連性スコアは、**BM25** アルゴリズムに基づいています。クエリ文字列に繰り返し語が含まれる場合、その語の単語頻度はスコアリングで 2 倍になります。

```sql
-- "Alice" appears twice; in BM25 scoring, Alice's term frequency is 2
SELECT * FROM users WHERE fts_match_word('Alice alice bob', name);
```

この例では、`Alice` に一致するドキュメントは、`bob` と比べて 2 倍の重みが与えられます。これは、単語頻度 (TF) に基づいて関連性を評価する BM25 アルゴリズムの想定どおりの動作です。

#### 関連性スコアリングアルゴリズム {#relevance-scoring-algorithm}

TiDB 全文検索では、関連性スコアの計算に **BM25Tantivy** アルゴリズムを使用します。このアルゴリズムは、パフォーマンス向上のために Count-Min Sketch を使用して文書頻度 (DF) を近似する、古典的な BM25 (Okapi BM25) アルゴリズムの変種です。

**BM25の式（標準形）：**

```
score(D, Q) = sum_{t in Q} IDF(t) * TF(t, D) * (k1 + 1) / (TF(t, D) + k1 * (1 - b + b * |D| / avgdl))
```

ここで：

- `t`: クエリ語
- `Q`: クエリ文字列（トークン化後のすべてのトークン）
- `D`: 評価対象のドキュメント
- `TF(t, D)`: ドキュメント内の `t` の単語頻度
- `IDF(t)`: 逆文書頻度。語の希少性を測定します
- `|D|`: ドキュメント長
- `avgdl`: すべてのドキュメントにおける平均ドキュメント長
- `k1`, `b`: BM25 のチューニングパラメーター

TiDB の実装では、情報検索における BM25 の標準デフォルト値である `k1 = 1.2` と `b = 0.75` の固定値を使用します。

返されるスコアは非負の浮動小数点数です。値が高いほど、クエリとの関連性が高いことを示します。スコアは異なるデータセット間で直接比較できません。

## フルテキストインデックスを管理する {#manage-full-text-indexes}

フルテキストインデックスを作成する際、インデックス名の指定は任意です。指定しない場合、TiDB はデフォルトで最初にインデックス化されたカラム名をインデックス名として使用します。

```sql
-- Without specifying an index name, TiDB uses the first indexed column name ("title") as the index name
ALTER TABLE stock_items ADD FULLTEXT INDEX (title) WITH PARSER MULTILINGUAL;

-- Specifying an index name
ALTER TABLE stock_items ADD FULLTEXT INDEX ft_title (title) WITH PARSER MULTILINGUAL;
```

### 既存のインデックス名を表示する {#view-existing-index-names}

```sql
-- The Key_name column shows the index name
SHOW INDEX FROM stock_items;

-- Or query INFORMATION_SCHEMA
SELECT INDEX_NAME, COLUMN_NAME, INDEX_TYPE
FROM INFORMATION_SCHEMA.STATISTICS
WHERE TABLE_SCHEMA = 'your_database' AND TABLE_NAME = 'stock_items';
```

### フルテキストインデックスを削除する {#drop-a-full-text-index}

```sql
-- Use SHOW INDEX to confirm the index name first
ALTER TABLE stock_items DROP INDEX title;
```

## 高度な例：検索結果を他のテーブルと結合する {#advanced-example-join-search-results-with-other-tables}

全文検索は、結合やサブクエリなどの他のSQL機能と組み合わせることができます。

`users`テーブルと`tickets`テーブルがあり、著者の名前を全文検索して、著者が作成したチケットを見つけたいとします。

```sql
CREATE TABLE users(
    id INT,
    name TEXT,
    FULLTEXT INDEX (name) WITH PARSER STANDARD
);

INSERT INTO users VALUES (1, "Alice Smith");
INSERT INTO users VALUES (2, "Bob Johnson");

CREATE TABLE tickets(
    id INT,
    title TEXT,
    author_id INT
);

INSERT INTO tickets VALUES (1, "Ticket 1", 1);
INSERT INTO tickets VALUES (2, "Ticket 2", 1);
INSERT INTO tickets VALUES (3, "Ticket 3", 2);
```

サブクエリを使用して作成者名に基づいて一致するユーザーIDを検索し、これらのIDを外部クエリで使用して関連するチケット情報を取得および結合できます。

```sql
SELECT t.title AS TICKET_TITLE, u.id AS AUTHOR_ID, u.name AS AUTHOR_NAME FROM tickets t
INNER JOIN users u ON t.author_id = u.id
WHERE t.author_id IN
(
    SELECT id FROM users
    WHERE fts_match_word("Alice", name)
);

+--------------+-----------+-------------+
| TICKET_TITLE | AUTHOR_ID | AUTHOR_NAME |
+--------------+-----------+-------------+
| Ticket 1     |         1 | Alice Smith |
| Ticket 2     |         1 | Alice Smith |
+--------------+-----------+-------------+
```

## 関連項目 {#see-also}

- [ハイブリッド検索](/ai/guides/vector-search-hybrid-search.md)
- [全文検索インデックス](/ai/reference/full-text-search-index.md)
- [全文検索関数](/ai/reference/full-text-search-functions-tidb.md)
- [全文検索の制限事項](/ai/reference/full-text-search-limitations.md)

## フィードバックとヘルプ {#feedback-x26-help}

全文検索はまだ開発初期段階であり、利用できるリージョンが限られています。まだ利用できないリージョンで全文検索を試してみたい場合、またはご意見やご質問がある場合は、お気軽にお問い合わせください。

- [Discord](https://discord.gg/DQZ2dy3cuc?utm_source=doc) または [Slack](https://slack.tidb.io/invite?team=tidb-community&channel=everyone&ref=pingcap-docs)コミュニティに質問してください。
- [TiDB Cloudのサポートチケットを送信してください](https://tidb.support.pingcap.com/servicedesk/customer/portals)
