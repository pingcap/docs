---
title: ticloud premium --delete
summary: Learn how to delete a TiDB Cloud Premium instance with the TiDB Cloud CLI and confirm its name at the prompt or in a script.
---

# ticloud premium --delete

Delete a TiDB Cloud Premium instance.

```shell
ticloud premium --delete [flags]
```

> **Warning:**
>
> This operation permanently deletes the instance. Use [`ticloud premium --describe`](/tidb-cloud/ticloud-premium-describe.md) to verify the instance ID and name before you proceed.

## Examples

Enter the exact instance name when prompted to confirm the deletion.

```shell
ticloud premium --delete -c <instance-id>
```

To delete the instance in non-interactive mode, provide its current name. The CLI checks that the name matches the specified ID.

```shell
ticloud premium --delete -c <instance-id> --confirm-name "<instance-name>"
```

## Flags

In non-interactive mode, specify `--confirm-name` or `--force`. Use `--confirm-name` to guard against deleting the wrong instance.

| Flag                    | Description                                                             | Required    | Note                                                                                                             |
| ----------------------- | ----------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------- |
| --delete                | Deletes a TiDB Cloud Premium instance.                                  | Yes         | Use only one instance action flag per command.                                                                   |
| -c, --cluster-id string | Specifies the ID of the Premium instance.                               | Yes         | To get the instance ID, use [`ticloud premium --list`](/tidb-cloud/ticloud-premium-list.md).                     |
| --confirm-name string   | Specifies the exact, case-sensitive instance name and skips the prompt. | Conditional | Required in non-interactive mode unless you specify `--force`. The CLI always checks the name if you provide it. |
| --force                 | Skips the interactive confirmation.                                     | Conditional | Required in non-interactive mode if you omit `--confirm-name`. In that case, the CLI skips the name check.       |
| -h, --help              | Shows help information for this command.                                | No          |                                                                                                                  |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
