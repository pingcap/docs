---
title: ticloud premium password
summary: Learn how to reset the root password of a TiDB Cloud Premium instance at a hidden prompt or from a protected file with the TiDB Cloud CLI.
---

# ticloud premium password

Reset the password of the `root` SQL user for a TiDB Cloud Premium instance.

```shell
ticloud premium password [flags]
```

Use a password of 8 to 64 bytes. The `password` command does not accept `--password`. Avoid putting the password in your shell history.

## Examples

Select an instance interactively. Enter the new password twice at the hidden prompts.

```shell
ticloud premium password
```

Reset the password for a specified instance at the prompt.

```shell
ticloud premium password -c <instance-id>
```

In non-interactive mode, specify both `--cluster-id` and `--password-stdin` to read the new password from a protected file.

```shell
ticloud premium password -c <instance-id> --password-stdin < /path/to/password-file
```

To connect with the new password, use [`ticloud premium shell`](/tidb-cloud/ticloud-premium-shell.md).

## Flags

| Flag                    | Description                                                                              | Required    | Note                                                                                                                      |
| ----------------------- | ---------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string | Specifies the ID of the Premium instance.                                                | Conditional | Required with `--password-stdin`. Otherwise, you can select the instance interactively.                                   |
| --password-stdin        | Reads the new password from a file or pipe on standard input until the end of the input. | Conditional | Required in non-interactive mode with `--cluster-id`. The CLI removes one trailing LF or CRLF and rejects terminal input. |
| -h, --help              | Shows help information for this command.                                                 | No          |                                                                                                                           |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
