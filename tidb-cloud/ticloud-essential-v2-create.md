---
title: ticloud essential-v2 --create
summary: Learn how to create a TiDB Cloud Essential V2 instance with the TiDB Cloud CLI and set its project, region, capacity, and encryption options.
---

# ticloud essential-v2 --create

Create a TiDB Cloud Essential V2 instance.

```shell
ticloud essential-v2 --create [flags]
```

Use [`ticloud essential-v2 region`](/tidb-cloud/ticloud-essential-v2-region.md) to find a region for your instance. If you omit both `--project-id` and `--project-name`, the CLI uses the default TiDB X project.

## Examples

Create an Essential V2 instance with a maximum of 2000 Request Capacity Units (RCUs) in the default project.

```shell
ticloud essential-v2 --create --display-name essential-demo --region aws-us-west-2 --max-rcu 2000
```

Create an Essential V2 instance in Elastic mode in a specified project. Replace `<project-id>` with the project ID.

```shell
ticloud essential-v2 --create --project-id <project-id> --display-name essential-demo --region aws-us-west-2 --baseline-rcu 2000
```

Select a project by name and enable dual-layer encryption with the TiDB Cloud default key.

```shell
ticloud essential-v2 --create --project-name "<project-name>" --display-name essential-demo --region aws-us-west-2 --max-rcu 2000 --encryption default-key -o json
```

To check the status of the new instance, use [`ticloud essential-v2 --describe`](/tidb-cloud/ticloud-essential-v2-describe.md) with the instance ID from the confirmation message. If you used `--create` with `-o json`, use the value of `tidbId` in the JSON output.

If the request times out, use [`ticloud essential-v2 --list`](/tidb-cloud/ticloud-essential-v2-list.md) before you retry to avoid creating a duplicate instance.

## Flags

Specify either `--max-rcu` or `--baseline-rcu`. These flags are mutually exclusive. Each takes a positive integer and has no default value.

| Flag                      | Description                                                                            | Required    | Note                                                                                                        |
| ------------------------- | -------------------------------------------------------------------------------------- | ----------- | ----------------------------------------------------------------------------------------------------------- |
| --create                  | Creates a TiDB Cloud Essential V2 instance.                                            | Yes         | Use only one instance action flag per command.                                                              |
| -n, --display-name string | Specifies the name of the instance to create.                                          | Yes         | Use 4 to 64 ASCII letters, digits, or hyphens. Start and end with a letter or digit.                        |
| -r, --region string       | Specifies the region ID.                                                               | Yes         | To list available regions, use [`ticloud essential-v2 region`](/tidb-cloud/ticloud-essential-v2-region.md). |
| -p, --project-id string   | Specifies the positive decimal ID of the project.                                      | No          | To get the project ID, use [`ticloud project list`](/tidb-cloud/ticloud-project-list.md).                   |
| --project-name string     | Specifies the exact, case-sensitive project name.                                      | No          | The name must match exactly one project you can access. You cannot use it with `--project-id`.              |
| --max-rcu int             | Sets the maximum number of RCUs.                                                       | Conditional | The default minimum is 2000 RCUs. The limit can vary by organization.                                       |
| --baseline-rcu int        | Sets the guaranteed baseline number of RCUs in Elastic mode.                           | Conditional | Essential V2 supports only `2000`.                                                                          |
| --encryption string       | Specifies the dual-layer encryption option.                                            | No          | Use `none` (default) to disable dual-layer encryption or `default-key` to use the TiDB Cloud default key.   |
| -o, --output string       | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                                     |
| -h, --help                | Shows help information for this command.                                               | No          |                                                                                                             |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
