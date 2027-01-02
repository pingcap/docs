---
title: ticloud essential-v2 --describe
summary: Learn how to view the status, capacity settings, and endpoint information of a TiDB Cloud Essential V2 instance in JSON using the TiDB Cloud CLI.
---

# ticloud essential-v2 --describe

Get information about a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 --describe [flags]
```

## Examples

View the instance details in JSON format.

```shell
ticloud essential-v2 --describe -c <instance-id>
```

Check `state` to see whether the instance is `ACTIVE`. For an instance in `MAX_RCU` mode, check `maxRcu`. For an instance in `ELASTIC` mode, check `baselineRcu`.

## Flags

| Flag                    | Description                                                | Required | Note                                                                                                   |
| ----------------------- | ---------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------ |
| --describe              | Gets information about a TiDB Cloud Essential V2 instance. | Yes      | Use only one instance action flag per command.                                                         |
| -c, --cluster-id string | Specifies the ID of the Essential V2 instance.             | Yes      | To get the instance ID, use [`ticloud essential-v2 --list`](/tidb-cloud/ticloud-essential-v2-list.md). |
| -o, --output string     | Specifies the output format.                               | No       | The only supported value is `json` (default).                                                          |
| -h, --help              | Shows help information for this command.                   | No       |                                                                                                        |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
