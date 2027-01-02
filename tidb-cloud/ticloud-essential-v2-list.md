---
title: ticloud essential-v2 --list
summary: Learn how to list TiDB Cloud Essential V2 instances in the TiDB Cloud CLI, view their status, and find the instance IDs to use in other commands.
---

# ticloud essential-v2 --list

List the TiDB Cloud Essential V2 instances you can access.

```shell
ticloud essential-v2 --list [flags]
```

## Examples

List Essential V2 instances in a table.

```shell
ticloud essential-v2 --list
```

List Essential V2 instances in JSON format.

```shell
ticloud essential-v2 --list -o json
```

Use the value of `ID` in the table or `tidbId` in the JSON output as the `--cluster-id` value for [`ticloud essential-v2 --describe`](/tidb-cloud/ticloud-essential-v2-describe.md).

## Flags

| Flag                | Description                                                                            | Required | Note                                                           |
| ------------------- | -------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------- |
| --list              | Lists the TiDB Cloud Essential V2 instances you can access.                            | Yes      | Use only one instance action flag per command.                 |
| -o, --output string | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No       | The CLI returns JSON if the terminal does not support prompts. |
| -h, --help          | Shows help information for this command.                                               | No       |                                                                |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
