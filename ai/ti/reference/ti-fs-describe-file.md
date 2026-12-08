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

## Media metadata

> **Note:**
>
> Media metadata output is pending release in `ti`. It also requires a compatible bundled file system runtime. Older runtimes can omit these fields.

When available, the JSON result includes:

| Field | Description |
| --- | --- |
| `file_type` | The reported file classification. |
| `btime` | Creation time as Unix seconds. |
| `media.file_type` | The file classification determined by the media probe. |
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

Metadata that the probe does not report is omitted rather than represented as a measured zero. For example, audio files can omit dimensions, and images can omit duration. Text output summarizes available media and track information and shows `Probe type:` when `media.file_type` is non-empty and differs from the top-level `file_type`.

Use `--query` to select metadata for scripts:

```bash
ti fs describe-file --file-system-id "<file-system-id>" \
  --path /media/clip.mp4 \
  --query '{kind: file_type, tracks: media.streams[].type}'
```

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
