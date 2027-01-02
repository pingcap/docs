---
title: ticloud essential-v2 --update
summary: Learn how to rename a TiDB Cloud Essential V2 instance, change its RCU limit, or set a baseline for Elastic mode using the TiDB Cloud CLI.
---

# ticloud essential-v2 --update

Update the name or capacity of a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 --update [flags]
```

## Examples

Rename the instance without changing its capacity.

```shell
ticloud essential-v2 --update -c <instance-id> --display-name essential-demo-new
```

Set the maximum number of Request Capacity Units (RCUs) to 4000.

```shell
ticloud essential-v2 --update -c <instance-id> --max-rcu 4000
```

Set a guaranteed baseline of 2000 RCUs in Elastic mode.

```shell
ticloud essential-v2 --update -c <instance-id> --baseline-rcu 2000
```

After the CLI accepts the request, use [`ticloud essential-v2 --describe`](/tidb-cloud/ticloud-essential-v2-describe.md) to check the new settings and wait for the instance state to return to `ACTIVE`.

## Flags

Specify at least one of `--display-name`, `--max-rcu`, and `--baseline-rcu`. You can specify only one capacity flag. Use a positive integer supported by your service plan. Changes to the capacity mode are subject to service restrictions.

| Flag                      | Description                                                                            | Required    | Note                                                                                                   |
| ------------------------- | -------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------ |
| --update                  | Updates the name or capacity of a TiDB Cloud Essential V2 instance.                    | Yes         | Use only one instance action flag per command.                                                         |
| -c, --cluster-id string   | Specifies the ID of the Essential V2 instance.                                         | Yes         | To get the instance ID, use [`ticloud essential-v2 --list`](/tidb-cloud/ticloud-essential-v2-list.md). |
| -n, --display-name string | Specifies the new instance name.                                                       | Conditional | Use 4 to 64 ASCII letters, digits, or hyphens. Start and end with a letter or digit.                   |
| --max-rcu int             | Sets the maximum number of RCUs and selects `MAX_RCU` mode.                            | Conditional | Replaces the existing Elastic baseline.                                                                |
| --baseline-rcu int        | Sets the guaranteed number of RCUs and selects `ELASTIC` mode.                         | Conditional | Essential V2 supports only `2000`. Replaces the existing maximum RCU setting.                          |
| -o, --output string       | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                                |
| -h, --help                | Shows help information for this command.                                               | No          |                                                                                                        |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
