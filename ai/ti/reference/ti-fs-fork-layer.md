---
title: ti fs fork-layer
summary: Fork a copy-on-write child layer in a file system.
---

# ti fs fork-layer

Creates a writable child layer from the current state of a parent layer. Changes to the child layer do not modify the parent layer.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs fork-layer
  --parent-layer-ref <string>
  [--actor-id <string>]
  [--dry-run]
  [--file-system-id <string>]
  [--fs-token <string>]
  [--help]
  [--layer-name <string>]
  [--tag <string>]
  [--ttl <string>]
  [--version]
```

## Options

- `--parent-layer-ref <string>`: Parent layer ID, unique name, or [tag reference](/ai/ti/reference/ti-filesystem.md#layer-references). \[required]
- `--actor-id <string>`: Actor ID identifying the child owner.
- `--dry-run`: Validate the request without applying changes.
- `--file-system-id <string>`: Select the file system. You can also set `TI_FS_FILE_SYSTEM_ID`.
- `--fs-token <string>`: Set the file system token. If omitted, the command uses the `TI_FS_TOKEN` environment variable. If neither is provided, the command uses the local token stored for the selected file system.
- `--help`: Display help information.
- `--layer-name <string>`: Human-readable child layer name.
- `--tag <string>`: Set a layer tag in `key=value` format. To set multiple tags, repeat this option with a different key each time.
- `--ttl <string>`: Set the layer lifetime in seconds (for example, `300`) or as a duration (for example, `5m`). An integer must be zero or greater. A duration must be positive and equal a whole number of seconds.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Examples

- Fork a child layer from the current state of its parent:

    ```bash
    # Create an independent writable layer for the experiment.
    ti fs fork-layer --file-system-id <file-system-id> --parent-layer-ref research-base --layer-name experiment-a --actor-id agent-a
    ```

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
- [`ti fs mount-file-system`](/ai/ti/reference/ti-fs-mount-file-system.md)
