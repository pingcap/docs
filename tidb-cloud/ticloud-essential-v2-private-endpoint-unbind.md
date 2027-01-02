---
title: ticloud essential-v2 private-endpoint unbind
summary: Learn how to unbind a private endpoint from a TiDB Cloud Essential V2 instance and verify removal with the TiDB Cloud CLI.
---

# ticloud essential-v2 private-endpoint unbind

Unbind a private endpoint from a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 private-endpoint unbind [flags]
```

Before you unbind the endpoint, make sure the instance and its Private Link service are both `ACTIVE`.

> **Warning:**
>
> Unbinding interrupts traffic through this connection. The endpoint remains in your cloud account.

## Examples

Unbind a connection and enter `yes` when prompted.

```shell
ticloud essential-v2 private-endpoint unbind -c <instance-id> --connection-id <connection-id>
```

Unbind a connection in non-interactive mode.

```shell
ticloud essential-v2 private-endpoint unbind -c <instance-id> --connection-id <connection-id> --force
```

The request completes asynchronously. Use [`ticloud essential-v2 private-endpoint list`](/tidb-cloud/ticloud-essential-v2-private-endpoint-list.md) to verify that the connection no longer appears in the list.

## Flags

| Flag                    | Description                                                                           | Required    | Note                                                                                                                                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string | Specifies the ID of the Essential V2 instance.                                        | Conditional | Required in non-interactive mode. In interactive mode, you can select the instance at the prompt.                                                                                                    |
| --connection-id string  | Specifies the TiDB Cloud connection ID.                                               | Yes         | Use `privateEndpointConnectionId` from [`ticloud essential-v2 private-endpoint list`](/tidb-cloud/ticloud-essential-v2-private-endpoint-list.md). The cloud provider assigns a separate endpoint ID. |
| --force                 | Skips the confirmation prompt.                                                        | Conditional | Required in non-interactive mode.                                                                                                                                                                    |
| -o, --output string     | Specifies the output format (`json` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                                                                                                                              |
| -h, --help              | Shows help information for this command.                                              | No          |                                                                                                                                                                                                      |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
