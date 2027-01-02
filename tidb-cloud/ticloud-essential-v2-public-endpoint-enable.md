---
title: ticloud essential-v2 public-endpoint enable
summary: Learn how to enable the public endpoint of a TiDB Cloud Essential V2 instance with the TiDB Cloud CLI and check that it is ready for connections.
---

# ticloud essential-v2 public-endpoint enable

Enable the public endpoint of a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 public-endpoint enable [flags]
```

Enabling the public endpoint preserves the IP allowlist. Add your client IP address to the allowlist in the TiDB Cloud console before you connect.

## Examples

Select the instance interactively.

```shell
ticloud essential-v2 public-endpoint enable
```

Enable the public endpoint of a specified instance and show the setting in JSON format.

```shell
ticloud essential-v2 public-endpoint enable -c <instance-id> -o json
```

Use [`ticloud essential-v2 --describe`](/tidb-cloud/ticloud-essential-v2-describe.md) to check the `PUBLIC` endpoint. When the endpoint is ready, connect with [`ticloud essential-v2 shell`](/tidb-cloud/ticloud-essential-v2-shell.md).

## Flags

| Flag                    | Description                                                                            | Required    | Note                                                                                              |
| ----------------------- | -------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string | Specifies the ID of the Essential V2 instance.                                         | Conditional | Required in non-interactive mode. In interactive mode, you can select the instance at the prompt. |
| -o, --output string     | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                           |
| -h, --help              | Shows help information for this command.                                               | No          |                                                                                                   |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
