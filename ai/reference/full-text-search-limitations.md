---
title: Full-Text Search Limitations
summary: TiDB における全文検索の制限事項について、インデックス定義、フィルタープッシュダウン、クエリ動作、DML、DDL、可観測性の観点から説明します。
---

# 全文検索の制限事項 {#full-text-search-limitations}

このドキュメントでは、TiDB における全文検索の既知の制限事項について説明します。

> **Note:**
>
> 現在、全文検索はパブリックプレビュー段階であり、**{{{ .starter }}} でのみ利用可能**です。

## インデックスの制限事項 {#index-limitations}

- 1 つの全文インデックス定義では、構文糖衣モード `(col) WITH PARSER parser_name` と、カラムプロパティモード `col WITH (...)` は相互排他的です。同じインデックス定義内で両方のモードを混在させると、エラーが返されます。
- 1 つのカラムでは、同じ種類の parser は 1 回しか指定できません。1 つのカラムに対して、同じ種類の parser を異なるパラメータで複数定義することはできません。
- 構文糖衣モードは filter column をサポートしません。filter column を定義するには、カラムプロパティモードを使用してください。
- 1 つのカラムで複数の parser 属性が宣言されている場合、クエリは `WITH PARSER` で指定された parser を使用します。この句がない場合は、インデックス定義内の最初の parser 属性が使用されます。別の parser を想定したクエリであっても、それを明示的に指定しなければ、実際に選択された parser の結果が返され、警告は表示されません。詳細は [スコア付きカラムのパーサーを選択する](/ai/reference/full-text-search-functions-tidb.md#select-a-parser-for-a-scored-column) を参照してください。
- TiFlash レプリカとその上の全文インデックスは非同期に構築されます。`CREATE TABLE` または `ALTER TABLE` が成功しても、そのインデックスがクエリ可能であることを意味しません。インデックスの準備が完了する前に実行したクエリは、エラーではなく 0 行を返します。結果を信頼する前に、レプリカが利用可能であることを確認し、確実に一致することが分かっているクエリを実行してください。

    ```sql
    SELECT TABLE_NAME, REPLICA_COUNT, AVAILABLE
    FROM INFORMATION_SCHEMA.TIFLASH_REPLICA
    WHERE TABLE_SCHEMA = 'your_database' AND TABLE_NAME = 'your_table';

    SELECT COUNT(*) FROM your_table WHERE FTS_MATCH_WORD('known_term', content_text);
    ```

    `AVAILABLE = 0` は、レプリカがまだ構築中であることを意味します。クエリが 0 行を返した場合は、データ欠損と判断する前に、[クエリの制限事項](#query-limitations) に記載された原因を除外してください。

## フィルタープッシュダウンの制限事項 {#filter-pushdown-limitations}

- `exact` 属性は、インデックススキャンにおける等価一致（`=` および `IN`）をサポートします。`exact` カラムに対する範囲述語（`<`、`>`、`BETWEEN` など）はインデックススキャンにプッシュダウンされません。これらは行ルックアップ後に残余述語として評価されるため、クエリ結果の正しさは保たれますが、フィルタリングはインデックス外で行われます。
- `exact` カラムに対する `LIKE` 条件はインデックススキャンにプッシュダウンされず、残余述語として評価されます。`LIKE` の前方一致がプッシュダウンされるのは、`path_hierarchy` 属性を持つカラムのみです。
- `path_hierarchy` カラムでは、プッシュダウンされるプレフィックスは区切り文字の境界に一致している必要があります。たとえば、デフォルトの区切り文字 `/` を使用している場合、`path LIKE '/src/%'` はプッシュダウンされますが、`path LIKE '/src/par%'` はプッシュダウンされません。これは、プレフィックスがディレクトリ名の途中で終わっているためです。このような条件は、行ルックアップ後に残余述語として評価されます。
- 選択されたインデックスのどの filter column にも一致しないフィルター条件は、行ルックアップ後に残余述語として評価されます。

## クエリの制限事項 {#query-limitations}

- `WHERE` 句では、複数の `FTS_MATCH_WORD()` 呼び出しを組み合わせる場合、使用できるのは `OR` のみです。トップレベルで `AND` と組み合わせると、呼び出しごとに異なる単語や異なるカラムを使っていても、`ERROR 1221 (HY000): Currently 'FTS_MATCH_WORD()' must be used alone` が返されます。AND または NOT の意味を表現するには、`INTERSECT` または `EXCEPT` を使用してください。詳細は [複数語クエリのセマンティクス](/ai/reference/full-text-search-functions-tidb.md#multi-word-query-semantics) を参照してください。

- `FTS_MATCH_WORD()` を使った `ORDER BY` には `LIMIT` 句が必要であり、さらに `WHERE` 句に単一の `FTS_MATCH_WORD()` 呼び出しが含まれている場合にのみサポートされます。

    ```sql
    -- Not supported: ORDER BY a match function without a LIMIT clause
    SELECT * FROM t
    WHERE FTS_MATCH_WORD('database', content_text)
    ORDER BY FTS_MATCH_WORD('database', content_text) DESC;

    -- Not supported: multiple match functions in WHERE, ordered by one of them
    SELECT * FROM t
    WHERE FTS_MATCH_WORD('database', content_text)
       OR FTS_MATCH_WORD('vector', content_text)
    ORDER BY FTS_MATCH_WORD('database', content_text) DESC
    LIMIT 10;
    ```

    1 つの文で完全な結果セットを順位付けしたい場合は、大きな `LIMIT` 値を指定してください。通常のカラムで並べ替える場合は、`LIMIT` は不要です。

- `FTS_MATCH_WORD()` は `GROUP BY` 句または `HAVING` 句には使用できません。
- `FTS_MATCH_WORD()` は、他の関数や式の中にネストできません。同じ句の中でそのスコアを比較する、たとえば `WHERE FTS_MATCH_WORD('database', content_text) > 0.5` のような書き方をすると、`ERROR 1221 (HY000): Currently 'FTS_MATCH_WORD()' must be used alone` が返されます。スコアでフィルタリングするには、派生テーブルでスコアを計算し、外側のクエリでフィルタリングしてください。

    ```sql
    SELECT * FROM (
        SELECT id, FTS_MATCH_WORD('database', content_text) AS score
        FROM t
        WHERE FTS_MATCH_WORD('database', content_text)
        ORDER BY score DESC
        LIMIT 100
    ) s
    WHERE s.score > 0.5;
    ```

- `FTS_MATCH_WORD()` が `SELECT` リストに現れる場合、`WHERE` 句には同じ呼び出し（`WITH PARSER` 句がある場合はそれも含む）が含まれている必要があります。また、`ORDER BY` ではその呼び出しを繰り返すか、そのエイリアスを参照する必要があります。

    ```sql
    SELECT id, FTS_MATCH_WORD('database', content_text) AS score
    FROM t
    WHERE FTS_MATCH_WORD('database', content_text)
    ORDER BY score DESC
    LIMIT 10;
    ```

    そうでない場合、TiDB は `ERROR 1221 (HY000): 'FTS_MATCH_WORD()' in SELECT requires a matching 'FTS_MATCH_WORD()' in WHERE.` を返します。

- `WHERE` 句で `FTS_MATCH_WORD()` に直接 `NOT` を適用すると、`ERROR 1221 (HY000): scored pure-negative FTS match expression is not supported` が返されます。一致する行を除外するには、`EXCEPT` を使用するか、正の条件と並べて `OR` 分岐の中に `NOT` を置いてください。
- parser 属性を持たない filter-only column に対して `FTS_MATCH_WORD()` を呼び出すと、`ERROR 1221 (HY000): FTS_MATCH_WORD does not support fields using the EXACT parser; use = or IN predicates instead` が返されます。filter column では `=` および `IN` 述語を使用します。このようなカラムに対する `WITH PARSER` 句も、同じ理由で拒否されます。
- `FTS_MATCH_WORD()` 内の `WITH PARSER` 句には、parser 名のみを指定できます。`WITH PARSER ngram(min_gram=5)` のようなパラメータは受け付けられません。これは、gram サイズがインデックス定義に属するためです。カラムに存在しない parser を指定すると、別の parser にフォールバックするのではなく、エラーが返されます。
- 複数カラムの `FTS_MATCH_WORD()` 呼び出しでは、スコア対象カラムに指定された parser はすべて、1 つの全文インデックス内に存在している必要があります。それを満たす単一のインデックスがない場合、TiDB はカラムごとに 1 つずつインデックスをスキャンしてインデックス外でスコアをマージするのではなく、エラーを返します。
- NGRAM インデックスの `min_gram` より短いクエリ語は、インデックスにそれより短いトークンが存在しないため、どの行にも一致しません。`%` のようなワイルドカードは `FTS_MATCH_WORD()` 内では特別な意味を持ちません。このようなクエリは、エラーではなく 0 行を返します。
- `EXCEPT ALL` と `INTERSECT ALL` はサポートされていません。重複行を除去する `EXCEPT` と `INTERSECT` を使用してください。

    ```
    ERROR 1105 (HY000): TiDB do not support except all
    ```

- デフォルトの `mysql` クライアントは、`USE_INDEX` などのオプティマイザヒントを取り除くため、クエリが使用するインデックス、ひいては parser が暗黙に変わることがあります。ヒント付きの全文検索クエリをテストする場合は、`-c` または `--comments` を付けてクライアントを実行し、`SHOW WARNINGS` または `EXPLAIN` の出力を確認して、ヒントが有効になっていることを確認してください。`WITH PARSER` 句は関数引数リストの一部であるため、取り除かれません。

- すべてのクエリトークンが連続して、かつ指定した順序で現れる必要がある厳密なフレーズ一致は、まだサポートされていません。
- 全文検索でサポートされるのは `INNER JOIN` のみです。外部結合（`LEFT`、`RIGHT`、`FULL`）および、暗黙の `CROSS JOIN` を形成するカンマ区切りのテーブルリストは、まだサポートされていません。
- 複合文（`UNION`、`UNION ALL`、`EXCEPT`、`INTERSECT`）では、各分岐がそれぞれ独立して全文インデックスに一致します。分岐間で単一のインデックススキャンを共有することはなく、外側の `ORDER BY` と `LIMIT` も全文スキャンにはプッシュダウンされません。
- `FTS_MATCH_WORD()` を使用するクエリは、問い合わせ対象のカラムをカバーする全文インデックスに一致している必要があります。そのようなインデックスが存在しない場合、または `IGNORE_INDEX` によってそれらがすべて除外されている場合、TiDB はテーブルスキャンにフォールバックせず、エラーを返します。

    ```
    ERROR 1221 (HY000): full text search can only be used with a matching current TiFlash full-text index path
    ```

    `USE_INDEX` ヒントで、クエリで使用されるカラムをカバーしていないインデックスを指定した場合、TiDB はエラー内でそのインデックス名とカラム名を報告します。例: `ERROR 1221 (HY000): full-text search index idx_fts_ng does not cover column test.docs.ext`.

## 可観測性の制限事項 {#observability-limitations}

- このバージョンでは、全文インデックスは使用状況やサイズの統計情報を報告しません。TiDB は `INFORMATION_SCHEMA.TIDB_INDEX_USAGE` に全文インデックスアクセスを記録せず、全文検索用の統計テーブルも提供せず、全文検索クエリ時間のメトリクスも公開しません。クエリを調査するには、`EXPLAIN` と slow query log を併用してください。

## DML の制限事項 {#dml-limitations}

- 全文検索はクエリ文でサポートされています。全文検索に一致する行を変更するには、まず ID を取得し、その後そのリストを使って DML 文を実行してください。

    ```sql
    -- Step 1. Retrieve the matching IDs
    SELECT id FROM t WHERE FTS_MATCH_WORD('obsolete', content_text);

    -- Step 2. Run the DML statement with the IDs from the previous result
    DELETE FROM t WHERE id IN (5, 8, 11);
    ```

## DDL の制限事項 {#ddl-limitations}

[全文検索インデックス](/ai/reference/full-text-search-index.md) の [DDL の制限](/ai/reference/full-text-search-index.md#ddl-restrictions) を参照してください。

## フィードバック {#feedback}

皆様からのフィードバックを歓迎しており、いつでもサポートします。

- [Discord](https://discord.gg/DQZ2dy3cuc?utm_source=doc) または [Slack](https://slack.tidb.io/invite?team=tidb-community&channel=everyone&ref=pingcap-docs) でコミュニティに質問する
- [TiDB Cloud のサポートチケットを送信する](https://tidb.support.pingcap.com/servicedesk/customer/portals)