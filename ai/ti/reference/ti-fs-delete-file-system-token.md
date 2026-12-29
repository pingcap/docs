---
title: ti fs delete-file-system-token
summary: Permanently revoke a file system token so it can no longer authenticate.
---

# ti fs delete-file-system-token

Permanently revokes a file system token. The token stops authenticating after the change propagates and no longer appears in list results. An owner token can revoke either token kind in the same file system; a scoped token cannot use this command.

Revoking an owner token also revokes the scoped tokens it issued, including disabled ones. Revoking any owner token in the same file system also revokes older scoped tokens with no recorded issuer.

Revoking an owner token does not affect scoped tokens created in the TiDB Cloud console or with TiDB Cloud API credentials. To revoke these scoped tokens, delete them separately.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs delete-file-system-token
  --token-id <string>
  [--file-system-id <string>]
  [--fs-token <string>]
  [--dry-run]
  [--help]
  [--version]
```

## Options

- `--file-system-id <string>`: Specify the file system that owns the token. Required when using TiDB Cloud API credentials; optional when an owner token supplies the ID.
- `--token-id <string>`: Specify the immutable token ID returned by the list command. This option is required.
- `--fs-token <string>`: Authorize the request with a file system owner token. If omitted, the command uses the `TI_FS_TOKEN` environment variable. If neither is provided, the command requires TiDB Cloud API credentials and `--file-system-id`. It does not automatically use a locally stored owner token.
- `--dry-run`: Validate credentials, identifiers, and known local mount conflicts without revoking the token.
- `--help`: Display help information.
- `--version`: Display version information.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

## Examples

- Revoke an old token after validating its replacement:

    ```bash
    # Revocation is permanent; use disable first when you need a reversible rollout.
    ti fs delete-file-system-token \
      --file-system-id "<file-system-id>" \
      --token-id "<old-token-id>"
    ```

- Revoke a token by using an owner token:

    ```bash
    # The owner token identifies the file system; use the immutable ID of the token being revoked.
    TI_FS_TOKEN="<owner-fs-token>" ti fs delete-file-system-token \
      --token-id "<old-token-id>"
    ```

## Related documentation

- [Token-management authorization](/ai/ti/reference/ti-filesystem.md#token-management-authorization)
- [`ti fs generate-file-system-token`](/ai/ti/reference/ti-fs-generate-file-system-token.md)
- [`ti fs disable-file-system-token`](/ai/ti/reference/ti-fs-disable-file-system-token.md)
