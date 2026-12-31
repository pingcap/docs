---
title: Temporary Tables
summary: 一時テーブルを作成、表示、クエリ、および削除する方法を学習します。
aliases: ['/ja/tidb/stable/dev-guide-use-temporary-tables/','/ja/tidbcloud/dev-guide-use-temporary-tables/']
---

# 一時テーブル {#temporary-tables}

一時テーブルは、クエリ結果を再利用するための手法と考えることができます。

[Bookshop](/develop/dev-guide-bookshop-schema-design.md)アプリケーションにおける最年長の著者について何かを知りたい場合は、最年長の著者のリストを使用する複数のクエリを記述する場合があります。

たとえば、次のステートメントを使用して、 `authors`テーブルから上位 50人の最年長著者を取得できます。

```sql
SELECT a.id, a.name, (IFNULL(a.death_year, YEAR(NOW())) - a.birth_year) AS age
FROM authors a
ORDER BY age DESC
LIMIT 50;
```

結果は次のようになります。

```
+------------+---------------------+------+
| id         | name                | age  |
+------------+---------------------+------+
| 4053452056 | Dessie Thompson     |   80 |
| 2773958689 | Pedro Hansen        |   80 |
| 4005636688 | Wyatt Keeling       |   80 |
| 3621155838 | Colby Parker        |   80 |
| 2738876051 | Friedrich Hagenes   |   80 |
| 2299112019 | Ray Macejkovic      |   80 |
| 3953661843 | Brandi Williamson   |   80 |
...
| 4100546410 | Maida Walsh         |   80 |
+------------+---------------------+------+
50 rows in set (0.01 sec)
```

後続のクエリの利便性のために、このクエリの結果をキャッシュする必要があります。汎用テーブルをストレージとして使用する場合は、異なるセッション間でのテーブル名の重複問題を回避する方法と、バッチクエリ後にこれらのテーブルが使用されない場合があるため、中間結果を適時にクリーンアップする必要があることに注意する必要があります。

## 一時テーブルを作成する {#create-a-temporary-table}

TiDB v5.3.0 で、中間結果をキャッシュするための一時テーブルが導入されました。TiDB はセッション終了時にローカル一時テーブルを自動的に削除するため、手動で削除する必要はありません。

### 一時テーブルの種類 {#types-of-temporary-tables}

TiDB の一時テーブルは、ローカル一時テーブルとグローバル一時テーブルの 2種類に分かれています。

- ローカル一時テーブルの場合、テーブル定義とテーブル内のデータは現在のセッションでのみ参照可能です。このタイプは、セッション中の中間データを一時的に保存するのに適しています。
- グローバル一時テーブルの場合、テーブル定義はTiDBクラスター全体から参照可能で、テーブル内のデータは現在のトランザクションからのみ参照可能です。このタイプは、トランザクション中の中間データを一時的に保存するのに適しています。

### ローカル一時テーブルを作成する {#create-a-local-temporary-table}

> **Note:**
>
> TiDB がローカル一時テーブルのデータを保存するために使用したメモリを回収できるのは、セッション終了後のみです。同じセッション内で行を削除したり、テーブルをトランケートしたり、テーブルを削除したりしても、このメモリは解放されません。詳細については、[一時テーブルのメモリ使用量を制限する](/temporary-tables.md#limit-the-memory-usage-of-temporary-tables) を参照してください。

ローカル一時テーブルを作成する前に、現在のデータベースユーザーに`CREATE TEMPORARY TABLES`権限を追加する必要があります。

<SimpleTab groupId="language">
<div label="SQL" value="sql">

`CREATE TEMPORARY TABLE <table_name>`ステートメントを使用して一時テーブルを作成できます。デフォルトのタイプはローカル一時テーブルで、現在のセッションでのみ表示されます。

```sql
CREATE TEMPORARY TABLE top_50_eldest_authors (
    id BIGINT,
    name VARCHAR(255),
    age INT,
    PRIMARY KEY(id)
);
```

一時テーブルを作成した後、 `INSERT INTO table_name SELECT ...`ステートメントを使用して、上記のクエリの結果を作成した一時テーブルに挿入できます。

```sql
INSERT INTO top_50_eldest_authors
SELECT a.id, a.name, (IFNULL(a.death_year, YEAR(NOW())) - a.birth_year) AS age
FROM authors a
ORDER BY age DESC
LIMIT 50;
```

結果は次のようになります。

```
Query OK, 50 rows affected (0.03 sec)
Records: 50  Duplicates: 0  Warnings: 0
```

</div>
<div label="Java" value="java">

```java
public List<Author> getTop50EldestAuthorInfo() throws SQLException {
    List<Author> authors = new ArrayList<>();
    try (Connection conn = ds.getConnection()) {
        Statement stmt = conn.createStatement();
        stmt.executeUpdate("""
            CREATE TEMPORARY TABLE top_50_eldest_authors (
                id BIGINT,
                name VARCHAR(255),
                age INT,
                PRIMARY KEY(id)
            );
        """);

        stmt.executeUpdate("""
            INSERT INTO top_50_eldest_authors
            SELECT a.id, a.name, (IFNULL(a.death_year, YEAR(NOW())) - a.birth_year) AS age
            FROM authors a
            ORDER BY age DESC
            LIMIT 50;
        """);

        ResultSet rs = stmt.executeQuery("""
            SELECT id, name FROM top_50_eldest_authors;
        """);

        while (rs.next()) {
            Author author = new Author();
            author.setId(rs.getLong("id"));
            author.setName(rs.getString("name"));
            authors.add(author);
        }
    }
    return authors;
}
```

</div>
</SimpleTab>

### グローバル一時テーブルを作成する {#create-a-global-temporary-table}

<SimpleTab groupId="language">
<div label="SQL" value="sql">

グローバル一時テーブルを作成するには、 `GLOBAL`キーワードを追加し、 `ON COMMIT DELETE ROWS`で終了します。これは、現在のトランザクションが終了した後にテーブルが削除されることを意味します。

```sql
CREATE GLOBAL TEMPORARY TABLE IF NOT EXISTS top_50_eldest_authors_global (
    id BIGINT,
    name VARCHAR(255),
    age INT,
    PRIMARY KEY(id)
) ON COMMIT DELETE ROWS;
```

グローバル一時テーブルにデータを挿入する際は、 `BEGIN`でトランザクションの開始を明示的に宣言する必要があります。そうしないと、 `INSERT INTO`文の実行後にデータがクリアされます。自動コミットモードでは、 `INSERT INTO`文の実行後にトランザクションが自動的にコミットされ、トランザクション終了時にグローバル一時テーブルがクリアされるためです。

</div>
<div label="Java" value="java">

グローバル一時テーブルを使用する場合は、まず自動コミットモードをオフにする必要があります。Java では、 `conn.setAutoCommit(false);`文でこれを行うことができ、 `conn.commit();`でトランザクションを明示的にコミットできます。トランザクション中にグローバル一時テーブルに追加されたデータは、トランザクションがコミットまたはキャンセルされた後にクリアされます。

```java
public List<Author> getTop50EldestAuthorInfo() throws SQLException {
    List<Author> authors = new ArrayList<>();
    try (Connection conn = ds.getConnection()) {
        conn.setAutoCommit(false);

        Statement stmt = conn.createStatement();
        stmt.executeUpdate("""
            CREATE GLOBAL TEMPORARY TABLE IF NOT EXISTS top_50_eldest_authors (
                id BIGINT,
                name VARCHAR(255),
                age INT,
                PRIMARY KEY(id)
            ) ON COMMIT DELETE ROWS;
        """);

        stmt.executeUpdate("""
            INSERT INTO top_50_eldest_authors
            SELECT a.id, a.name, (IFNULL(a.death_year, YEAR(NOW())) - a.birth_year) AS age
            FROM authors a
            ORDER BY age DESC
            LIMIT 50;
        """);

        ResultSet rs = stmt.executeQuery("""
            SELECT id, name FROM top_50_eldest_authors;
        """);

        conn.commit();
        while (rs.next()) {
            Author author = new Author();
            author.setId(rs.getLong("id"));
            author.setName(rs.getString("name"));
            authors.add(author);
        }
    }
    return authors;
}
```

</div>
</SimpleTab>

## 一時テーブルを表示する {#view-temporary-tables}

`SHOW [FULL] TABLES`文では既存のグローバル一時テーブルのリストを表示できますが、リストにローカル一時テーブルは表示されません。現時点では、TiDB には一時テーブル情報を格納するための同様の`information_schema.INNODB_TEMP_TABLE_INFO`システムテーブルはありません。

たとえば、テーブルリストにはグローバル一時テーブル`top_50_eldest_authors_global`が表示されますが、テーブル`top_50_eldest_authors`は表示されません。

```
+-------------------------------+------------+
| Tables_in_bookshop            | Table_type |
+-------------------------------+------------+
| authors                       | BASE TABLE |
| book_authors                  | BASE TABLE |
| books                         | BASE TABLE |
| orders                        | BASE TABLE |
| ratings                       | BASE TABLE |
| top_50_eldest_authors_global  | BASE TABLE |
| users                         | BASE TABLE |
+-------------------------------+------------+
9 rows in set (0.00 sec)
```

## 一時テーブルをクエリする {#query-a-temporary-table}

一時テーブルの準備ができたら、通常のデータテーブルとしてクエリを実行できます。

```sql
SELECT * FROM top_50_eldest_authors;
```

[複数テーブル結合クエリ](/develop/dev-guide-join-tables.md)を介して一時テーブルからクエリにデータを参照できます。

```sql
EXPLAIN SELECT ANY_VALUE(ta.id) AS author_id, ANY_VALUE(ta.age), ANY_VALUE(ta.name), COUNT(*) AS books
FROM top_50_eldest_authors ta
LEFT JOIN book_authors ba ON ta.id = ba.author_id
GROUP BY ta.id;
```

[ビュー](/develop/dev-guide-use-views.md)とは異なり、一時テーブルへのクエリは、データ挿入時に使用した元のクエリを実行するのではなく、一時テーブルから直接データを取得します。場合によっては、これによりクエリのパフォーマンスが向上することがあります。

## 一時テーブルを削除する {#drop-a-temporary-table}

セッション内のローカル一時テーブルは、**セッション**終了後にデータとテーブルスキーマとともに自動的に削除されます。トランザクション内のグローバル一時テーブルは、**トランザクション**終了時に自動的にクリアされますが、テーブルスキーマは保持されるため、手動で削除する必要があります。

ローカル一時テーブルを手動で削除するには、 `DROP TABLE`または`DROP TEMPORARY TABLE`構文を使用します。例:

```sql
DROP TEMPORARY TABLE top_50_eldest_authors;
```

グローバル一時テーブルを手動で削除するには、 `DROP TABLE`または`DROP GLOBAL TEMPORARY TABLE`構文を使用します。例:

```sql
DROP GLOBAL TEMPORARY TABLE top_50_eldest_authors_global;
```

## 制限 {#limitation}

TiDB の一時テーブルの制限については、 [他の TiDB 機能との互換性の制限](/temporary-tables.md#compatibility-restrictions-with-other-tidb-features)を参照してください。

## 続きを読む {#read-more}

- [一時テーブル](/temporary-tables.md)

## ヘルプが必要ですか? {#need-help}

- [Discord](https://discord.gg/DQZ2dy3cuc?utm_source=doc)または[Slack](https://slack.tidb.io/invite?team=tidb-community&channel=everyone&ref=pingcap-docs)コミュニティに問い合わせてください。
- [TiDB Cloudのサポートチケットを送信する](https://tidb.support.pingcap.com/servicedesk/customer/portals)
- [TiDB Self-Managedのサポートチケットを送信する](/support.md)
