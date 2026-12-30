---
title: ti fs refresh-file-system-token
summary: Rotate one file system token and return its replacement plaintext once.
---

# ti fs refresh-file-system-token

Rotates the supplied owner or scoped file system token and returns its replacement value once. The token ID and permissions stay unchanged. By default, the previous value stops working after authentication changes propagate, which can take approximately 10 seconds. Use `--grace` to keep the old token value usable while you update applications to use the new value.

> **Warning:**
>
> Refresh is not idempotent. If the request succeeds but you do not receive the response, do not retry with the old token. Generate another token and update applications to use it instead.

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
- `--ttl <duration>`: Set a new positive lifetime in whole seconds, up to 365 days for an owner token or seven days (`168h`) for a scoped token. If omitted, the service preserves the previous lifetime period, capped at seven days for scoped tokens.
- `--dry-run`: Validate token selection, region, TTL, and known local mount conflicts without rotating the token.
- `--help`: Display help information.
- `--version`: Display version information.
- `--grace <duration>`: Keep the previous value valid for a non-negative duration in whole seconds, up to 24 hours. Omit it or set `0s` for no grace period. The service shortens the window to the earlier of the old and new token expiration times. Negative values, sub-second values, and values above 24 hours are rejected locally.

For options shared by all commands, see [Global options](/ai/ti/reference/ti-cli-reference.md#global-options).

`--dry-run` validates the requested grace period without rotating the token. It includes a `rotation_grace` check only if `--grace` is greater than `0s`.

## Examples

For mounted file systems, stop writers, close open files, and successfully unmount before refreshing their token. Mount again with the new value afterward. A grace period does not update credentials inside a running mount.

- Request five minutes to update applications to use the new token:

    ```bash
    # Inject the current TI_FS_TOKEN from a secret manager before running this command.
    refresh_result=$(mktemp "${TMPDIR:-/tmp}/ti-refreshed-token.XXXXXX") &&
    TI_REGION_CODE="aws-us-east-1" \
    ti fs refresh-file-system-token --grace 5m > "$refresh_result"
    ```

    `mktemp` creates a fresh file accessible only to your user. Use the `fs_token` saved in `$refresh_result` to [update applications during the grace period](#update-applications-during-the-grace-period). After saving the new token in your credential store, remove the temporary file.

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

    Save the `fs_token` from `$refresh_result` in your secret manager and update the credentials used by your applications. Then remove the temporary file.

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

## Output

The JSON output from `ti fs refresh-file-system-token` contains the new token value in `fs_token`. The following fields tell you how long applications can continue using the old value:

| Field | Description |
| --- | --- |
| `grace_seconds` | Actual grace period in seconds. It can be shorter than requested if either token expires sooner. `0` means the old value has no grace period. |
| `previous_expires_at` | Time when the old value stops working. Omitted when `grace_seconds` is `0`. |

When refreshing a locally stored token, `ti` automatically updates the local credential. If you supply the token through `TI_FS_TOKEN` or `--fs-token`, you must update that source yourself. The command does not update an external secret manager or credentials held by other applications.

## Update applications during the grace period

During the grace period, applications can use either the old or new token value with the same permissions. Complete these steps before the `previous_expires_at` deadline returned by the refresh command:

1. Save the new `fs_token` in your secret manager or application credential store.
2. Update each application, script, or CI job that uses the old token. For example, replace its `TI_FS_TOKEN` value. Restart processes that read credentials only at startup.
3. Verify that these applications can access their required paths with the new value. After the deadline, the old value no longer works.

Use the new value for subsequent refresh commands. During the grace period, refreshing with the old value fails with `token refresh conflict`. Wait until applications have switched to the new value before refreshing again: another refresh invalidates the older value retained by the first grace period.

The old value stops working automatically at `previous_expires_at`. Do not run `delete-file-system-token` to retire it: both values share the same token ID, so this would also revoke the new value. Disabling the token also blocks both values before the deadline. Authentication changes can take approximately 10 seconds to propagate.

## Related documentation

- [`ti fs generate-file-system-token`](/ai/ti/reference/ti-fs-generate-file-system-token.md)
- [Troubleshoot TiDB Cloud CLI](/ai/ti/reference/ti-troubleshooting.md)
