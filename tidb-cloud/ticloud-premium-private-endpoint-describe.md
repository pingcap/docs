---
title: ticloud premium private-endpoint describe
summary: Learn how to check the state, host, and port of a private endpoint connection for a TiDB Cloud Premium instance using the TiDB Cloud CLI.
---

# ticloud premium private-endpoint describe

Get information about a private endpoint connection for a TiDB Cloud Premium instance.

```shell
ticloud premium private-endpoint describe [flags]
```

## Examples

Check a connection by its TiDB Cloud connection ID and view the result in JSON format.

```shell
ticloud premium private-endpoint describe -c <instance-id> --connection-id <connection-id> -o json
```

Before you connect with [`ticloud premium shell`](/tidb-cloud/ticloud-premium-shell.md), wait until both `endpointState` and `privateLinkServiceState` are `ACTIVE` and the response includes `host` and `port`. If the connection fails, check the `message` field.

## Flags

| Flag                    | Description                                                                           | Required    | Note                                                                                                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| -c, --cluster-id string | Specifies the ID of the Premium instance.                                             | Conditional | Required in non-interactive mode. In interactive mode, you can select the instance at the prompt.                                                                                          |
| --connection-id string  | Specifies the TiDB Cloud connection ID.                                               | Yes         | Use `privateEndpointConnectionId` from [`ticloud premium private-endpoint list`](/tidb-cloud/ticloud-premium-private-endpoint-list.md). The cloud provider assigns a separate endpoint ID. |
| -o, --output string     | Specifies the output format (`json` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                                                                                                                    |
| -h, --help              | Shows help information for this command.                                              | No          |                                                                                                                                                                                            |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
