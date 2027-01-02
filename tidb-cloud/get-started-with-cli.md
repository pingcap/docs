---
title: TiDB Cloud CLI (`ticloud`) Quick Start
summary: Learn how to install ticloud, create TiDB Cloud instances, and connect to Essential V2 and Premium instances through public or private endpoints.
---

# TiDB Cloud CLI (`ticloud`) Quick Start

> **Note:**
>
> TiDB Cloud currently provides two CLIs with different scopes: [`ti`](https://github.com/tidbcloud/ti-cli) and [`ticloud`](https://github.com/tidbcloud/tidbcloud-cli).
>
> - `ti` is recommended for new automation workflows with TiDB Cloud Starter when it supports the operations you need. You can also use `ti` to manage file systems in TiDB Cloud Filesystem. To get started, see [TiDB Cloud CLI (`ti`) Quick Start](/ai/ti/ti-quick-start.md).
> - Use `ticloud` to manage TiDB Cloud Essential and Premium instances. You can also use `ticloud` for operations that [`ti`](/ai/ti/ti-overview.md) does not yet support, such as importing and exporting data on {{{ .starter }}} instances.
>
> For more information about when to use `ti` or `ticloud`, see [Differences between `ti` and `ticloud`](/ai/ti/ti-overview.md#differences-between-ti-and-ticloud).

Use the [`ticloud` command-line interface (CLI)](https://github.com/tidbcloud/tidbcloud-cli) to manage TiDB Cloud instances from your terminal.

- Use `ticloud serverless` for {{{ .starter }}} instances and Essential instances running TiDB v8.5.3 or earlier.
- Use `ticloud essential-v2` for Essential instances running TiDB `CLOUD.202603.x` or later (Essential V2).
- Use `ticloud premium` for Premium instances.

> **Note:**
>
> The `ticloud` CLI is currently in public preview.

## Before you begin

- Have a TiDB Cloud account. If you do not have one, [sign up for a free trial](https://tidbcloud.com/free-trial).

## Installation

<SimpleTab>
<div label="macOS/Linux">

For macOS or Linux, you can install `ticloud` using any of the following methods:

- Install via script (recommended)

    ```shell
    curl https://raw.githubusercontent.com/tidbcloud/tidbcloud-cli/main/install.sh | sh
    ```

- Install via [TiUP](https://tiup.io/)

    ```shell
    tiup install cloud
    ```

- Install manually

    Download the pre-compiled binaries from the [releases](https://github.com/tidbcloud/tidbcloud-cli/releases/latest) page and copy them to your desired location for installation.

- Install in GitHub Actions

    To set up `ticloud` in GitHub Action, use [`setup-tidbcloud-cli`](https://github.com/tidbcloud/setup-tidbcloud-cli).

Install the MySQL command-line client if you do not have it. You can install it via your package manager:

- Debian-based distributions:

    ```shell
    sudo apt-get install mysql-client
    ```

- RPM-based distributions:

    ```shell
    sudo yum install mysql
    ```

- macOS:

  ```shell
  brew install mysql-client
  ```

</div>

<div label="Windows">

For Windows, you can install `ticloud` using either of the following methods:

- Install manually

    Download the pre-compiled binaries from the [releases](https://github.com/tidbcloud/tidbcloud-cli/releases/latest) page and copy them to the desired location for installation.

- Install in GitHub Actions

    To set up `ticloud` in GitHub Actions, use [`setup-tidbcloud-cli`](https://github.com/tidbcloud/setup-tidbcloud-cli).

Install the MySQL command-line client if you do not have it. You can refer to the instructions in [MySQL Installer for Windows](https://dev.mysql.com/doc/refman/8.0/en/mysql-installer.html) for the installation. To launch `ticloud connect` on Windows, you need to have the directory containing `mysql.exe` in the PATH environment variable.

</div>
</SimpleTab>

## Quick start

> **Note:**
>
> If you use TiUP, you can use `tiup cloud` instead of `ticloud`.

After you configure the CLI, follow the steps for [{{{ .starter }}}](#create-a-starter-instance), [Essential V2](#manage-an-essential-v2-instance), or [Premium](#manage-a-premium-instance).

### Create a user profile or log into TiDB Cloud

Before you create an instance, create a user profile or log in to TiDB Cloud.

- Create a user profile with your [TiDB Cloud API key](https://docs.pingcap.com/tidbcloud/api/v1beta#section/Authentication/API-Key-Management):

    ```shell
    ticloud config create
    ```

    > **Warning:**
    >
    > The profile name **MUST NOT** contain `.`.

- Log into TiDB Cloud with authentication:

    ```shell
    ticloud auth login
    ```

    After successful login, an OAuth token will be assigned to the current profile. If no profiles exist, the token will be assigned to a profile named `default`.

> **Note:**
>
> In the preceding two methods, the TiDB Cloud API key takes precedence over the OAuth token. If both are available, the API key will be used.

## Use the TiDB Cloud CLI

View all commands available:

```shell
ticloud --help
```

Check the installed CLI version.

```shell
ticloud version
```

If you installed the CLI using TiUP, run `tiup update cloud`. On Windows, manually install the latest version from the [releases](https://github.com/tidbcloud/tidbcloud-cli/releases/latest) page.

If you installed the CLI on macOS or Linux without TiUP, run the following command to upgrade to the latest version.

```shell
ticloud upgrade
```

### Create a {{{ .starter }}} instance {#create-a-starter-instance}

To create a {{{ .starter }}} instance, enter the following command, and then follow the CLI prompts to provide the required information:

```shell
ticloud serverless create
```

### Manage an Essential V2 instance

#### Create the instance

List the regions available for Essential V2.

```shell
ticloud essential-v2 region -o json
```

Choose **one** of the following examples. Replace `PROJECT_ID` with the numeric ID from [`ticloud project list`](/tidb-cloud/ticloud-project-list.md) or `PROJECT_NAME` with the exact project name. Use a region ID from the preceding command.

Create an instance with a maximum of 2000 Request Capacity Units (RCUs).

```shell
ticloud essential-v2 --create --project-id PROJECT_ID --display-name essential-demo \
  --region aws-ap-northeast-1 --max-rcu 2000 -o json
```

Alternatively, select the project by name and enable dual-layer encryption with the TiDB Cloud default key.

```shell
ticloud essential-v2 --create --project-name "PROJECT_NAME" --display-name essential-demo \
  --region aws-ap-northeast-1 --max-rcu 2000 --encryption default-key -o json
```

In Elastic Mode, Essential V2 uses a fixed baseline of 2,000 RCUs. To select this mode, specify `--baseline-rcu 2000`.

```shell
ticloud essential-v2 --create --project-id PROJECT_ID --display-name essential-demo \
  --region aws-ap-northeast-1 --baseline-rcu 2000 -o json
```

In the following commands, replace `ESSENTIAL_ID` with the `tidbId` returned by `--create`. Wait until `state` is `ACTIVE`. If creation times out, use `--list` to check whether the instance already exists before you retry.

```shell
ticloud essential-v2 --list -o json
ticloud essential-v2 --describe -c ESSENTIAL_ID -o json
```

#### Update the instance

Rename the instance without changing its capacity.

```shell
ticloud essential-v2 --update -c ESSENTIAL_ID --display-name essential-demo-new -o json
```

To set the maximum to 4000 RCUs, use `--max-rcu`. This selects `MAX_RCU` mode and replaces any existing baseline.

```shell
ticloud essential-v2 --update -c ESSENTIAL_ID --max-rcu 4000 -o json
ticloud essential-v2 --describe -c ESSENTIAL_ID -o json
```

Check that `capacityMode` is `MAX_RCU`, `maxRcu` is `4000`, and `state` is `ACTIVE`. For more information about capacity changes, see [`ticloud essential-v2 --update`](/tidb-cloud/ticloud-essential-v2-update.md).

#### Set the root password

Enter the new SQL password twice at the hidden prompts. Use a password of 8 to 64 bytes.

```shell
ticloud essential-v2 password -c ESSENTIAL_ID
```

For automation, read the password from a protected file. The `password` command accepts `--password-stdin` and reads to the end of the input. Avoid putting passwords in your shell history.

```shell
ticloud essential-v2 password -c ESSENTIAL_ID --password-stdin < /path/to/password-file
```

#### Connect through a public endpoint

If you only need private access, skip this step. Otherwise, add your client IP address to the IP allowlist in the TiDB Cloud console. Enable public access and check the `PUBLIC` endpoint.

```shell
ticloud essential-v2 public-endpoint enable -c ESSENTIAL_ID
ticloud essential-v2 --describe -c ESSENTIAL_ID -o json
```

When the endpoint is ready, connect as `root` and enter your password at the prompt. To connect as an existing SQL user, add `-u app_user`.

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID
```

Run `SELECT 1;` to check the connection. Enter `\q` to exit.

#### Connect through a private endpoint

If you already have an active connection, skip to `private-endpoint list`. Otherwise, get the Private Link service information for your instance.

```shell
ticloud essential-v2 private-endpoint service -c ESSENTIAL_ID -o json
```

Wait for the instance and its Private Link service to be `ACTIVE`. Use the service identifier (`serviceName`) to create a private endpoint in your cloud account. If the response includes `availableZones`, choose a zone from that list. Replace `CLOUD_ENDPOINT_ID` with the ID assigned by your cloud provider.

For Alibaba Cloud, add `--private-domain-name PRIVATE_DOMAIN_NAME` with the default domain name of the endpoint. For more information, see [`ticloud essential-v2 private-endpoint bind`](/tidb-cloud/ticloud-essential-v2-private-endpoint-bind.md).

```shell
ticloud essential-v2 private-endpoint bind -c ESSENTIAL_ID --endpoint-id CLOUD_ENDPOINT_ID -o json
```

List connections. The CLI retrieves all pages automatically.

```shell
ticloud essential-v2 private-endpoint list -c ESSENTIAL_ID -o json
```

Replace `CONNECTION_ID` with the `privateEndpointConnectionId` from the list. This ID is different from `CLOUD_ENDPOINT_ID`. Check the connection status.

```shell
ticloud essential-v2 private-endpoint describe -c ESSENTIAL_ID --connection-id CONNECTION_ID -o json
```

Wait until `endpointState` and `privateLinkServiceState` are both `ACTIVE` and the response includes `host` and `port`. If the connection fails, check `message`. Configure routing, security rules, and DNS in your network before you connect.

If only one private address is available, run the following command.

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID --connection-type private-endpoint
```

If multiple private addresses are available and you specify `-c`, you must also specify `--endpoint`. Replace `PRIVATE_HOST` and `4000` with the host and port of the connection you want to use.

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID --connection-type private-endpoint --endpoint PRIVATE_HOST:4000
```

#### Clean up

In non-interactive mode, both `private-endpoint unbind` and `public-endpoint disable` require `--force`.

If you bound a private endpoint for this exercise, unbind it and enter `yes` to confirm. Unbinding interrupts private traffic and leaves the endpoint in your cloud account. Check that the connection disappears from the list.

```shell
ticloud essential-v2 private-endpoint unbind -c ESSENTIAL_ID --connection-id CONNECTION_ID
ticloud essential-v2 private-endpoint list -c ESSENTIAL_ID -o json
```

If you enabled public access, disable it to prevent new public connections. Enter `yes` to confirm.

```shell
ticloud essential-v2 public-endpoint disable -c ESSENTIAL_ID
ticloud essential-v2 --describe -c ESSENTIAL_ID -o json
```

The request is asynchronous. If `--describe` still lists the `PUBLIC` endpoint, wait and run `--describe` again. To confirm that public access is disabled, check **Public Endpoint** on the **Networking** page in the TiDB Cloud console.

> **Warning:**
>
> The following command permanently deletes the instance. Verify the instance ID and enter the exact instance name when prompted.

```shell
ticloud essential-v2 --delete -c ESSENTIAL_ID
```

Alternatively, for non-interactive deletion, replace `EXACT_INSTANCE_NAME` with the current, case-sensitive instance name. The CLI verifies that the name matches the ID.

```shell
ticloud essential-v2 --delete -c ESSENTIAL_ID --confirm-name "EXACT_INSTANCE_NAME"
```

### Manage a Premium instance

#### Create the instance

List the regions available for Premium.

```shell
ticloud premium region -o json
```

Choose **one** of the following examples. Replace `PROJECT_ID` with the numeric ID from [`ticloud project list`](/tidb-cloud/ticloud-project-list.md) or `PROJECT_NAME` with the exact project name. Use a region ID from the preceding command.

Create an instance with a maximum of 5000 Request Capacity Units (RCUs).

```shell
ticloud premium --create --project-id PROJECT_ID --display-name premium-demo \
  --region aws-ap-northeast-1 --max-rcu 5000 -o json
```

Alternatively, select the project by name and enable dual-layer encryption with the TiDB Cloud default key.

```shell
ticloud premium --create --project-name "PROJECT_NAME" --display-name premium-demo \
  --region aws-ap-northeast-1 --max-rcu 5000 --encryption default-key -o json
```

For Premium instances in Elastic Mode, set `--baseline-rcu` to `5000`, `12500`, or `50000`. The following example uses 5,000 RCUs.

```shell
ticloud premium --create --project-id PROJECT_ID --display-name premium-demo \
  --region aws-ap-northeast-1 --baseline-rcu 5000 -o json
```

To use a customer-managed encryption key (CMEK) on AWS or Alibaba Cloud, first get the IAM principal for the target region. This example uses `aws-us-west-2`.

```shell
ticloud premium cmek principal --region aws-us-west-2 -o json
```

Follow the authorization steps for your cloud provider in [Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md#register-a-key). For this AWS example, include the returned `aws.externalId` in the key policy condition. For Alibaba Cloud prerequisites, see [`ticloud premium cmek principal`](/tidb-cloud/ticloud-premium-cmek-principal.md).

Replace `KMS_KEY_ARN` with the ARN of the key in the same cloud and region as the instance.

```shell
ticloud premium --create --project-id PROJECT_ID --display-name premium-demo \
  --region aws-us-west-2 --max-rcu 5000 \
  --encryption cmek --cmek-key-arn KMS_KEY_ARN -o json
```

In the following commands, replace `PREMIUM_ID` with the `tidbId` returned by `--create`. Wait until `state` is `ACTIVE`. If creation times out, use `--list` to check whether the instance already exists before you retry.

```shell
ticloud premium --list -o json
ticloud premium --describe -c PREMIUM_ID -o json
```

#### Update the instance

Rename the instance without changing its capacity.

```shell
ticloud premium --update -c PREMIUM_ID --display-name premium-demo-new -o json
```

To set the maximum to 10000 RCUs, use `--max-rcu`. This selects `MAX_RCU` mode and replaces any existing baseline.

```shell
ticloud premium --update -c PREMIUM_ID --max-rcu 10000 -o json
ticloud premium --describe -c PREMIUM_ID -o json
```

Check that `capacityMode` is `MAX_RCU`, `maxRcu` is `10000`, and `state` is `ACTIVE`. For more information about capacity changes, see [`ticloud premium --update`](/tidb-cloud/ticloud-premium-update.md).

#### Set the root password

Enter the new SQL password twice at the hidden prompts. Use a password of 8 to 64 bytes.

```shell
ticloud premium password -c PREMIUM_ID
```

For automation, read the password from a protected file. The `password` command accepts `--password-stdin` and reads to the end of the input. Avoid putting passwords in your shell history.

```shell
ticloud premium password -c PREMIUM_ID --password-stdin < /path/to/password-file
```

#### Connect through a public endpoint

If you only need private access, skip this step. Otherwise, add your client IP address to the IP allowlist in the TiDB Cloud console. Enable public access and check the `PUBLIC` endpoint.

```shell
ticloud premium public-endpoint enable -c PREMIUM_ID
ticloud premium --describe -c PREMIUM_ID -o json
```

When the endpoint is ready, connect as `root` and enter your password at the prompt. To connect as an existing SQL user, add `-u app_user`.

```shell
ticloud premium shell -c PREMIUM_ID
```

Run `SELECT 1;` to check the connection. Enter `\q` to exit.

#### Connect through a private endpoint

If you already have an active connection, skip to `private-endpoint list`. Otherwise, get the Private Link service information for your instance.

```shell
ticloud premium private-endpoint service -c PREMIUM_ID -o json
```

Wait for the instance and its Private Link service to be `ACTIVE`. Use the service identifier (`serviceName`) to create a private endpoint in your cloud account. If the response includes `availableZones`, choose from the listed zones. On Alibaba Cloud, select at least two different zones and a vSwitch in each zone.

Replace `CLOUD_ENDPOINT_ID` with the ID assigned by your cloud provider. For Alibaba Cloud, add `--private-domain-name PRIVATE_DOMAIN_NAME` with the default domain name of the endpoint. For more information, see [`ticloud premium private-endpoint bind`](/tidb-cloud/ticloud-premium-private-endpoint-bind.md).

```shell
ticloud premium private-endpoint bind -c PREMIUM_ID --endpoint-id CLOUD_ENDPOINT_ID -o json
```

List connections. The CLI retrieves all pages automatically.

```shell
ticloud premium private-endpoint list -c PREMIUM_ID -o json
```

Replace `CONNECTION_ID` with the `privateEndpointConnectionId` from the list. This ID is different from `CLOUD_ENDPOINT_ID`. Check the connection status.

```shell
ticloud premium private-endpoint describe -c PREMIUM_ID --connection-id CONNECTION_ID -o json
```

Wait until `endpointState` and `privateLinkServiceState` are both `ACTIVE` and the response includes `host` and `port`. If the connection fails, check `message`. Configure routing, security rules, and DNS in your network before you connect.

If only one private address is available, run the following command.

```shell
ticloud premium shell -c PREMIUM_ID --connection-type private-endpoint
```

If multiple private addresses are available and you specify `-c`, you must also specify `--endpoint`. Replace `PRIVATE_HOST` and `4000` with the host and port of the connection you want to use.

```shell
ticloud premium shell -c PREMIUM_ID --connection-type private-endpoint --endpoint PRIVATE_HOST:4000
```

#### Clean up

In non-interactive mode, both `private-endpoint unbind` and `public-endpoint disable` require `--force`.

If you bound a private endpoint for this exercise, unbind it and enter `yes` to confirm. Unbinding interrupts private traffic and leaves the endpoint in your cloud account. Check that the connection disappears from the list.

```shell
ticloud premium private-endpoint unbind -c PREMIUM_ID --connection-id CONNECTION_ID
ticloud premium private-endpoint list -c PREMIUM_ID -o json
```

If you enabled public access, disable it to prevent new public connections. Enter `yes` to confirm.

```shell
ticloud premium public-endpoint disable -c PREMIUM_ID
ticloud premium --describe -c PREMIUM_ID -o json
```

The request is asynchronous. If `--describe` still lists the `PUBLIC` endpoint, wait and run `--describe` again. To confirm that public access is disabled, check **Public Endpoint** on the **Networking** page in the TiDB Cloud console.

> **Warning:**
>
> The following command permanently deletes the instance. Verify the instance ID and enter the exact instance name when prompted.

```shell
ticloud premium --delete -c PREMIUM_ID
```

Alternatively, for non-interactive deletion, replace `EXACT_INSTANCE_NAME` with the current, case-sensitive instance name. The CLI verifies that the name matches the ID.

```shell
ticloud premium --delete -c PREMIUM_ID --confirm-name "EXACT_INSTANCE_NAME"
```

### Use the TiDB Cloud CLI through TiUP

The TiDB Cloud CLI is also available through [TiUP](https://tiup.io/), with the component name as `cloud`.

View all commands available:

```shell
tiup cloud --help
```

Run commands with `tiup cloud <command>`. For example:

```shell
tiup cloud serverless create
```

Update to the latest version by TiUP:

```shell
tiup update cloud
```

### Troubleshoot Essential V2 and Premium commands

- **HTTP errors**. For `401`, check your credentials. API keys in the active profile take precedence over OAuth tokens. For `403`, check your permissions. For `404`, verify the organization, project, and instance ID. If you contact support, include the `requestId` when available.
- **Request timeout**. The CLI allows 30 seconds for each standard Cloud API request. A change might have taken effect even if the request timed out. Before retrying, check the instance with `--list` or `--describe`, or check the connection with `private-endpoint list` or `private-endpoint describe`.
- **DNS errors**. Check DNS resolution and connectivity from your client. If the public endpoint reports `DNS_NOT_REACHABLE` or `DNS_PROBE_FAILED` while both the service and the endpoint are active, the CLI checks whether public access is enabled before attempting a TLS connection. Private connections require working private DNS and never fall back to a public endpoint.
- **TLS errors**. Check the certificate authority, certificate chain, and hostname. Keep certificate verification enabled.

## What's next

Check out [CLI reference](/tidb-cloud/cli-reference.md) to explore more features of TiDB Cloud CLI.

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
