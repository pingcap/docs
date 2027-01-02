---
title: TiDB Cloud CLI (ticloud) Reference (PREVIEW)
summary: Explore ticloud commands and flags for managing TiDB Cloud Starter, Essential, Essential V2, and Premium instances from your terminal.
---

# TiDB Cloud CLI (ticloud) Reference (PREVIEW)

> **Note:**
>
> TiDB Cloud currently provides two CLIs with different scopes: [`ti`](https://github.com/tidbcloud/ti-cli) and [`ticloud`](https://github.com/tidbcloud/tidbcloud-cli).
>
> - `ti` is recommended for new automation workflows with TiDB Cloud Starter when it supports the operations you need. You can also use `ti` to manage file systems in TiDB Cloud Filesystem. To get started, see [TiDB Cloud CLI (`ti`) Quick Start](/ai/ti/ti-quick-start.md).
> - Use `ticloud` to manage TiDB Cloud Essential and Premium instances. You can also use `ticloud` for operations that [`ti`](/ai/ti/ti-overview.md) does not yet support, such as importing and exporting data on {{{ .starter }}} instances.
>
> For more information about when to use `ti` or `ticloud`, see [Differences between `ti` and `ticloud`](/ai/ti/ti-overview.md#differences-between-ti-and-ticloud).

Use the `ticloud` command-line interface (CLI) to manage TiDB Cloud instances from your terminal. Choose the command for your instance based on its plan and TiDB version.

- Use `ticloud serverless` for {{{ .starter }}} instances and Essential instances running TiDB v8.5.3 or earlier.
- Use `ticloud essential-v2` for Essential instances running TiDB `CLOUD.202603.x` or later (Essential V2).
- Use `ticloud premium` for Premium instances.

> **Note:**
>
> The `ticloud` CLI is currently in public preview and does not support TiDB Cloud Dedicated clusters.

## Before you begin

[Set up your TiDB Cloud CLI environment](/tidb-cloud/get-started-with-cli.md) and log in to TiDB Cloud or create a user profile.

## Commands available

The following table lists the commands available for the TiDB Cloud CLI.

To use the `ticloud` CLI in your terminal, run `ticloud [command] [subcommand] [flags]`. If you are using [TiUP](https://docs.pingcap.com/tidb/stable/tiup-overview), use `tiup cloud [command] [subcommand] [flags]` instead.

For `essential-v2` and `premium`, use one action flag per command to create, list, describe, update, or delete instances. For example, `ticloud premium --list` lists instances and `ticloud premium region` lists regions. You can use `essential` as an alias for `essential-v2`.

| Command               | Subcommand or action flag                                             | Description                                    |
|-----------------------|-----------------------------------------------------------------------|------------------------------------------------|
| auth                  | login, logout, whoami                                                 | Login and logout                               |
| serverless (alias: s) | create, delete, describe, list, update, spending-limit, region, shell | Manage {{{ .starter }}} or {{{ .essential }}} instance          |
| serverless branch     | create, delete, describe, list, shell                                 | Manage branches for your {{{ .starter }}} or {{{ .essential }}} instance          |
| serverless import     | cancel, describe, list, start                                         | Manage import tasks for your {{{ .starter }}} or {{{ .essential }}} instance      |
| serverless export     | create, describe, list, cancel, download                              | Manage export tasks for your {{{ .starter }}} or {{{ .essential }}} instance      |
| serverless sql-user   | create, list, delete, update                                          | Manage SQL users for your {{{ .starter }}} or {{{ .essential }}} instance         |
| serverless audit-log  | config, describe, filter-rule (alias: filter), download                                    | Manage [database audit logging](/tidb-cloud/essential-database-audit-logging.md) for your {{{ .essential }}} instance (available upon request) |
| essential-v2 | [`--create`](/tidb-cloud/ticloud-essential-v2-create.md), [`--delete`](/tidb-cloud/ticloud-essential-v2-delete.md), [`--describe`](/tidb-cloud/ticloud-essential-v2-describe.md), [`--list`](/tidb-cloud/ticloud-essential-v2-list.md), [`--update`](/tidb-cloud/ticloud-essential-v2-update.md), [`region`](/tidb-cloud/ticloud-essential-v2-region.md), [`password`](/tidb-cloud/ticloud-essential-v2-password.md), [`shell`](/tidb-cloud/ticloud-essential-v2-shell.md) | Manage Essential V2 instances |
| essential-v2 public-endpoint | [`enable`](/tidb-cloud/ticloud-essential-v2-public-endpoint-enable.md), [`disable`](/tidb-cloud/ticloud-essential-v2-public-endpoint-disable.md) | Manage public access to Essential V2 instances |
| essential-v2 private-endpoint | [`service`](/tidb-cloud/ticloud-essential-v2-private-endpoint-service.md), [`bind`](/tidb-cloud/ticloud-essential-v2-private-endpoint-bind.md), [`list`](/tidb-cloud/ticloud-essential-v2-private-endpoint-list.md), [`describe`](/tidb-cloud/ticloud-essential-v2-private-endpoint-describe.md), [`unbind`](/tidb-cloud/ticloud-essential-v2-private-endpoint-unbind.md) | Manage private endpoint connections for Essential V2 instances |
| premium | [`--create`](/tidb-cloud/ticloud-premium-create.md), [`--delete`](/tidb-cloud/ticloud-premium-delete.md), [`--describe`](/tidb-cloud/ticloud-premium-describe.md), [`--list`](/tidb-cloud/ticloud-premium-list.md), [`--update`](/tidb-cloud/ticloud-premium-update.md), [`region`](/tidb-cloud/ticloud-premium-region.md), [`password`](/tidb-cloud/ticloud-premium-password.md), [`shell`](/tidb-cloud/ticloud-premium-shell.md) | Manage Premium instances |
| premium public-endpoint | [`enable`](/tidb-cloud/ticloud-premium-public-endpoint-enable.md), [`disable`](/tidb-cloud/ticloud-premium-public-endpoint-disable.md) | Manage public access to Premium instances |
| premium private-endpoint | [`service`](/tidb-cloud/ticloud-premium-private-endpoint-service.md), [`bind`](/tidb-cloud/ticloud-premium-private-endpoint-bind.md), [`list`](/tidb-cloud/ticloud-premium-private-endpoint-list.md), [`describe`](/tidb-cloud/ticloud-premium-private-endpoint-describe.md), [`unbind`](/tidb-cloud/ticloud-premium-private-endpoint-unbind.md) | Manage private endpoint connections for Premium instances |
| premium cmek | [`principal`](/tidb-cloud/ticloud-premium-cmek-principal.md) | Get the IAM principal for a customer-managed encryption key |
| completion            | bash, fish, powershell, zsh                                           | Generate completion script for specified shell |
| config                | create, delete, describe, edit, list, set, use                        | Configure user profiles                        |
| project               | list                                                                  | Manage projects                                |
| upgrade               | -                                                                     | Update the CLI to the latest version           |
| help                  | auth, config, serverless, essential-v2, premium, project, upgrade, help, completion | View help for any command                      |

## Command modes

The TiDB Cloud CLI provides two modes for some commands for easy use:

- Interactive mode

    You can run a command without flags (such as `ticloud config create`), and the CLI prompts you for input.

- Non-interactive mode

    You must provide all arguments and flags that are required when running a command, such as `ticloud config create --profile-name <profile-name> --public-key <public-key> --private-key <private-key>`.

## User profile

For the TiDB Cloud CLI, a user profile is a collection of properties associated with a user, including the profile name, public key, private key, and OAuth token. To use TiDB Cloud CLI, you must have a user profile.

### Create a user profile with TiDB Cloud API key

Use [`ticloud config create`](/tidb-cloud/ticloud-config-create.md) to create a user profile.

### Create a user profile with OAuth token

Use [`ticloud auth login`](/tidb-cloud/ticloud-auth-login.md) to assign OAuth token to the current profile. If no profiles exist, a profile named `default` will be created automatically.

> **Note:**
>
> In the preceding two methods, the TiDB Cloud API key takes precedence over the OAuth token. If both are available in the current profile, the API key will be used.

### List all user profiles

Use [`ticloud config list`](/tidb-cloud/ticloud-config-list.md) to list all user profiles.

An example output is as follows:

```
Profile Name
default (active)
dev
staging
```

In this example output, the user profile `default` is currently active.

### Describe a user profile

Use [`ticloud config describe`](/tidb-cloud/ticloud-config-describe.md) to get the properties of a user profile.

An example output is as follows:

```json
{
  "private-key": "xxxxxxx-xxx-xxxxx-xxx-xxxxx",
  "public-key": "Uxxxxxxx"
}
```

### Set properties in a user profile

Use [`ticloud config set`](/tidb-cloud/ticloud-config-set.md) to set properties in a user profile.

### Switch to another user profile

Use [`ticloud config use`](/tidb-cloud/ticloud-config-use.md) to switch to another user profile.

An example output is as follows:

```
Current profile has been changed to default
```

### Edit the config file

Use [`ticloud config edit`](/tidb-cloud/ticloud-config-edit.md) to open the configuration file for editing.

### Delete a user profile

Use [`ticloud config delete`](/tidb-cloud/ticloud-config-delete.md) to delete a user profile.

## Global flags

The following table lists the global flags for the TiDB Cloud CLI.

| Flag                 | Description                                             | Required | Note                                                                                                             |
|----------------------|---------------------------------------------------------|----------|------------------------------------------------------------------------------------------------------------------|
| --no-color           | Disables color in output.                               | No       | Only works in non-interactive mode. In interactive mode, disabling color might not work with some UI components. |
| -P, --profile string | Specifies the active user profile used in this command. | No       | Works in both non-interactive and interactive modes.                                                             |
| -D, --debug          | Enable debug mode                                       | No       | Works in both non-interactive and interactive modes.                                                          |

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
