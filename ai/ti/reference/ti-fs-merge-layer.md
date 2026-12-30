---
title: ti fs merge-layer
summary: Merge a file system layer.
---

# ti fs merge-layer

Merges all changes from the selected layer into the base file system, even when the layer is a child layer. If a conflict occurs, the command returns an error.

On success, the JSON output includes `layer_id`, `status`, and `applied_paths` (the number of paths updated). If your script parses the path count from `commit-layer`, use `applied_paths` instead of `applied` starting with v0.2.12.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs merge-layer
  (--layer-id <string> | --layer-ref <string>)
  [--dry-run]
  [--file-system-id <string>]
  [--fs-token <string>]
  [--help]
  [--version]
```

## Options

- `--layer-id <string>`: Layer ID.
- `--dry-run`: Validate the request without applying changes.
- `--layer-ref <string>`: Layer ID, unique name, or tag reference. Specify exactly one of `--layer-id` and `--layer-ref`.
- `--file-system-id <string>`: Select the file system. You can also set `TI_FS_FILE_SYSTEM_ID`.
- `--fs-token <string>`: Set the file system token. If omitted, the command uses the `TI_FS_TOKEN` environment variable. If neither is provided, the command uses the local token stored for the selected file system.
- `--help`: Display help information.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Examples

- Merge a layer:

    ```bash
    # Apply the selected layer's changes to its base file system view.
    ti fs merge-layer --file-system-id <file-system-id> --layer-id "<layer-id>"
    ```

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
