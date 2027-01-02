---
title: ticloud premium cmek principal
summary: Learn how to get the IAM principal for a customer-managed encryption key before creating a TiDB Cloud Premium instance on AWS or Alibaba Cloud.
---

# ticloud premium cmek principal

Get the IAM principal that TiDB Cloud needs to access a customer-managed encryption key (CMEK) for a Premium instance.

```shell
ticloud premium cmek principal [flags]
```

## Examples

Get the principal for the AWS region `aws-us-west-2` in JSON format.

```shell
ticloud premium cmek principal --region aws-us-west-2 -o json
```

Get the principal for a supported Alibaba Cloud region in JSON format.

```shell
ticloud premium cmek principal --region <alicloud-region-id> -o json
```

Before you create the instance, grant TiDB Cloud access to the key in your cloud provider's Key Management Service (KMS).

- On AWS, use `aws.accountId` to identify the principal and include `aws.externalId` in the key policy condition.
- On Alibaba Cloud, share the KMS instance with the account identified by `aliyun.accountId`, enable **Alibaba Cloud Gateway** for that account, and configure the key policy.

For more information, see [Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md#register-a-key).

When you run [`ticloud premium --create`](/tidb-cloud/ticloud-premium-create.md), specify the same region, `--encryption cmek`, and `--cmek-key-arn <key-arn>`. The CLI validates access to the key before creating the instance.

## Flags

| Flag                | Description                                                                            | Required | Note                                                                                        |
| ------------------- | -------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------- |
| -r, --region string | Specifies the target AWS or Alibaba Cloud region ID.                                   | Yes      | To find a region ID, use [`ticloud premium region`](/tidb-cloud/ticloud-premium-region.md). |
| -o, --output string | Specifies the output format (`human` by default). Valid values are `human` and `json`. | No       | The CLI returns JSON if the terminal does not support prompts.                              |
| -h, --help          | Shows help information for this command.                                               | No       |                                                                                             |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
