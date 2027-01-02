---
title: ticloud essential-v2 region
summary: Learn how to list available regions for TiDB Cloud Essential V2 and find the region ID for creating an instance with the TiDB Cloud CLI.
---

# ticloud essential-v2 region

List the regions available for TiDB Cloud Essential V2.

```shell
ticloud essential-v2 region [flags]
```

## Examples

List available regions and their cloud providers.

```shell
ticloud essential-v2 region
```

List available regions in JSON format.

```shell
ticloud essential-v2 region -o json
```

Use the value of `RegionID` in the table or `regionId` in the JSON output as the `--region` value for [`ticloud essential-v2 --create`](/tidb-cloud/ticloud-essential-v2-create.md).

## Flags

| Flag                | Description                                                                            | Required | Note                                                           |
| ------------------- | -------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------- |
| -o, --output string | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No       | The CLI returns JSON if the terminal does not support prompts. |
| -h, --help          | Shows help information for this command.                                               | No       |                                                                |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
