---
title: ti fs search-file-content
summary: Search file content in a file system.
---

# ti fs search-file-content

Searches file content in the base file system. The command alias is `ti fs grep`.

To search within a layer, [mount the layer](/tidb-cloud-filesystem/manage-filesystem-layers.md#mount-a-writable-layer) and use local tools.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs search-file-content
  --pattern <string>
  [--file-system-id <string>]
  [--fs-token <string>]
  [--help]
  [--limit <int32>]
  [--path <string>]
  [--version]
```

## Options

- `--pattern <string>`: Text query used for full-text and, when configured, semantic search over extracted file content and descriptions. The value is not a regular expression or glob. \[required]
- `--file-system-id <string>`: Select the file system. You can also set `TI_FS_FILE_SYSTEM_ID`.
- `--fs-token <string>`: Set the file system token. If omitted, the command uses the `TI_FS_TOKEN` environment variable. If neither is provided, the command uses the local token stored for the selected file system.
- `--help`: Display help information.
- `--limit <int32>`: Maximum number of search results; 0 uses the service default.
- `--path <string>`: File path prefix to be searched. \[default: /]
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Examples

- Search base file system content:

    ```bash
    # Find matching text under a remote directory and limit the result count.
    ti fs search-file-content --file-system-id <file-system-id> --path /workspace --pattern "TODO" --limit 50
    ```

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
