---
title: ticloud premium public-endpoint disable
summary: Learn how to disable the public endpoint of a TiDB Cloud Premium instance with the TiDB Cloud CLI, interactively or in a script.
---

# ticloud premium public-endpoint disable

Disable the public endpoint of a TiDB Cloud Premium instance.

```shell
ticloud premium public-endpoint disable [flags]
```

> **Warning:**
>
> Disabling the public endpoint prevents new public connections to the instance.

## Examples

Select the instance interactively and enter `yes` to confirm.

```shell
ticloud premium public-endpoint disable
```

Disable the public endpoint of a specified instance without a prompt.

```shell
ticloud premium public-endpoint disable -c <instance-id> --force
```

The request is asynchronous. Use [`ticloud premium --describe`](/tidb-cloud/ticloud-premium-describe.md) to check whether `endpoints` still contains an entry with `connectionType` set to `PUBLIC`. To confirm that public access is disabled, check **Public Endpoint** on the **Networking** page in the TiDB Cloud console.

To restore public access, use [`ticloud premium public-endpoint enable`](/tidb-cloud/ticloud-premium-public-endpoint-enable.md).

## Flags

| Flag                    | Description                                                                            | Required    | Note                                                                                              |
| ----------------------- | -------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string | Specifies the ID of the Premium instance.                                              | Conditional | Required in non-interactive mode. In interactive mode, you can select the instance at the prompt. |
| --force                 | Skips the confirmation prompt.                                                         | Conditional | Required in non-interactive mode.                                                                 |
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
