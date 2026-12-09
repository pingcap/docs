---
title: 全文検索インデックス
summary: 構文モード、カラム属性、パーサー、1 つのテーブル上の複数インデックス、インデックス付きカラムおよびテーブルに対する DDL 制限を含め、TiDB で全文インデックスを作成および管理する方法を学びます。
---

# 全文検索インデックス

このドキュメントでは、TiDB で全文インデックスを作成および管理する方法について説明します。内容には、2 つのインデックス定義構文、カラム属性、パーサー、1 つのテーブル上の複数インデックス、インデックス付きカラムおよびテーブルに対する DDL 制限が含まれます。

全文インデックスに対して全文クエリを実行する方法については、[全文検索関数](/ai/reference/full-text-search-functions-tidb.md)を参照してください。

> **Note:**
>
> 現在、全文検索はパブリックプレビューであり、**{{{ .starter }}} でのみ利用可能**です。

## 全文インデックスを作成する {#create-a-full-text-index}

`CREATE TABLE` を使用して新しいテーブルに全文インデックスを作成することも、`ALTER TABLE` を使用して既存のテーブルに追加することもできます。TiDB は 2 つの定義構文をサポートしています。

- [構文シュガーモード](#syntax-sugar-mode): `(col) WITH PARSER parser_name`。単一用途のインデックス向けのシンプルな形式です。
- [カラムプロパティモード](#column-property-mode): `col WITH (attribute1, attribute2(param=value))`。カラムごとにトークナイザーとフィルター属性を設定します。

この 2 つのモードは、1 つのインデックス定義内では相互排他的です。同じ `FULLTEXT INDEX` 定義内で混在させるとエラーになります。

### 構文シュガーモード {#syntax-sugar-mode}

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts (content_text) WITH PARSER MULTILINGUAL;
```

| 句 | 説明 |
| :-- | :-- |
| `(content_text)` | スコア対象カラムです。BM25 転置インデックスと関連度スコアリングに参加します。 |
| `WITH PARSER MULTILINGUAL` | インデックス作成およびクエリ時にテキストをトークン化するために使用されるトークナイザー（パーサー）です。 |

`WITH PARSER <parser_name>` 句で受け入れられるパーサー:

- `STANDARD`: 高速で、英語コンテンツに適しており、スペースと句読点で単語を分割します。すべてのテキストはインデックス作成および検索時に小文字化されます（大文字小文字を区別しないマッチング）。
- `MULTILINGUAL`: 英語、中国語、日本語、韓国語を含む複数言語をサポートします。インデックス作成時とクエリ時の両方で大文字小文字を区別しません。
- `NGRAM`: 部分文字列マッチングをサポートする文字レベルの n-gram トークナイザーです。パラメーターについては [NGRAM パーサー](#the-ngram-parser) を参照してください。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_ngram (content_text)
    WITH PARSER NGRAM(min_gram=3, max_gram=3);
```

構文シュガーモードは、単一のパーサー属性を持つカラムプロパティモードと等価です。つまり、`(col) WITH PARSER MULTILINGUAL` は `col WITH (multilingual)` と同じです。構文シュガーモードはフィルターカラムをサポートしません。フィルターカラムを定義するには、カラムプロパティモードを使用してください。

> **Note:**
>
> - 構文シュガーモードとカラムプロパティモードのどちらでも、インデックス名の指定は任意です。省略した場合、TiDB がインデックス名を生成します。[インデックス命名](#index-naming)を参照してください。
> - `ADD_COLUMNAR_REPLICA_ON_DEMAND` 句は任意です。指定すると、TiDB は必要に応じてそのテーブルに TiFlash レプリカを作成します。省略する場合は、全文検索を使用する前に、そのテーブルに対して TiFlash レプリカがすでに作成されていることを確認してください。

### カラムプロパティモード {#column-property-mode}

カラムプロパティモードでは、各カラムが `WITH (...)` 句内で 1 つ以上の属性を宣言します。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts (
    content_text WITH (multilingual),
    description  WITH (multilingual),
    path         WITH (exact, path_hierarchy),
    name         WITH (exact),
    ext          WITH (exact)
);
```

属性は 2 つのカテゴリに分かれます。

- **パーサー属性**: `multilingual` と `ngram`。パーサー属性を持つカラムはスコア対象カラムであり、BM25 スコアリングに参加します。
- **フィルター属性**: `exact` と `path_hierarchy`。フィルター属性を持つカラムはフィルターカラムです。これらのカラムに対するフィルター条件は、テーブル行にアクセスせずに、全文インデックススキャン中に評価されます。

カラム属性のルール:

- 1 つのカラムは複数の属性を持つことができ、`WITH (...)` 内でカンマ区切りで指定します。たとえば、`path WITH (exact, path_hierarchy)` とすると、そのカラムは等価フィルターとパス接頭辞フィルターの両方をサポートします。
- スコア対象カラムは、`content_text WITH (multilingual, ngram(...))` のように複数のパーサー属性を宣言できます。クエリでは、`FTS_MATCH_WORD()` 内でカラムの後に続く `WITH PARSER` 句を使ってそのうち 1 つを選択します。この句がない場合、カラムはインデックス定義内の最初のパーサー属性を使用します。[スコア付きカラムのパーサーを選択する](/ai/reference/full-text-search-functions-tidb.md#select-a-parser-for-a-scored-column)を参照してください。
- 同じ種類のパーサーは、1 つのカラムに 1 回しか指定できません。異なるパラメーターを持つ同種のパーサーを 1 つのカラムに 2 つ定義することはできません。
- パーサー属性とフィルター属性は同じカラム上で共存できます。たとえば、`content_text WITH (ngram(...), exact)` とすると、そのカラムはスコア対象カラムであると同時にフィルターカラムにもなるため、1 つのインデックスで同時にスコアリングとフィルタリングを行えます。
- 属性パラメーターにはデフォルト値があります。任意のパラメーターを省略するとデフォルト値が使用されます。[カラム属性リファレンス](#column-attribute-reference)を参照してください。
- `exact` 属性はバイトレベル比較を直接使用するため、大文字小文字を区別します。

#### カラム属性リファレンス {#column-attribute-reference}

| 属性 | パラメーター | デフォルト値 | 説明 |
| :-- | :-- | :-- | :-- |
| `multilingual` | なし | - | 言語を考慮したトークナイザーで、完全なトークンにマッチします。大文字小文字を区別しません。 |
| `ngram` | `min_gram`, `max_gram`, `granularity`, `lower_case` | `min_gram=3`, `max_gram=3`, `granularity='word'`, `lower_case=true` | 接頭辞・中間・接尾辞の部分文字列マッチングをサポートする文字レベルの n-gram トークナイザーです。[NGRAM パーサー](#the-ngram-parser)を参照してください。 |
| `exact` | なし | - | 転置 posting list を使用した完全一致です。バイトレベル比較のため、大文字小文字を区別します。`=` と `IN` をサポートします。tenant ID、status、tags などの低カーディナリティフィルターに使用されます。 |
| `path_hierarchy` | `delimiter` | `delimiter='/'` | パスのような値に対する階層的な接頭辞マッチングです。`col LIKE '/src/%'` のような接頭辞マッチングをサポートします。接頭辞は区切り文字の境界に一致している必要があります。 |

`path_hierarchy` の区切り文字をカスタマイズするには、次のようにします。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts (
    content_text WITH (multilingual),
    path         WITH (exact, path_hierarchy(delimiter='$'))
);
```

## NGRAM パーサー {#the-ngram-parser}

`NGRAM` パーサーは文字レベルの n-gram を構築し、クエリが部分文字列にマッチできるようにします。たとえば、`handle` を検索すると、`HandleRequest`、`RequestHandler`、`handle_error` を含むドキュメントにマッチします。これは `MULTILINGUAL` のような完全トークン型パーサーではマッチできません。

| パラメーター | 型 | 有効値 | デフォルト | 説明 |
| :-- | :-- | :-- | :-- | :-- |
| `min_gram` | INTEGER | [2, `max_gram`] | `3` | 最小 n-gram 長です。 |
| `max_gram` | INTEGER | [`min_gram`, 5] | `3` | 最大 n-gram 長です。 |
| `granularity` | STRING | `'word'` または `'char'` | `'word'` | n-gram の生成方法を制御します。以下を参照してください。 |
| `lower_case` | BOOLEAN | `true` または `false` | `true` | インデックス作成時およびクエリ時にテキストを小文字化するかどうかです。`true` は大文字小文字を区別しないマッチングを意味し、`false` は元の大文字小文字を保持します。 |

`granularity` パラメーターは n-gram の生成を制御します。

| granularity | 動作 | `hello world` に対する出力 (`min_gram=max_gram=3`) |
| :-- | :-- | :-- |
| `word` (default) | まずテキストを単語にトークン化し、その後、各単語内で文字のスライディングウィンドウを適用します。単語境界をまたぐ無意味な n-gram を避けます。 | `hel`, `ell`, `llo`, `wor`, `orl`, `rld` |
| `char` | 単語やスペースの境界を無視して、テキスト全体に文字のスライディングウィンドウを適用します。スペース区切りの単語がない言語や、記号をまたぐマッチングに適しています。 | `hel`, `ell`, `llo`, `lo_`, `o_w`, `_wo`, `wor`, `orl`, `rld` |

例:

```sql
-- Defaults: 3-gram, word granularity, case-insensitive
WITH PARSER NGRAM(min_gram=3, max_gram=3)

-- Character-level sliding window (includes spaces and symbols)
WITH PARSER NGRAM(min_gram=3, max_gram=3, granularity='char')

-- Case-sensitive matching
WITH PARSER NGRAM(min_gram=3, max_gram=3, lower_case=false)

-- All parameters can be omitted to use defaults
WITH PARSER NGRAM
```

### MULTILINGUAL と NGRAM の比較 {#multilingual-versus-ngram}

| 観点 | MULTILINGUAL | NGRAM |
| :-- | :-- | :-- |
| トークン化 | 言語を考慮した分割 | 文字レベルのスライディングウィンドウ |
| マッチング範囲 | 完全なトークン | 接頭辞 / 中間 / 接尾辞の部分文字列 |
| 再現率 | 正確 | 緩やか |
| インデックスサイズ | 中程度 | より大きい |
| 適したシナリオ | 完全なキーワード検索 | 部分一致重視およびコードスニペット検索 |

同じカラム上に `MULTILINGUAL` インデックスと `NGRAM` インデックスの両方を構築し、クエリ時にどちらを使うかを切り替えることができます。[1 つのテーブル上の複数インデックス](#multiple-indexes-on-one-table)を参照してください。

## 複数カラムの全文インデックス {#multi-column-full-text-indexes}

全文インデックスには複数のスコア対象カラムを含めることができます。BM25 スコアは 1 回のスキャンでインデックスレベルで統合されるため、カラムごとに 1 つのインデックスをスキャンし、アプリケーションで `UNION ALL` を使って結果をマージするパターンを置き換えられます。

```sql
-- Syntax sugar mode: all columns share the same parser
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_multi
    (content_text, description) WITH PARSER MULTILINGUAL;

-- Column-property mode: scored columns and filter columns in one index
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_multi (
    content_text WITH (multilingual),
    description  WITH (multilingual),
    path         WITH (exact, path_hierarchy),
    name         WITH (exact)
);
```

複数のスコア対象カラムをまたいで検索するには、`FTS_MATCH_WORD()` 呼び出し内にそれらを列挙します。詳細は [全文検索関数](/ai/reference/full-text-search-functions-tidb.md) を参照してください。

## 1 つのテーブル上の複数インデックス {#multiple-indexes-on-one-table}

1 つのテーブルは複数の全文インデックスを持つことができます。同じカラムが、異なるパーサーを使って複数の全文インデックスに参加することもできます。また、1 つのインデックス内で 1 つのカラムに複数のパーサー属性を宣言することもでき、その場合はそのインデックスのフィルターカラムを重複して定義する必要がありません。

```sql
ALTER TABLE t ADD FULLTEXT INDEX idx_fts_ml
    (content_text) WITH PARSER MULTILINGUAL;

ALTER TABLE t ADD FULLTEXT INDEX idx_fts_ng
    (content_text) WITH PARSER NGRAM(min_gram=3, max_gram=3);
```

クエリ時には、`USE_INDEX` または `IGNORE_INDEX` オプティマイザヒントを使ってインデックスを選択するか、`FTS_MATCH_WORD()` 内の `WITH PARSER` 句を使ってパーサーを選択します。利用可能なパーサーがクエリ内で明示的に指定されていない場合、自動インデックス選択ではそれらを比較しないため、クエリのマッチング動作が意図したものにならないことがあります。[スコア付きカラムのパーサーを選択する](/ai/reference/full-text-search-functions-tidb.md#select-a-parser-for-a-scored-column)および[クエリ時にフルテキストインデックスを選択する](/ai/reference/full-text-search-functions-tidb.md#choose-a-full-text-index-at-query-time)を参照してください。

### インデックス命名 {#index-naming}

インデックス名を指定しない場合、TiDB は自動的に名前を生成します。

1. デフォルトでは、TiDB は最初のインデックス対象カラムの名前をインデックス名として使用します。
2. その名前がすでに存在する場合、TiDB は一意になるまで `_2`、`_3`、それ以降の接尾辞を順に試します。
3. 最初のインデックス対象カラム名が予約語 `PRIMARY` の場合、TiDB は `primary_2` から開始します。

生成された名前は `USE_INDEX` ヒントで参照できます。

## フルテキストインデックスの表示と削除 {#view-and-drop-full-text-indexes}

`SHOW CREATE TABLE` は、パーサーやカラムごとの属性を含む、インデックスの完全な定義を出力します。

```sql
SHOW CREATE TABLE t;
```

```
CREATE TABLE `t` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `content_text` text DEFAULT NULL,
  `description` text DEFAULT NULL,
  `path` varchar(512) DEFAULT NULL,
  `name` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`id`),
  FULLTEXT KEY `idx_fts_multi` (`content_text` WITH (multilingual), `description` WITH (multilingual), `path` WITH (exact, path_hierarchy), `name` WITH (exact))
);
```

カラムプロパティモードでは、各カラムのパーサーおよびフィルター属性が、カラム名の後ろの `WITH (...)` 句に表示されます。

`SHOW INDEX` は、MySQL 互換で `Index_type` カラムに `FULLTEXT` を表示します。

```sql
SHOW INDEX FROM t WHERE Key_name = 'idx_fts';
```

`INFORMATION_SCHEMA` をクエリすることもできます。

- `INFORMATION_SCHEMA.STATISTICS`: `INDEX_TYPE` は `FULLTEXT` を返します。
- `INFORMATION_SCHEMA.TIDB_INDEXES`: `index_type` は `FULLTEXT` を返します。

フルテキストインデックスは使用統計を報告しないため、`INFORMATION_SCHEMA.TIDB_INDEX_USAGE` には表示されません。[可観測性の制限事項](/ai/reference/full-text-search-limitations.md#observability-limitations) を参照してください。

フルテキストインデックスを削除するには、次を実行します。

```sql
ALTER TABLE t DROP INDEX idx_fts;
```

## DDL の制限 {#ddl-restrictions}

フルテキストインデックスに含まれるカラムには、DDL の制限が適用されます。フルテキストインデックスを含むテーブルに対する一般的なテーブルレベルの操作は通常ブロックされませんが、フルテキストインデックスの作成と保守には独自の制限があります。

### インデックス対象カラムに対する制限 {#restrictions-on-indexed-columns}

フルテキストインデックスでは、スコア対象カラムとフィルターカラムは、どちらもインデックス対象カラム集合に属するため、同じ方法で検証されます。両者の違いは、それぞれのパーサーまたは属性が受け入れるカラム型だけです。[パーサーとカラム型の互換性](#parser-and-column-type-compatibility) を参照してください。

| DDL operation | Allowed | Notes |
| :-- | :-- | :-- |
| `DROP COLUMN` | いいえ | フルテキストインデックスがそのカラムを含んでいる場合、たとえそのインデックスがそのカラムだけで構成されていても、TiDB はこの文を拒否します。先にフルテキストインデックスを削除してから、カラムを削除してください。TiDB は元のスキーマに対して各句を検証するため、1 つの `ALTER TABLE` 文で `DROP INDEX` と `DROP COLUMN` を組み合わせることはできません。 |
| `RENAME COLUMN` | はい | TiDB はインデックス内のカラム名を自動的に更新するため、インデックスを再構築する必要はありません。同じ型を維持したまま `CHANGE COLUMN` でカラム名を変更することも可能です。 |
| `MODIFY COLUMN` or `CHANGE COLUMN` (no data rewrite) | 条件付き | [型変更の条件](#conditions-for-a-type-change) にある 4 つの条件をすべて満たす場合にのみ許可されます。代表的な例は、`VARCHAR(20)` から `VARCHAR(40)`、`INT` から `BIGINT` への変更です。 |
| `MODIFY COLUMN` or `CHANGE COLUMN` (data rewrite required) | いいえ | 長さや型の範囲を縮小する変更、`CHAR` から `VARCHAR`、`FLOAT` から `DOUBLE`、符号付き型と符号なし型の間の変換などは、TiDB によって拒否されます。 |
| `MODIFY COLUMN` or `CHANGE COLUMN` (type incompatible with the parser) | いいえ | 変更によってデータの書き換えが発生しない場合でも、TiDB は新しい型を、そのカラムが使用するパーサーに対して検証します。たとえば、カラムを `VARBINARY` に変更したり、`BINARY` 照合順序に変更したりすることは拒否されます。 |
| `ALTER COLUMN SET DEFAULT` and `ALTER COLUMN DROP DEFAULT` | はい | フルテキストインデックスに関する制限は適用されません。 |
| Change the column collation | いいえ | これはインデックス付きカラム全般に対する一般的な制限であり、フルテキストインデックス固有のものではありません。 |
| Inline `FULLTEXT` column option in `MODIFY COLUMN` or `CHANGE COLUMN` | いいえ | カラム定義を通じてフルテキストインデックスを追加することはできません。代わりに `ALTER TABLE ... ADD FULLTEXT INDEX` を使用してください。 |

#### 型変更の条件 {#conditions-for-a-type-change}

データの書き換えを伴わない `MODIFY COLUMN` または `CHANGE COLUMN` 操作は、次の条件をすべて満たす場合にのみ許可されます。

1. TiDB がその型変換をサポートしていること。
2. その変換でカラムデータの書き換えが不要であること。これは最も重要な判定基準であり、単純な拡張か縮小かというルールに代わるものです。
3. 新しい型が、そのカラムにバインドされているパーサーと引き続き互換性を持つこと。
4. その変換によって、照合順序の変更、生成カラムの依存関係、パーティションカラム制約など、他の一般的な DDL 制限が発生しないこと。

#### よくある型変更 {#common-type-changes}

| Type change | Supported | Reason |
| :-- | :-- | :-- |
| `VARCHAR(20)` to `VARCHAR(40)` | はい | データを書き換えずに長さを拡張します。カラムは引き続き非バイナリ文字列です。 |
| `CHAR(20)` to `CHAR(40)` | はい | 同じ非バイナリ `CHAR` 型のまま、データを書き換えずに長さを拡張します。 |
| `INT` to `BIGINT` | はい | データを書き換えずに整数の範囲を拡張します。 |
| `INT UNSIGNED` to `BIGINT UNSIGNED` | はい | 符号属性を変更せずに整数の範囲を拡張します。 |
| `INT` to `BIGINT UNSIGNED` | いいえ | 符号属性が変わるため、データの書き換えが必要です。 |
| `CHAR(20)` to `VARCHAR(40)` | いいえ | データの書き換えが必要です。 |
| `FLOAT` to `DOUBLE` | いいえ | データの書き換えが必要です。 |
| `VARCHAR(20)` to `VARCHAR(40) BINARY` | いいえ | 新しい型はフルテキスト文字列パーサーと互換性がありません。 |
| `VARCHAR(20)` to `VARBINARY(40)` | いいえ | 新しい型はフルテキスト文字列パーサーと互換性がありません。 |
| `VARCHAR(40)` to `VARCHAR(20)` | いいえ | 長さを縮小するため、データの書き換えが必要です。 |
| `INT` to `SMALLINT` | いいえ | 型を縮小するため、データの書き換えが必要です。 |
| `TEXT` to `INT` | いいえ | カテゴリをまたいで型が変わるため、データの書き換えが必要です。 |

この表は網羅的なものではありません。正式な判定基準は、[型変更の条件](#conditions-for-a-type-change) にある 4 つの条件です。複数カラムのフルテキストインデックスに含まれるいずれかのカラムを変更すると、TiDB はそのインデックスのカラム集合全体を再検証します。

#### パーサーとカラム型の互換性 {#parser-and-column-type-compatibility}

| Parser or attribute | Allowed column types |
| :-- | :-- |
| `STANDARD`, `MULTILINGUAL`, `NGRAM`, and `path_hierarchy` | 非バイナリ文字列型のみ。つまり、照合順序が `binary` ではない文字列型です。 |
| `exact` | 非バイナリ文字列型、または次のネイティブ型: `TINYINT`, `SMALLINT`, `MEDIUMINT`, `INT`, `BIGINT`, `BIT`, `YEAR`, `FLOAT`, `DOUBLE`, `DATE`, `DATETIME`, `TIMESTAMP`, `TIME`, and `ENUM`。`DECIMAL` はサポートされません。 |

### フルテキストインデックスを持つテーブルに対する制限 {#restrictions-on-tables-with-full-text-indexes}

TiDB は、次の表にある操作に対してフルテキスト固有の検証を行わないため、これらを実行する前にフルテキストインデックスを削除する必要はありません。

| DDL operation | Allowed | Notes |
| :-- | :-- | :-- |
| `TRUNCATE TABLE` | はい | フルテキストインデックスに関する検証は適用されません。 |
| `DROP TABLE` | はい | TiDB はテーブルと一緒にフルテキストインデックスも削除します。 |
| `RENAME TABLE` and `ALTER TABLE ... RENAME TO` | はい | フルテキストインデックスはテーブルとともに移動します。 |
| `ADD COLUMN` | はい | TiDB は新しいカラムを既存のフルテキストインデックスに自動追加しません。 |
| `ADD COLUMN` with an inline `FULLTEXT` column option | はい、ただし警告あり | TiDB はそのカラムオプションを無視し、テーブル型がフルテキストインデックスをサポートしていないことを示す警告を返します。代わりに `ALTER TABLE ... ADD FULLTEXT INDEX` を使用してください。 |
| `ALTER TABLE ... SET TIFLASH REPLICA 0` | はい | フルテキストインデックスが存在していても、TiDB はこの文を拒否しません。 |
| `DROP INDEX` for a full-text index | はい | この句は、1 つの `ALTER TABLE` 文の中で他の `DROP INDEX` 句と組み合わせることができます。TiDB はストレージ側で非同期にインデックスデータを回収します。 |

これらの操作だけが、フルテキストインデックスを持つテーブルに影響するテーブルレベル文ではありません。フルテキストインデックスは、パーティションテーブル、一時テーブル、キャッシュテーブルをサポートしていないため、そのような型に変換する予定がある場合は、先にインデックスを削除し、変更後に再作成してください。

### インデックスの作成と保守に関する制限 {#restrictions-on-index-creation-and-maintenance}

次の制限は、フルテキストインデックスを作成するとき、または保守用の文を実行するときに適用されます。これらはテーブルレベルの DDL ブロックではありません。

| Operation | Allowed | Notes |
| :-- | :-- | :-- |
| Create a full-text index on a partitioned, temporary, or cached table | いいえ | TiDB はこの制限を `CREATE TABLE` と `ALTER TABLE ... ADD FULLTEXT INDEX` の両方で検証します。 |
| Combine `ADD FULLTEXT INDEX` with other `ALTER TABLE` clauses | いいえ | フルテキストインデックスはマージされたスキーマ変更をサポートしません。`ADD FULLTEXT INDEX` は単独の文として実行してください。 |
| `ALTER INDEX ... INVISIBLE` | いいえ | フルテキストインデックスを invisible に設定することはできません。`ALTER INDEX ... VISIBLE` は許可されます。 |
| `ADMIN CLEANUP INDEX` | いいえ | フルテキストインデックスは cleanup をサポートしません。 |
| `ADMIN CHECK TABLE` and `ADMIN CHECK INDEX` | スキップされる | フルテキストインデックスは整合性チェックに参加しません。TiDB はそれらをスキップし、エラーを返しません。 |

機能上の制限の完全な一覧については、[全文検索の制限事項](/ai/reference/full-text-search-limitations.md) を参照してください。

## 関連情報 {#see-also}

- [SQLによる全文検索](/ai/guides/vector-search-full-text-search-sql.md)
- [Full-Text Search 関数](/ai/reference/full-text-search-functions-tidb.md)
- [全文検索の制限事項](/ai/reference/full-text-search-limitations.md)