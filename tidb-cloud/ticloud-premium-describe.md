---
title: ticloud premium --describe
summary: Learn how to view the status, capacity settings, and endpoint information of a TiDB Cloud Premium instance in JSON using the TiDB Cloud CLI.
---

# ticloud premium --describe

Get information about a TiDB Cloud Premium instance.

```shell
ticloud premium --describe [flags]
```

## Examples

View the instance details in JSON format.

```shell
ticloud premium --describe -c <instance-id>
```

Check `state` to see whether the instance is `ACTIVE`. For an instance in `MAX_RCU` mode, check `maxRcu`. For an instance in `ELASTIC` mode, check `baselineRcu`.

## Flags

| Flag                    | Description                                           | Required | Note                                                                                         |
| ----------------------- | ----------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------- |
| --describe              | Gets information about a TiDB Cloud Premium instance. | Yes      | Use only one instance action flag per command.                                               |
| -c, --cluster-id string | Specifies the ID of the Premium instance.             | Yes      | To get the instance ID, use [`ticloud premium --list`](/tidb-cloud/ticloud-premium-list.md). |
| -o, --output string     | Specifies the output format.                          | No       | The only supported value is `json` (default).                                                |
| -h, --help              | Shows help information for this command.              | No       |                                                                                              |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
