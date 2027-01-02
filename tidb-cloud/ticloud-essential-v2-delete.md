---
title: ticloud essential-v2 --delete
summary: Learn how to delete a TiDB Cloud Essential V2 instance with the TiDB Cloud CLI and confirm its name at the prompt or in a script.
---

# ticloud essential-v2 --delete

Delete a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 --delete [flags]
```

> **Warning:**
>
> This operation permanently deletes the instance. Use [`ticloud essential-v2 --describe`](/tidb-cloud/ticloud-essential-v2-describe.md) to verify the instance ID and name before you proceed.

## Examples

Enter the exact instance name when prompted to confirm the deletion.

```shell
ticloud essential-v2 --delete -c <instance-id>
```

To delete the instance in non-interactive mode, provide its current name. The CLI checks that the name matches the specified ID.

```shell
ticloud essential-v2 --delete -c <instance-id> --confirm-name "<instance-name>"
```

## Flags

In non-interactive mode, specify `--confirm-name` or `--force`. Use `--confirm-name` to guard against deleting the wrong instance.

| Flag                    | Description                                                             | Required    | Note                                                                                                             |
| ----------------------- | ----------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------- |
| --delete                | Deletes a TiDB Cloud Essential V2 instance.                             | Yes         | Use only one instance action flag per command.                                                                   |
| -c, --cluster-id string | Specifies the ID of the Essential V2 instance.                          | Yes         | To get the instance ID, use [`ticloud essential-v2 --list`](/tidb-cloud/ticloud-essential-v2-list.md).           |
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
