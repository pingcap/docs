---
title: ti fs create-layer
summary: Create a layer in a file system.
---

# ti fs create-layer

Creates a layer for recording isolated changes over a file system base path. The service returns a generated layer ID.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs create-layer
  --base-root-path <string>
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

- `--base-root-path <string>`: Base root path in the file system. \[required]
- `--actor-id <string>`: Actor ID identifying the layer owner (for example, the agent name).
- `--dry-run`: Validate the request without applying changes.
- `--file-system-id <string>`: Select the file system. You can also set `TI_FS_FILE_SYSTEM_ID`.
- `--fs-token <string>`: Set the file system token. If omitted, the command uses the `TI_FS_TOKEN` environment variable. If neither is provided, the command uses the local token stored for the selected file system.
- `--help`: Display help information.
- `--layer-name <string>`: The name of the layer.
- `--tag <string>`: Set a layer tag in `key=value` format. To set multiple tags, repeat this option with a different key each time.
- `--ttl <string>`: Set the layer lifetime in seconds (for example, `300`) or as a duration (for example, `5m`). An integer must be zero or greater. A duration must be positive and equal a whole number of seconds.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Examples

- Create a layer:

    ```bash
    # Start an isolated writable view over the selected base root.
    ti fs create-layer --file-system-id <file-system-id> --base-root-path /workspace --layer-name agent-task
    ```

- Create a tagged layer with a one-hour lifetime:

    ```bash
    # Set the lifetime and attach task metadata.
    ti fs create-layer --file-system-id <file-system-id> --base-root-path /workspace --ttl 1h --tag task=review
    ```

## Related documentation

- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
