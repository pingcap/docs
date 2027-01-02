---
title: ticloud premium --create
summary: Learn how to create a TiDB Cloud Premium instance with the TiDB Cloud CLI and set its project, region, capacity, and encryption options.
---

# ticloud premium --create

Create a TiDB Cloud Premium instance.

```shell
ticloud premium --create [flags]
```

Use [`ticloud premium region`](/tidb-cloud/ticloud-premium-region.md) to find a region for your instance. If you omit both `--project-id` and `--project-name`, the CLI uses the default TiDB X project.

## Examples

Create a Premium instance with a maximum of 5000 Request Capacity Units (RCUs) in the default project.

```shell
ticloud premium --create --display-name premium-demo --region aws-us-west-2 --max-rcu 5000
```

Create a Premium instance in Elastic mode in a specified project. Replace `<project-id>` with the project ID.

```shell
ticloud premium --create --project-id <project-id> --display-name premium-demo --region aws-us-west-2 --baseline-rcu 5000
```

Select a project by name and enable dual-layer encryption with the TiDB Cloud default key.

```shell
ticloud premium --create --project-name "<project-name>" --display-name premium-demo --region aws-us-west-2 --max-rcu 5000 --encryption default-key -o json
```

To use a customer-managed key, first get the IAM principal with [`ticloud premium cmek principal`](/tidb-cloud/ticloud-premium-cmek-principal.md). Follow the authorization steps in [Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md#register-a-key) for AWS or Alibaba Cloud. Then specify the key ARN when you create the instance.

```shell
ticloud premium --create --display-name premium-demo --region aws-us-west-2 --max-rcu 5000 --encryption cmek --cmek-key-arn <key-arn>
```

To check the status of the new instance, use [`ticloud premium --describe`](/tidb-cloud/ticloud-premium-describe.md) with the instance ID from the confirmation message. If you used `--create` with `-o json`, use the value of `tidbId` in the JSON output.

If the request times out, use [`ticloud premium --list`](/tidb-cloud/ticloud-premium-list.md) before you retry to avoid creating a duplicate instance.

## Flags

Specify either `--max-rcu` or `--baseline-rcu`. These flags are mutually exclusive. Each takes a positive integer and has no default value.

| Flag                      | Description                                                                            | Required    | Note                                                                                                                                                                       |
| ------------------------- | -------------------------------------------------------------------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| --create                  | Creates a TiDB Cloud Premium instance.                                                 | Yes         | Use only one instance action flag per command.                                                                                                                             |
| -n, --display-name string | Specifies the name of the instance to create.                                          | Yes         | Use 4 to 64 ASCII letters, digits, or hyphens. Start and end with a letter or digit.                                                                                       |
| -r, --region string       | Specifies the region ID.                                                               | Yes         | To list available regions, use [`ticloud premium region`](/tidb-cloud/ticloud-premium-region.md).                                                                          |
| -p, --project-id string   | Specifies the positive decimal ID of the project.                                      | No          | To get the project ID, use [`ticloud project list`](/tidb-cloud/ticloud-project-list.md).                                                                                  |
| --project-name string     | Specifies the exact, case-sensitive project name.                                      | No          | The name must match exactly one project you can access. You cannot use it with `--project-id`.                                                                             |
| --max-rcu int             | Sets the maximum number of RCUs.                                                       | Conditional | The default minimum is 5,000 RCUs. The limit can vary by organization. Specify a multiple of 100.                                                                          |
| --baseline-rcu int        | Sets the guaranteed baseline number of RCUs in Elastic mode.                           | Conditional | Valid values are `5000`, `12500`, and `50000`.                                                                                                                             |
| --encryption string       | Specifies the dual-layer encryption option.                                            | Conditional | Use `none` (default) to disable dual-layer encryption or `default-key` to use the TiDB Cloud default key. With `--cmek-key-arn`, you must specify `--encryption cmek`.     |
| --cmek-key-arn string     | Specifies the ARN of the AWS or Alibaba Cloud KMS key.                                 | Conditional | Required only for `--encryption cmek`. Omit this flag for other encryption options. The key must match the cloud provider and region of the instance.                      |
| -o, --output string       | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No          | To get the complete result, use `json`.                                                                                                                                    |
| -h, --help                | Shows help information for this command.                                               | No          |                                                                                                                                                                            |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
