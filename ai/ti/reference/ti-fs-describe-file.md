---
title: ti fs describe-file
summary: Describe a file in a file system.
---

# ti fs describe-file

Describes metadata for one remote path. The command alias is `ti fs stat`.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs describe-file
  --path <string>
  [--file-system-id <string>]
  [--fs-token <string>]
  [--help]
  [--version]
```

## Options

- `--path <string>`: File or directory path in the file system. \[required]
- `--file-system-id <string>`: Select the file system. You can also set `TI_FS_FILE_SYSTEM_ID`.
- `--fs-token <string>`: Set the file system token. If omitted, the command uses the `TI_FS_TOKEN` environment variable. If neither is provided, the command uses the local token stored for the selected file system.
- `--help`: Display help information.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Examples

- Describe a remote file:

    ```bash
    # Inspect file size, metadata, tags, and revision information.
    ti fs describe-file --file-system-id <file-system-id> --path /reports/report.md
    ```

- Select media duration and track codecs for a script:

    ```bash
    ti fs describe-file --file-system-id "<file-system-id>" \
      --path /media/clip.mp4 \
      --query '{duration_seconds: media.duration_seconds, codecs: media.streams[].codec}'
    ```

## Output

The command returns file or directory metadata as JSON by default. Use `--output text` for a readable summary. Media files can also include a `media` object with container and track information.

### Common metadata

Every result includes `path`, `size_bytes`, and `is_dir`. Other metadata fields are included when applicable. The main fields are:

| Field | Description |
| --- | --- |
| `path` | Remote file or directory path. |
| `size_bytes` | Size in bytes. |
| `is_dir` | `true` for a directory; `false` for a file. |
| `revision` | Revision number. |
| `mtime` | Modification time as Unix seconds. |
| `btime` | Creation time as Unix seconds. |
| `content_type` | Stored MIME content type, such as `text/plain` or `video/mp4`. |
| `file_type` | Classification derived from `content_type`: `image`, `audio`, `video`, `document`, `archive`, or `other`. |
| `mode`, `has_mode` | Numeric POSIX mode bits and an indicator that mode metadata is available. |
| `resource_id` | Resource identifier. |
| `nlink` | Number of hard links. |
| `tags` | File tags as key-value pairs. |
| `semantic_text` | Extracted text or a generated content description. |

Example JSON for a non-media file (some fields omitted):

```json
{
  "path": "/reports/report.md",
  "size_bytes": 23,
  "is_dir": false,
  "content_type": "text/markdown",
  "file_type": "document"
}
```

### Media metadata

Images, audio, and video files return the same common metadata. When media probing succeeds, the result also includes a `media` object with the following fields:

| Field | Description |
| --- | --- |
| `media.file_type` | File classification determined by inspecting media content and tracks. |
| `media.container` | Container format name. |
| `media.duration_seconds` | Duration in seconds. |
| `media.width`, `media.height` | Image or video dimensions in pixels. |
| `media.aspect_ratio` | Aspect ratio, such as `4:3`. |
| `media.frame_rate` | Frame rate in frames per second. |
| `media.bit_rate` | Bit rate in bits per second. |
| `media.streams[].type` | Track type, such as `audio` or `video`. |
| `media.streams[].codec`, `media.streams[].profile` | Track codec and codec profile. |
| `media.streams[].language` | Track language tag. |
| `media.streams[].sample_rate` | Audio sample rate in hertz. |
| `media.streams[].channels` | Number of audio channels. |

`file_type` and `media.file_type` can differ. For example, a `video/mp4` file containing only audio tracks can have `file_type: video` and `media.file_type: audio`. Text output shows `Probe type:` when `media.file_type` is present and differs from `file_type`.

Example JSON for a video file with an audio track (some fields omitted):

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

Fields that do not apply or cannot be determined are omitted. For example, the audio track above has no `width` or `height` fields. An omitted field does not represent a measured value of zero. The `media` object is omitted for non-media files or when probing is unavailable or fails.

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
