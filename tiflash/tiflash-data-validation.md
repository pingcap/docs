---
title: TiFlash Data Validation
summary: TiFlashのデータ検証メカニズムとツールについて学習します。
---

# TiFlashデータ検証 {#tiflash-data-validation}

このドキュメントでは、 TiFlashのデータ検証メカニズムとツールについて説明します。

データ破損は通常、深刻なハードウェア障害によって引き起こされます。このような場合、手動でデータを復旧しようとしても、データの信頼性は低下します。

データの整合性を確保するため、 TiFlash はデフォルトでデータファイルに対して`City128`アルゴリズムを用いた基本的なデータ検証を実行します。データ検証に失敗した場合、 TiFlash は直ちにエラーを報告して終了し、データの不整合による二次災害を回避します。この場合、 TiFlashノードを復元する前に、手動で介入してデータを再度複製する必要があります。

バージョン5.4.0以降、 TiFlashはより高度なデータ検証機能を導入しました。TiFlashはデフォルトで`XXH3`アルゴリズムを使用し、検証フレームサイズとアルゴリズムをカスタマイズできます。

## 検証メカニズム {#validation-mechanism}

DTFile（DeltaTree File）は、TiFlashがディスク上にデータを保存するために使用するストレージファイルです。TiFlash のデータ検証メカニズムは DTFile に基づいており、現在 3 つのバージョンがあります。

| データ検証メカニズムのバージョン | 状態                         | 検証メカニズム                                                   | 注記                            |
| :---- | :------------------------ | :-------------------------------------------------------- | :---------------------------- |
| V1    | 非推奨                       | ハッシュはデータファイルに埋め込まれます。                                    |                               |
| V2    | バージョン6.0.0未満のデフォルト検証メカニズム        | ハッシュはデータファイルに埋め込まれます。                                    | V1 と比較して、V2 ではカラムデータの統計が追加されます。 |
| V3    | バージョン &gt;= v6.0.0 のデフォルト検証メカニズム | メタデータを含み、データ検証情報を記録し、複数のハッシュアルゴリズムをサポートします。 | v5.4.0 で導入。                  |

> **Note:**
>
> 上記の表の V1、V2、V3 は、TiFlash が DTFile データを検証するために使用する検証メカニズムのバージョンを指します。これらは DTFile ストレージ形式設定 [`storage.format_version`](/tiflash/tiflash-configuration.md#format_version) の値ではありません。

DTFileはデータファイルディレクトリの`stable`フォルダーに保存されます。現在有効な形式はすべてフォルダー形式です。つまり、データは`dmf_<file id>`のような名前のフォルダーの下に複数のファイルとして保存されます。

### データ検証を使用する {#use-data-validation}

TiFlash は自動と手動の両方のデータ検証をサポートしています。

- 自動データ検証:

    TiFlash は DTFile の読み取り時と書き込み時にデータを自動的に検証します。TiFlash は、[`storage.format_version`](/tiflash/tiflash-configuration.md#format_version) の値が異なる DTFile に対して、異なるバージョンのデータ検証メカニズムを使用します。

    - `storage.format_version` が `2` に設定されている場合、新しく生成される DTFile は V2 検証メカニズムを使用します。
    - `storage.format_version` が `3` 以上に設定されている場合、新しく生成される DTFile は V3 検証メカニズムを使用します。TiFlash v6.0.0 以降、この設定項目のデフォルト値は TiFlash のバージョンに応じて `3` 以上になります。
    - 使用している TiFlash バージョンでの `storage.format_version` のデフォルト値と使用可能なオプションを確認するには、[TiFlash設定ファイル](/tiflash/tiflash-configuration.md#format_version)を参照してください。デフォルト設定は広範にテストされているため、変更は推奨されません。
- 手動データ検証:

    単一の DTFile の整合性を確認するには、`dttool inspect` の `--check` オプションを使用します。詳細は、[DTTool ドキュメント](/tiflash/tiflash-command-line-flags.md#dttool-inspect)を参照してください。

> **Warning:**
>
> `storage.format_version` を変更した後も、TiFlash は既存の DTFile を元の形式で引き続き読み取ります。その後 compaction によってこのデータが再書き込みされると、新しく生成される DTFile は現在設定されている形式を使用します。TiFlash をロールバックする前に、[TiFlashアップグレードガイド](/tiflash-upgrade-guide.md) を確認し、対象バージョンが既存の DTFile の実際のファイル形式をサポートしていることを確認してください。たとえば、TiFlash v6.0 が拡張検証形式を使用した後は、v5.4.0 より前のバージョンへのインプレースダウングレードはサポートされません。単一の DTFile をオフライン移行するには、[DTTool migrate](/tiflash/tiflash-command-line-flags.md#dttool-migrate)を参照してください。

### 検証ツール {#validation-tool}

TiFlashがデータを読み取る際に実行される自動データ検証に加えて、v5.4.0ではデータの整合性を手動でチェックするためのツールが導入されました。詳細は[DTツール](/tiflash/tiflash-command-line-flags.md#dttool-inspect)を参照してください。
