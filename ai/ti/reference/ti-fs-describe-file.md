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

The command returns file or directory metadata as JSON by default. Media files can also include a `media` object with container and track information.

Use `--output text` for a readable summary. When available, `File type:` shows the file type and `Created:` shows the creation time (`btime`) in RFC 3339 format (UTC). For media files, `Media:` summarizes the file and `Tracks:` lists details for each track, such as the codec, resolution, and frame rate.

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
| `file_type` | File type identified from the file contents when possible; otherwise, determined from the stored content type or file extension. Values: `image`, `audio`, `video`, `document`, `archive`, or `other`. |
| `mode`, `has_mode` | Numeric POSIX mode bits and an indicator that mode metadata is available. |
| `resource_id` | Resource identifier. |
| `nlink` | Number of hard links. |
| `tags` | File tags as key-value pairs. |
| `semantic_text` | Extracted text or a generated content description. |
| `degraded` | If `true`, the returned metadata might be incomplete. |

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

TiDB Cloud Filesystem checks the contents of image, audio, and video files to identify their format and tracks. When the check succeeds, the CLI displays the returned information in a `media` object alongside the common metadata:

| Field | Description |
| --- | --- |
| `media.file_type` | File type identified from the media contents. |
| `media.container` | Short name or aliases for the container format, such as `mov,mp4,m4a,3gp,3g2,mj2`. |
| `media.format` | Full format name, such as `QuickTime / MOV`. |
| `media.start_seconds`, `media.end_seconds` | Start and end times in seconds. |
| `media.duration_seconds` | Duration in seconds. |
| `media.width`, `media.height` | Image or video dimensions in pixels. |
| `media.resolution` | Image or video resolution in pixels, such as `320x240`. |
| `media.aspect_ratio` | Aspect ratio, such as `4:3`. |
| `media.frame_rate` | Frame rate in frames per second. |
| `media.bit_rate` | Bit rate in bits per second. |
| `media.has_video`, `media.has_audio` | `true` if the file contains a video or audio track, respectively. |

Each object in `media.streams` describes one track.

| Field | Description |
| --- | --- |
| `media.streams[].index` | Track index in the file. |
| `media.streams[].type` | Track type, such as `audio` or `video`. |
| `media.streams[].codec`, `media.streams[].profile` | Track codec and codec profile. |
| `media.streams[].language` | Track language tag. |
| `media.streams[].start_seconds`, `media.streams[].end_seconds` | Track start and end times in seconds. |
| `media.streams[].duration_seconds` | Track duration in seconds. |
| `media.streams[].width`, `media.streams[].height` | Frame dimensions in pixels. |
| `media.streams[].resolution` | Frame resolution in pixels, such as `320x240`. |
| `media.streams[].aspect_ratio` | Frame aspect ratio, such as `4:3`. |
| `media.streams[].frame_rate` | Frame rate in frames per second. |
| `media.streams[].bit_rate` | Track bit rate in bits per second. |
| `media.streams[].frames` | Number of frames in the track. |
| `media.streams[].sample_rate` | Audio sample rate in hertz. |
| `media.streams[].channels` | Number of audio channels. |

The type identified from the file contents is used for both `file_type` and `media.file_type`. For example, an audio-only MP4 stored as `video/mp4` reports `audio` in both fields.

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

Fields that do not apply or cannot be determined are omitted. For example, the audio track above has no `width` or `height` fields. An omitted field does not represent a measured value of zero. Non-media files have no `media` object. The object is also omitted when TiDB Cloud Filesystem cannot determine the media information.

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
