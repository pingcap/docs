---
title: ticloud essential-v2 private-endpoint list
summary: Learn how to list all private endpoint connections for a TiDB Cloud Essential V2 instance and find the connection IDs and addresses with the CLI.
---

# ticloud essential-v2 private-endpoint list

List all private endpoint connections for a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 private-endpoint list [flags]
```

## Examples

Select an instance interactively and list its connections.

```shell
ticloud essential-v2 private-endpoint list
```

List connections for a specified instance in JSON format.

```shell
ticloud essential-v2 private-endpoint list -c <instance-id> -o json
```

Show the connection IDs, endpoint IDs, states, hosts, and ports in a table.

```shell
ticloud essential-v2 private-endpoint list -c <instance-id> -o human
```

The CLI retrieves all pages automatically. To inspect a connection, use `privateEndpointConnectionId` from the JSON output as the `--connection-id` value for [`ticloud essential-v2 private-endpoint describe`](/tidb-cloud/ticloud-essential-v2-private-endpoint-describe.md).

## Flags

| Flag                    | Description                                                                           | Required    | Note                                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string | Specifies the ID of the Essential V2 instance.                                        | Conditional | Required in non-interactive mode. In interactive mode, you can select the instance at the prompt. |
| -o, --output string     | Specifies the output format (`json` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                           |
| -h, --help              | Shows help information for this command.                                              | No          |                                                                                                   |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
