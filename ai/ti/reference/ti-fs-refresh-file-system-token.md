---
title: ti fs refresh-file-system-token
summary: Rotate one file system token and return its replacement plaintext once.
---

# ti fs refresh-file-system-token

Rotates the supplied owner or scoped file system token and returns its replacement value once. The token ID and permissions stay unchanged. By default, the previous value stops working after authentication changes propagate, which can take approximately 10 seconds. Use `--grace` to request a limited overlap while you distribute the replacement.

> **Note:**
>
> The `--grace` option and the output fields `grace_seconds` and `previous_expires_at` are pending release. Check `ti fs refresh-file-system-token --help` for support in your CLI build.

> **Warning:**
>
> Refresh is not idempotent. If the request succeeds but you do not receive the response, do not retry with the old token. Generate and distribute a replacement token instead.

> **Note:**
>
> TiDB Cloud CLI (`ti`) is currently in public preview. Its features and command-line interface are subject to change without notice.

## Syntax

```text
ti fs refresh-file-system-token
  [--file-system-id <string>]
  [--fs-token <string>]
  [--ttl <duration>]
  [--grace <duration>]
  [--dry-run]
  [--help]
  [--version]
```

## Options

- `--file-system-id <string>`: Assert the file system ID decoded from a supplied token. This option is required when loading a locally selected token.
- `--fs-token <string>`: Supply the current token. Prefer `TI_FS_TOKEN` to avoid shell history and process-list exposure. Defaults to `TI_FS_TOKEN`, then the selected local credential.
- `--ttl <duration>`: Set a new positive lifetime in whole seconds, up to 365 days. Omit it to preserve the previous lifetime period.
- `--dry-run`: Validate token selection, region, TTL, and known local mount conflicts without rotating the token.
- `--help`: Display help information.
- `--version`: Display version information.
- `--grace <duration>`: Keep the previous value valid for a non-negative duration in whole seconds, up to 24 hours. Omit it or set `0s` for no grace period. The service shortens the window to the earlier of the old and new token expiration times. Negative values, sub-second values, and values above 24 hours are rejected locally.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

When `--grace` is supplied, `--dry-run` validates the grace period and includes a `rotation_grace` check without rotating the token.

## Examples

- Allow five minutes to distribute a replacement token:

    ```bash
    # Inject the current TI_FS_TOKEN from a secret manager before running this command.
    refresh_result=$(mktemp "${TMPDIR:-/tmp}/ti-refreshed-token.XXXXXX") &&
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token --grace 5m > "$refresh_result"
    ```

    `mktemp` creates a fresh file accessible only to your user. Save the `fs_token` from `$refresh_result` in your secret manager and update consumers before `previous_expires_at`, if a grace period was granted. Then remove the temporary file. The CLI does not update an external secret manager or the calling shell's `TI_FS_TOKEN`.

- Refresh the selected local credential:

    ```bash
    # ti atomically replaces the local credential after receiving the new token.
    ti fs refresh-file-system-token --file-system-id "<file-system-id>"
    ```

- Refresh a token supplied by a secret manager:

    ```bash
    # Read the current token without echoing it or storing it in shell history.
    printf 'Current FS token: ' >&2
    read -r -s TI_FS_TOKEN
    printf '\n' >&2
    export TI_FS_TOKEN

    # Capture the one-time replacement in a fresh private file.
    refresh_result=$(mktemp "${TMPDIR:-/tmp}/ti-refreshed-token.XXXXXX") &&
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token > "$refresh_result"
    unset TI_FS_TOKEN
    ```

    Store the `fs_token` from `$refresh_result` in your secret manager, update consumers, and remove the temporary file.

- Change the token lifetime during refresh:

    ```bash
    # Read the current token without echoing it or storing it in shell history.
    printf 'Current FS token: ' >&2
    read -r -s TI_FS_TOKEN
    printf '\n' >&2
    export TI_FS_TOKEN

    # Rotate the token and set its new lifetime to 30 days.
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token --ttl 720h
    unset TI_FS_TOKEN
    ```

## Grace period behavior

The result reports the granted `grace_seconds`, which can be shorter than requested. A zero value means there is no overlap; `previous_expires_at` is omitted in that case.

During the grace period, the previous token value can still authorize its permitted operations. The following restrictions apply:

- The previous value cannot refresh itself. Attempts return HTTP 409.
- Each refresh can keep at most one previous value. Refreshing A to B and then B to C invalidates A, even if its original grace period has not ended. B uses the grace period granted by the second refresh.
- Disabling or revoking the token invalidates both the current and previous values, even before the grace period ends.

A grace period does not bypass active local mount checks or replace credentials inside running mounts. Stop writers and unmount known local mounts before rotating their token. Coordinate replacement and remounting on other machines before the window closes.

Do not delete the token ID to retire only the old value: both values share that ID, so deletion revokes the replacement too. Let the grace period expire.

## Related documentation

- [`ti fs generate-file-system-token`](/ai/ti/reference/ti-fs-generate-file-system-token.md)
- [Troubleshoot TiDB Cloud CLI](/ai/ti/reference/ti-troubleshooting.md)
