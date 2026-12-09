---
title: TiDB Full-Text Search Functions
summary: FTS_MATCH_WORD() 関数を使用したテキスト検索について、複数カラムのクエリ、パーサーの選択、使用するインデックスの選び方を含めて学びます。
---

# TiDB Full-Text Search Functions

このドキュメントでは、TiDB における全文検索用の `FTS_MATCH_WORD()` 関数について説明します。複数カラム検索、複数語クエリ、およびクエリの実行に使用するパーサーと全文インデックスの選択方法を含みます。

これらの関数が使用する全文インデックスの作成方法については、[全文検索インデックス](/ai/reference/full-text-search-index.md) を参照してください。

> **Note:**
>
> 現在、全文検索はパブリックプレビューであり、**{{{ .starter }}} でのみ利用可能**です。

## FTS_MATCH_WORD() {#fts-match-word}

`FTS_MATCH_WORD()` は、全文インデックスの 1 つ以上のスコア付きカラムに対してキーワード検索を実行し、BM25 関連度スコアを返します。

```
FTS_MATCH_WORD('query', col [WITH PARSER parser_name] [, col [WITH PARSER parser_name]...])
```

| パラメーター | 説明 |
| :-- | :-- |
| `query` | 検索テキストです。各スコア付きカラムは、そのカラムに選択されたパーサーでこれをトークン化します。 |
| `col [WITH PARSER parser_name]` | スコア付きカラムです。必要に応じて `WITH PARSER parser_name` を続けることで、そのカラムのトークナイザーを選択できます。このカラムは、全文インデックスのスコア付きカラムの 1 つである必要があります。 |

1 つのカラムを複数のパーサーで検索するには、インデックス定義でそのカラムに複数のパーサー属性を宣言し、クエリごとに `WITH PARSER` で 1 つを選択します。詳細は、[スコア付きカラムのパーサーを選択する](#select-a-parser-for-a-scored-column) を参照してください。

フィルターカラムに対するフィルター条件は、関数の外側に独立した `WHERE` 条件として記述します。

```sql
SELECT * FROM t
WHERE FTS_MATCH_WORD('database', content_text)
  AND path LIKE '/src/%'
  AND name = 'main.go'
ORDER BY FTS_MATCH_WORD('database', content_text) DESC
LIMIT 10;
```

`col [, col...]` 内のカラムがテーブルに存在しない場合、TiDB は `ERROR 1054 (42S22): Unknown column 'xxx' in 'fts_match_word'` を報告します。

## Multi-column search {#multi-column-search}

1 回の呼び出しで複数のスコア付きカラムを検索できます。カラムは **OR** セマンティクスで結合されます。つまり、`FTS_MATCH_WORD('query', col1, col2)` は `col1` がクエリに一致するか、`col2` がクエリに一致するドキュメントにマッチし、BM25 スコアはインデックスレベルで統合されます。

```sql
SELECT * FROM t
WHERE FTS_MATCH_WORD('database', content_text, description)
ORDER BY FTS_MATCH_WORD('database', content_text, description) DESC
LIMIT 10;
```

複数のカラムを同時に検索するには、1 回の呼び出しを使う必要があります。これは、1 つの `WHERE` 句内で複数回呼び出した場合、それらを `OR` でしか結合できないためです。すべてのカラムに一致することを要求するには（**AND** セマンティクス）、カラムごとに 1 回ずつ呼び出した結果の行集合を積集合で結合します。

```sql
SELECT id FROM t WHERE FTS_MATCH_WORD('database', content_text)
INTERSECT
SELECT id FROM t WHERE FTS_MATCH_WORD('database', description);
```

複数カラムクエリでは、各カラムはそのカラムに選択されたパーサーでトークン化され、BM25 スコアはインデックスレベルで統合されます。クエリでは、インデックスのスコア付きカラムの一部だけを使用することもできます。たとえば、あるインデックスが `content_text` と `description` を対象としている場合でも、`FTS_MATCH_WORD('query', content_text)` はそのインデックスを使用します。

## Multi-word query semantics {#multi-word-query-semantics}

クエリ文字列に複数の単語が含まれる場合、パーサーのルールに従ってトークン化され、各トークンは独立して照合されます。`FTS_MATCH_WORD()` はトークン間で **OR** セマンティクスを使用します。つまり、ドキュメントはいずれかのトークンを含んでいれば一致し、より多くのトークンに一致するほど関連度スコアが高くなります。

```sql
-- This query is tokenized into two tokens: "Alice" and "Smith".
-- It returns all rows where name contains "Alice" or "Smith" or both.
SELECT * FROM users WHERE FTS_MATCH_WORD('Alice Smith', name);
```

`OR` で結合された複数の呼び出しは、1 回のインデックススキャンにマージされます。

```sql
SELECT * FROM t
WHERE FTS_MATCH_WORD('database', content_text)
   OR FTS_MATCH_WORD('vector', content_text);
```

`WHERE` の最上位レベルで複数の呼び出しを `AND` で結合することはサポートされていません。2 つの呼び出しで異なる単語や異なるカラムを使用している場合でも、TiDB は次のエラーを報告します。

```
ERROR 1221 (HY000): Currently 'FTS_MATCH_WORD()' must be used alone. It cannot be placed inside any other function or expression as a parameter, or used multiple times.
```

複数の単語すべてに一致することを要求するには（**AND** セマンティクス）、または特定の単語に一致するドキュメントを除外するには（**NOT** セマンティクス）、複合文を使用します。

```sql
-- AND: both words match
SELECT id FROM t WHERE FTS_MATCH_WORD('database', content_text)
INTERSECT
SELECT id FROM t WHERE FTS_MATCH_WORD('vector', content_text);

-- NOT: matches the first word but not the second
SELECT id FROM t WHERE FTS_MATCH_WORD('database', content_text)
EXCEPT
SELECT id FROM t WHERE FTS_MATCH_WORD('obsolete', content_text);
```

出力にテーブルのカラムを含めたい場合は、複合文をサブクエリに入れます。

```sql
SELECT * FROM t
WHERE id IN (
    SELECT id FROM t WHERE FTS_MATCH_WORD('database', content_text)
    INTERSECT
    SELECT id FROM t WHERE FTS_MATCH_WORD('vector', content_text)
);
```

## Query semantics with the NGRAM parser {#query-semantics-with-the-ngram-parser}

一致したインデックスが `NGRAM` パーサーを使用している場合、`FTS_MATCH_WORD()` は部分文字列一致を実行します。クエリ文字列は、インデックスと同じ `min_gram` および `max_gram` 設定を使用して n-gram に分割され、n-gram はデフォルトで **AND** セマンティクスで結合されます。

たとえば、`min_gram=max_gram=3` の場合、`apple` の検索は `app` AND `ppl` AND `ple` の検索と同等です。すべての n-gram が同じドキュメント内で一致する必要があります。

```sql
SELECT /*+ USE_INDEX(t, idx_fts_ngram) */ *
FROM t
WHERE FTS_MATCH_WORD('handle', content_text);
-- Matches HandleRequest, RequestHandler, and handle_error
```

n-gram 間で OR セマンティクスを使用するには、複数の `FTS_MATCH_WORD()` 呼び出しを `OR` で結合します。

```sql
SELECT * FROM t
WHERE FTS_MATCH_WORD('app', content_text)
  OR FTS_MATCH_WORD('ppl', content_text);
```

## Relevance scoring {#relevance-scoring}

`FTS_MATCH_WORD()` は BM25 関連度スコアを返します。スコアは 0 以上の浮動小数点数です。値が高いほど関連度が高いことを示します。スコアは異なるデータセット間で直接比較することはできません。

クエリ文字列に同じ語が繰り返し含まれている場合、その語の term frequency はスコア計算で複数回カウントされます。たとえば、`FTS_MATCH_WORD('Alice alice bob', name)` では、`Alice` という語は `bob` の 2 倍の重みで寄与します。これは BM25 の期待される動作です。

完全なスコア計算式とパラメーターについては、[関連性スコアリングアルゴリズム](/ai/guides/vector-search-full-text-search-sql.md#relevance-scoring-algorithm) を参照してください。

## スコア付きカラムのパーサーを選択する {#select-a-parser-for-a-scored-column}

スコア付きカラムは、インデックス定義内で複数のパーサー属性を持つことができます。クエリでどのパーサーを使うかを選ぶには、`FTS_MATCH_WORD()` の中でそのカラムの後ろに `WITH PARSER parser_name` 句を指定します。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts (
    content_text WITH (multilingual, ngram(min_gram=3, max_gram=3))
);
```

```sql
-- 部分文字列マッチング: NGRAM パーサーは 'HandleRequest' 内の 'hand' にマッチする
SELECT * FROM t
WHERE FTS_MATCH_WORD('hand', content_text WITH PARSER ngram);

-- 完全なトークンマッチング: MULTILINGUAL パーサーは完全なトークンにのみマッチする
SELECT * FROM t
WHERE FTS_MATCH_WORD('database', content_text WITH PARSER multilingual);

-- この句がない場合、カラムはインデックス定義内の最初のパーサー属性を使用する
-- この例では MULTILINGUAL
SELECT * FROM t
WHERE FTS_MATCH_WORD('database', content_text);
```

この句は直前のカラムにのみ適用され、指定できるのはパーサー名だけです。`WITH PARSER ngram(min_gram=5)` のようなパラメータ付き指定は受け付けられません。これは、gram サイズがインデックス定義に属するためです。カラムに指定したパーサーの属性がない場合、TiDB は別のパーサーにフォールバックせずエラーを返します。これにより、意図していないトークナイザーによる結果が黙って返されることを防げます。

複数カラムを指定する呼び出しでは、各カラムがそれぞれ独自のパーサーを指定できます。また、すべてのスコア付きカラムのパーサーは、同じインデックスで満たせる必要があります。その組み合わせをカバーするインデックスがない場合、TiDB はカラムごとに 1 つずつインデックスをスキャンしてインデックス外でスコアをマージするのではなく、エラーを返します。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_multi (
    content_text WITH (multilingual, ngram(min_gram=3, max_gram=3)),
    description  WITH (multilingual, ngram(min_gram=3, max_gram=3)),
    path         WITH (exact, path_hierarchy)
);

-- 1 回のインデックススキャン: content_text は NGRAM、description は MULTILINGUAL を使用
SELECT * FROM t
WHERE FTS_MATCH_WORD('hand', content_text WITH PARSER ngram, description WITH PARSER multilingual)
  AND path LIKE '/src/%';
```

パーサーを指定していないカラムは、最終的に選ばれたインデックスの中で最初に互換性のあるパーサー属性を使用します。同じ呼び出し内の別のカラムで指定されたパーサーを引き継ぐことはありません。

この句はスコア付きカラムでのみ有効です。パーサー属性とフィルター属性は 1 つのカラム上で共存できないため、`exact` または `path_hierarchy` カラムに対する `WITH PARSER` はエラーになります。

別の方法として、フルテキストインデックスごとに 1 つのパーサーだけを持たせ、`USE_INDEX` ヒントでインデックスを選択することもできます。これは、パーサーごとに異なるパラメータや異なるフィルターカラムが必要な場合に便利です。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_ml (content_text) WITH PARSER MULTILINGUAL;
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_ngram (content_text)
    WITH PARSER NGRAM(min_gram=3, max_gram=3);
```

```sql
SELECT /*+ USE_INDEX(t, idx_fts_ngram) */ * FROM t
WHERE FTS_MATCH_WORD('hand', content_text);

SELECT /*+ USE_INDEX(t, idx_fts_ml) */ * FROM t
WHERE FTS_MATCH_WORD('database', content_text);
```

> **Note:**
>
> `WITH PARSER` と `USE_INDEX` は、実行計画だけでなく結果セットも変更します。どのドキュメントがマッチするかはトークナイザーが決めるためです。スコア付きカラムが複数のパーサーを提供している場合は、自動選択に頼るのではなく、`WITH PARSER` でパーサーを指定するか、`USE_INDEX` でインデックスを指定してください。詳細は [自動インデックス選択](#automatic-index-selection) を参照してください。

## クエリ時にフルテキストインデックスを選択する {#choose-a-full-text-index-at-query-time}

テーブルに複数のフルテキストインデックスがある場合、どのインデックスを使うかを制御できます。

### USE_INDEX: インデックスを明示的に指定する {#use-index-specify-an-index-explicitly}

```sql
-- NGRAM インデックスを使用（部分文字列マッチング）
SELECT /*+ USE_INDEX(t, idx_fts_ngram) */ *
FROM t WHERE FTS_MATCH_WORD('handle', content_text);

-- MULTILINGUAL インデックスを使用（完全なトークンマッチング）
SELECT /*+ USE_INDEX(t, idx_fts_ml) */ *
FROM t WHERE FTS_MATCH_WORD('database', content_text);
```

`USE_INDEX` のセマンティクス:

| シナリオ | 動作 |
| :-- | :-- |
| インデックスの違いがパーサーだけである | ヒントがインデックスを選択し、その結果パーサーも選択されるため、結果セットが変わります。インデックスを選ばずにパーサーだけを選びたい場合は、`WITH PARSER` を使用します。 |
| インデックスが同じパーサーを使用している | 純粋に実行経路の選択です。結果セットは変わりません。 |
| スコア付きカラムが、ヒントで指定したインデックスに存在しないパーサーを指定している | ヒントは無視され、オプティマイザはすべてのスコア付きカラムで指定されたパーサーを満たすインデックスを選択します。 |
| 一部のスコア付きカラムはパーサーを指定し、他は指定していない | 指定されたカラムは指定されたパーサーを使用します。未指定のカラムは、選択されたインデックスの中で最初に互換性のあるパーサー属性を使用します。 |
| 指定したインデックスが存在しない | ヒントは黙って無視され、オプティマイザが自動的にインデックスを選択します。 |
| 指定したインデックスが、クエリで使用するカラムをカバーしていない | TiDB はエラー内でインデックスとカラムを報告します。例: `ERROR 1221 (HY000): full-text search index idx_fts_ng does not cover column test.docs.ext`. |

### IGNORE_INDEX: インデックスを除外する {#ignore-index-exclude-an-index}

```sql
SELECT /*+ IGNORE_INDEX(t, idx_fts_ngram) */ *
FROM t WHERE FTS_MATCH_WORD('handle', content_text);
```

`IGNORE_INDEX` によってクエリに使用可能なすべてのフルテキストインデックスが除外された場合、TiDB はテーブルをスキャンするのではなくエラーを返します。

```
ERROR 1221 (HY000): full text search can only be used with a matching current TiFlash full-text index path
```

### 自動インデックス選択 {#automatic-index-selection}

ヒントがない場合、オプティマイザは次の優先順位でフルテキストインデックスを選択します。

| 優先順位 | ルール |
| :-- | :-- |
| 1 | カラムカバレッジ: クエリ内のカラムと最も多く重なるスコア付きカラムを持つインデックスを優先します。 |
| 2 | フィルターカラムのカバレッジ: `WHERE` 句内のより多くのフィルター条件に一致するインデックスを優先します。 |
| 3 | インデックスサイズ: スキャンコストを減らすため、より小さいインデックスを優先します。 |

これらの優先順位はパーサーを比較しないため、スコア付きカラムがどれもパーサーを指定していない場合にのみ適用されます。1 つのカラムが複数のパーサーを提供していて、クエリでそのどれも指定していない場合、選択されたインデックスが警告なしにマッチング動作を決定します。`WITH PARSER` でパーサーを指定するか、`USE_INDEX` でインデックスを指定してください。

`FTS_MATCH_WORD()` を使用するクエリは、常にフルテキストインデックス上で実行されます。問い合わせ対象のカラムをカバーするフルテキストインデックスがない場合、TiDB はテーブルスキャンや通常のインデックススキャンにフォールバックせず、エラーを返します。

## サポートされるクエリパターン {#supported-query-patterns}

- フィルター条件、集約、並べ替え、ページネーションを含む単一テーブルクエリ:

    ```sql
    SELECT category, COUNT(*) FROM t
    WHERE FTS_MATCH_WORD('query', content_text) GROUP BY category;

    SELECT * FROM t WHERE FTS_MATCH_WORD('query', content_text)
    ORDER BY FTS_MATCH_WORD('query', content_text) DESC LIMIT 10;
    ```

    `FTS_MATCH_WORD()` による並べ替えには `LIMIT` 句が必要です。これがない場合、TiDB は次のエラーを報告します。

    ```
    ERROR 1221 (HY000): 'FTS_MATCH_WORD()' in ORDER BY without a LIMIT clause is not supported, try specify a very large LIMIT as a workaround
    ```

    1 つの文で完全なランキングを返すには、大きな `LIMIT` 値を指定してください。通常のカラムによる並べ替えには `LIMIT` は不要です。

- `INNER JOIN`。フルテキスト検索は駆動テーブル上で実行され、結合はその結果セットに対して実行されます。

    ```sql
    SELECT a.*, b.* FROM articles a
    INNER JOIN authors b ON a.author_id = b.id
    WHERE FTS_MATCH_WORD('database', a.content_text);
    ```

- `UNION`、`UNION ALL`、`EXCEPT`、`INTERSECT`。各ブランチはそれぞれ独立して自身のフルテキストインデックスにマッチし、その後ブランチの結果が集合演算子によって結合されます。複合文の外側にある `ORDER BY` と `LIMIT` は集合演算の後に実行され、フルテキストスキャンにはプッシュダウンされません。

`ORDER BY` の制限や join サポートなどの制約については、[全文検索の制限事項](/ai/reference/full-text-search-limitations.md) を参照してください。

## 関連情報 {#see-also}

- [SQLによる全文検索](/ai/guides/vector-search-full-text-search-sql.md)
- [全文検索インデックス](/ai/reference/full-text-search-index.md)
- [全文検索の制限事項](/ai/reference/full-text-search-limitations.md)