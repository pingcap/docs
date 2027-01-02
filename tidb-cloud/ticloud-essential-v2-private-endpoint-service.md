---
title: ticloud essential-v2 private-endpoint service
summary: Learn how to get the Private Link service identifier for a TiDB Cloud Essential V2 instance before you create a private endpoint.
---

# ticloud essential-v2 private-endpoint service

Get the Private Link service information for a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 private-endpoint service [flags]
```

## Examples

Select an instance interactively and view the service information in JSON format.

```shell
ticloud essential-v2 private-endpoint service
```

Show the service information for a specified instance in a table.

```shell
ticloud essential-v2 private-endpoint service -c <instance-id> -o human
```

When the service is `ACTIVE`, use the service identifier (`serviceName` in the JSON output) to create an endpoint in your cloud account. If the output includes `availableZones`, choose a zone from that list. Then use the endpoint ID with [`ticloud essential-v2 private-endpoint bind`](/tidb-cloud/ticloud-essential-v2-private-endpoint-bind.md) to bind it to your instance.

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
