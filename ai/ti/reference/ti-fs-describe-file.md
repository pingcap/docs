---
title: ti fs describe-file
summary: ファイルシステム内のファイルの情報を表示します。
---

# ti fs describe-file

1 つのリモートパスのメタデータを表示します。このコマンドのエイリアスは `ti fs stat` です。

> **Note:**
>
> TiDB Cloud CLI (`ti`) は現在パブリックプレビューです。機能およびコマンドラインインターフェースは、予告なく変更される場合があります。

## 構文 {#syntax}

```text
ti fs describe-file
  --path <string>
  [--file-system-id <string>]
  [--fs-token <string>]
  [--help]
  [--version]
```

## オプション {#options}

- `--path <string>`: ファイルシステム内のファイルまたはディレクトリのパス。\[required]
- `--file-system-id <string>`: ファイルシステムを選択します。`TI_FS_FILE_SYSTEM_ID` を設定することもできます。
- `--fs-token <string>`: ファイルシステムトークンを設定します。省略した場合、このコマンドは `TI_FS_TOKEN` 環境変数を使用します。どちらも指定されていない場合、このコマンドは選択したファイルシステム用にローカルに保存されているトークンを使用します。
- `--help`: ヘルプ情報を表示します。
- `--version`: バージョン情報を表示します。

すべてのコマンドで共通のオプションについては、[グローバルオプション](/ai/ti/reference/ti-cli-reference.md#global-options) を参照してください。

## 例 {#examples}

- リモートファイルの情報を表示する:

    ```bash
    # Inspect file size, metadata, tags, and revision information.
    ti fs describe-file --file-system-id <file-system-id> --path /reports/report.md
    ```

- スクリプト用にメディアの再生時間とトラックのコーデックを選択する:

    ```bash
    ti fs describe-file --file-system-id "<file-system-id>" \
      --path /media/clip.mp4 \
      --query '{duration_seconds: media.duration_seconds, codecs: media.streams[].codec}'
    ```

## 出力 {#output}

このコマンドは、デフォルトでファイルまたはディレクトリのメタデータを JSON として返します。メディアファイルには、コンテナ情報とトラック情報を含む `media` オブジェクトが含まれることもあります。

読みやすい形式の要約を表示するには `--output text` を使用します。利用可能な場合、`File type:` にはファイルタイプが表示され、`Created:` には RFC 3339 形式（UTC）の作成時刻（`btime`）が表示されます。メディアファイルでは、`Media:` にファイルの概要が表示され、`Tracks:` に各トラックの詳細（コーデック、解像度、フレームレートなど）が一覧表示されます。

### 共通メタデータ {#common-metadata}

すべての結果には `path`、`size_bytes`、`is_dir` が含まれます。その他のメタデータフィールドは、該当するものだけが含まれます。主なフィールドは次のとおりです。

| フィールド | 説明 |
| --- | --- |
| `path` | リモートのファイルまたはディレクトリのパス。 |
| `size_bytes` | バイト単位のサイズ。 |
| `is_dir` | ディレクトリの場合は `true`、ファイルの場合は `false`。 |
| `revision` | リビジョン番号。 |
| `mtime` | Unix タイムスタンプ（秒）で表した更新時刻。 |
| `btime` | Unix タイムスタンプ（秒）で表した作成時刻。 |
| `content_type` | 保存されている MIME コンテンツタイプ。例: `text/plain`、`video/mp4`。 |
| `file_type` | ファイルタイプ。可能な場合はファイル内容から識別され、それ以外の場合は保存されているコンテンツタイプまたはファイル拡張子から判定されます。値: `image`、`audio`、`video`、`document`、`archive`、`other`。 |
| `mode`, `has_mode` | 数値で表した POSIX モードビットと、モードメタデータが利用可能であることを示す指標。 |
| `resource_id` | リソース識別子。 |
| `nlink` | ハードリンク数。 |
| `tags` | キーと値のペアとして表したファイルタグ。 |
| `semantic_text` | 抽出されたテキスト、または生成されたコンテンツ説明。 |
| `degraded` | `true` の場合、返されるメタデータが不完全である可能性があります。 |

メディア以外のファイルの JSON 例（一部のフィールドは省略）:

```json
{
  "path": "/reports/report.md",
  "size_bytes": 23,
  "is_dir": false,
  "content_type": "text/markdown",
  "file_type": "document"
}
```

### メディアメタデータ {#media-metadata}

TiDB Cloud Filesystem は、画像、音声、動画ファイルの内容を確認して、その形式とトラックを識別します。確認に成功すると、CLI は返された情報を共通メタデータとともに `media` オブジェクトに表示します。

| フィールド | 説明 |
| --- | --- |
| `media.file_type` | メディア内容から識別されたファイルタイプ。 |
| `media.container` | コンテナ形式の短い名前または別名。例: `mov,mp4,m4a,3gp,3g2,mj2`。 |
| `media.format` | 完全な形式名。例: `QuickTime / MOV`。 |
| `media.start_seconds`, `media.end_seconds` | 秒単位の開始時刻と終了時刻。 |
| `media.duration_seconds` | 秒単位の再生時間。 |
| `media.width`, `media.height` | ピクセル単位の画像または動画の幅と高さ。 |
| `media.resolution` | ピクセル単位の画像または動画の解像度。例: `320x240`。 |
| `media.aspect_ratio` | アスペクト比。例: `4:3`。 |
| `media.frame_rate` | 1 秒あたりのフレーム数で表したフレームレート。 |
| `media.bit_rate` | 1 秒あたりのビット数で表したビットレート。 |
| `media.has_video`, `media.has_audio` | ファイルにそれぞれ動画トラックまたは音声トラックが含まれる場合は `true`。 |

`media.streams` 内の各オブジェクトは 1 つのトラックを表します。

| フィールド | 説明 |
| --- | --- |
| `media.streams[].index` | ファイル内のトラックインデックス。 |
| `media.streams[].type` | トラックタイプ。例: `audio`、`video`。 |
| `media.streams[].codec`, `media.streams[].profile` | トラックのコーデックとコーデックプロファイル。 |
| `media.streams[].language` | トラックの言語タグ。 |
| `media.streams[].start_seconds`, `media.streams[].end_seconds` | 秒単位のトラックの開始時刻と終了時刻。 |
| `media.streams[].duration_seconds` | 秒単位のトラックの再生時間。 |
| `media.streams[].width`, `media.streams[].height` | ピクセル単位のフレームの幅と高さ。 |
| `media.streams[].resolution` | ピクセル単位のフレーム解像度。例: `320x240`。 |
| `media.streams[].aspect_ratio` | フレームのアスペクト比。例: `4:3`。 |
| `media.streams[].frame_rate` | 1 秒あたりのフレーム数で表したフレームレート。 |
| `media.streams[].bit_rate` | 1 秒あたりのビット数で表したトラックのビットレート。 |
| `media.streams[].frames` | トラック内のフレーム数。 |
| `media.streams[].sample_rate` | ヘルツ単位の音声サンプルレート。 |
| `media.streams[].channels` | 音声チャンネル数。 |

ファイル内容から識別されたタイプは、`file_type` と `media.file_type` の両方に使用されます。たとえば、`video/mp4` として保存された音声のみの MP4 は、両方のフィールドで `audio` を報告します。

音声トラックを含む動画ファイルの JSON 例（一部のフィールドは省略）:

```json
{
  "path": "/media/clip.mp4",
  "size_bytes": 4096,
  "is_dir": false,
  "content_type": "video/mp4",
  "file_type": "video",
  "media": {
    "file_type": "video",
    "duration_seconds": 2.5,
    "width": 320,
    "height": 240,
    "streams": [
      {"index": 0, "type": "video", "codec": "h264", "width": 320, "height": 240},
      {"index": 1, "type": "audio", "codec": "aac", "sample_rate": 44100, "channels": 2}
    ]
  }
}
```

適用されないフィールド、または判定できないフィールドは省略されます。たとえば、上記の音声トラックには `width` または `height` フィールドがありません。省略されたフィールドは、測定値が 0 であることを意味しません。メディア以外のファイルには `media` オブジェクトはありません。TiDB Cloud Filesystem がメディア情報を判定できない場合も、このオブジェクトは省略されます。

## 関連ドキュメント {#related-documentation}

- [TiDB Cloud Filesystem CLI コマンドリファレンス](/ai/ti/reference/ti-filesystem.md)