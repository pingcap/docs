---
title: ticloud essential-v2 private-endpoint bind
summary: Learn how to bind an existing cloud endpoint to a TiDB Cloud Essential V2 instance and check the connection status with the TiDB Cloud CLI.
---

# ticloud essential-v2 private-endpoint bind

Bind an existing private endpoint in your cloud account to a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 private-endpoint bind [flags]
```

Before binding, wait for the instance and its Private Link service to be `ACTIVE`. Use [`ticloud essential-v2 private-endpoint service`](/tidb-cloud/ticloud-essential-v2-private-endpoint-service.md) to get the service information and create the endpoint in your cloud account. Availability depends on the service plan, cloud provider, and region.

## Examples

Bind an AWS endpoint. Replace `<endpoint-id>` with the endpoint ID that starts with `vpce-`.

```shell
ticloud essential-v2 private-endpoint bind -c <instance-id> --endpoint-id <endpoint-id>
```

Bind an Alibaba Cloud endpoint and specify its default domain name.

```shell
ticloud essential-v2 private-endpoint bind -c <instance-id> --endpoint-id <endpoint-id> --private-domain-name <domain-name>
```

Binding is asynchronous. Use [`ticloud essential-v2 private-endpoint list`](/tidb-cloud/ticloud-essential-v2-private-endpoint-list.md) to get the connection ID, then use [`ticloud essential-v2 private-endpoint describe`](/tidb-cloud/ticloud-essential-v2-private-endpoint-describe.md) to check readiness. If the request times out, check the connection before you retry.

## Flags

| Flag                         | Description                                                                           | Required    | Note                                                                                                             |
| ---------------------------- | ------------------------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string      | Specifies the ID of the Essential V2 instance.                                        | Conditional | Required in non-interactive mode. In interactive mode, you can select the instance at the prompt.                |
| --endpoint-id string         | Specifies the ID of the existing endpoint in your cloud account.                      | Yes         |                                                                                                                  |
| --private-domain-name string | Specifies the private domain name of the endpoint.                                    | No          | For Alibaba Cloud, use the default domain name of the endpoint. Without it, the connection can remain `PENDING`. |
| --private-ip-address string  | Specifies the private IPv4 address of the endpoint in your virtual network.           | Conditional | Required only for Azure endpoints. Azure is [unavailable for Essential](/tidb-cloud/features.md).                |
| -o, --output string          | Specifies the output format (`json` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                                          |
| -h, --help                   | Shows help information for this command.                                              | No          |                                                                                                                  |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
