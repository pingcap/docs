---
title: ticloud essential-v2 shell
summary: Learn how to connect to a TiDB Cloud Essential V2 instance with the TiDB Cloud CLI using a public or private endpoint and a SQL user account.
---

# ticloud essential-v2 shell

Connect to a TiDB Cloud Essential V2 instance through a public or private endpoint.

```shell
ticloud essential-v2 shell [flags]
```

For a public connection, enable the [public endpoint](/tidb-cloud/ticloud-essential-v2-public-endpoint-enable.md) and allow your client IP address. For a private connection, configure networking and DNS first. You need permission to read private endpoints. Use [`ticloud essential-v2 private-endpoint list`](/tidb-cloud/ticloud-essential-v2-private-endpoint-list.md) to check your connections.

## Examples

Select an instance and a SQL user interactively.

```shell
ticloud essential-v2 shell
```

Connect to a specified instance through its public endpoint as `root`. Enter the password at the hidden prompt.

```shell
ticloud essential-v2 shell -c <instance-id>
```

Connect as an existing SQL user and read the password from a protected file.

```shell
ticloud essential-v2 shell -c <instance-id> -u app_user --password-file /path/to/password-file
```

Select an instance interactively and connect through a private endpoint.

```shell
ticloud essential-v2 shell --connection-type private-endpoint
```

Connect to a specified instance with a single available private address.

```shell
ticloud essential-v2 shell -c <instance-id> --connection-type private-endpoint
```

If multiple private addresses are available, the CLI prompts you to select one in interactive mode. When you specify `--cluster-id`, use `--endpoint` to select an address returned by TiDB Cloud.

```shell
ticloud essential-v2 shell -c <instance-id> --connection-type private-endpoint --endpoint <host>:<port>
```

The CLI verifies the TLS certificate and never falls back from a private connection to a public endpoint. Private address discovery and the initial private connection each have a 30-second timeout.

## Flags

In a terminal that supports prompts, omit both `--password` and `--password-file` to enter the password at a hidden prompt. These two flags are mutually exclusive.

| Flag                     | Description                                                                                                   | Required    | Note                                                                                                                         |
| ------------------------ | ------------------------------------------------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------------- |
| -c, --cluster-id string  | Specifies the ID of the Essential V2 instance.                                                                | Conditional | Required with `--user`, `--password`, or `--password-file`. Otherwise, you can select the instance interactively.            |
| -u, --user string        | Specifies the SQL user name.                                                                                  | No          | The default is `root`.                                                                                                       |
| --password string        | Specifies the SQL password.                                                                                   | No          | Command-line arguments can appear in shell history and process listings. Use the hidden prompt or `--password-file` instead. |
| --password-file string   | Reads the SQL password from a protected regular file of up to 1 MiB. The CLI removes one trailing LF or CRLF. | Conditional | Required when the terminal does not support prompts. The password file must be separate from the SQL input.                  |
| --connection-type string | Specifies the connection type.                                                                                | Conditional | Valid values are `public` (default) and `private-endpoint`. With `--endpoint`, specify `--connection-type private-endpoint`. |
| --endpoint string        | Selects a private address in the format `host:port`.                                                          | Conditional | Required with `--cluster-id` if multiple private addresses are available. Use a host and port returned by TiDB Cloud.        |
| -h, --help               | Shows help information for this command.                                                                      | No          |                                                                                                                              |

## Inherited flags

| Flag                 | Description                                                                                          | Required | Note                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------- |
| --no-color           | Disables color in output.                                                                            | No       | In interactive mode, some components might still use color. |
| -P, --profile string | Specifies the active [user profile](/tidb-cloud/cli-reference.md#user-profile) used in this command. | No       |                                                             |
| -D, --debug          | Enables debug mode.                                                                                  | No       |                                                             |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
