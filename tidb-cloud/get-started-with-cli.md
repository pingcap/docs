---
title: TiDB Cloud CLI (`ticloud`) Quick Start
summary: Learn how to manage {{{ .starter }}} and Essential instances through the ticloud CLI.
---

# TiDB Cloud CLI (`ticloud`) Quick Start

> **Note:**
>
> TiDB Cloud currently provides two CLIs with different scopes: [`ti`](https://github.com/tidbcloud/ti-cli) and [`ticloud`](https://github.com/tidbcloud/tidbcloud-cli).
>
> - `ti` is recommended for new automation workflows with TiDB Cloud Starter when it supports the operations you need. You can also use `ti` to manage file systems in TiDB Cloud Filesystem. To get started, see [TiDB Cloud CLI (`ti`) Quick Start](/ai/ti/ti-quick-start.md).
> - `ticloud` remains the CLI for TiDB Cloud Essential, Premium, and for operations that [`ti`](/ai/ti/ti-overview.md) does not yet support, such as data import, data export, and audit log operations.
>
> For more information about when to use `ti` or `ticloud`, see [Differences between `ti` and `ticloud`](/ai/ti/ti-overview.md#differences-between-ti-and-ticloud).

TiDB Cloud provides the command-line interface (CLI) [`ticloud`](https://github.com/tidbcloud/tidbcloud-cli) for you to interact with TiDB Cloud Starter, Essential and Premium from your terminal with a few lines of commands. For example, you can perform the following operations using `ticloud`:

- Create, delete, and list your {{{ .starter }}} or Essential or Premium instances.
- Import data to your {{{ .starter }}} or Essential or Premium instances.
- Export data from your {{{ .starter }}} or Essential or Premium instances.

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

[{{{ .starter }}}](/tidb-cloud/select-cluster-tier.md#starter) is the best way to get started with TiDB Cloud. In this section, you will learn how to create a {{{ .starter }}} instance with TiDB Cloud CLI.

### Create a user profile or log into TiDB Cloud

Before creating a {{{ .starter }}}, Essential or Premium instance with TiDB Cloud CLI, you need to either create a user profile or log into TiDB Cloud.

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

Verify that you are using the latest version:

```shell
ticloud version
```

If not, update to the latest version:

```shell
ticloud update
```


### Create a {{{ .starter }}} instance

To create a {{{ .starter }}} instance, enter the following command, and then follow the CLI prompts to provide the required information:

```shell
ticloud serverless create
```


### Managing an Essential instance with TiDB Cloud CLI

Before creating an Essential instance, you can check supported regions using the following command.

```shell
ticloud essential-v2 region -o json
```

> **Note:**
>
> In the following examples, a project display name of essential-project, and region of aws-ap-northeast-1 have been used.

You can create an Essential instance with Max RCU or baseline RCU. For example to create an Essential instance with 2000 Max RCUs, enter the below command:

```shell
ticloud essential-v2 --create --project-id PROJECT_ID --display-name essential-project \
--region aws-ap-northeast-1 --max-rcu 2000 -o json
```

To create an instance in a project with default encryption key, run the below command.

```shell
ticloud essential-v2 --create --project-name 'PROJECT_NAME' --display-name essential-project \
--region aws-ap-northeast-1 --max-rcu 2000 --encryption default-key -o json
```


To create an Essential instance with 2000 baseline RCUs, enter the below command:

```shell
ticloud essential-v2 --create --project-id PROJECT_ID --display-name essential-project \
--region region-id --baseline-rcu 2000-count -o json
```

Save the returned tidbId as ESSENTIAL_ID and run the below command to describe and check the status of the instance. When the status shows ACTIVE, it is ready to connect. If creation times out, check the instance list before retrying to avoid duplicates.

```shell
ticloud essential-v2 --describe -c ESSENTIAL_ID -o json
ticloud essential-v2 --list -o json
```

### Updating an essential instance with TiDB Cloud CLI

Update commands in ticloud CLI support updating name, capacity mode (Max RCU/Baseline RCU) and RCU count.

To update the name of an essential instance, run the below command.

```shell
ticloud essential-v2 --update -c ESSENTIAL_ID --display-name essential-project -o json
```

To switch to MAX_RCU mode, use --max-rcu and provide the RCU count. 

```shell
ticloud essential-v2 --update -c ESSENTIAL_ID --max-rcu 4000 -o json
```

After running the update command, run a describe command and wait for capacityMode=MAX_RCU, maxRcu=2000, and state=ACTIVE to confirm the update.

```shell
ticloud essential-v2 --describe -c ESSENTIAL_ID -o json
```

## Use the TiDB Cloud CLI

View all commands available:

```shell
ticloud --help
```

Verify that you are using the latest version:

```shell
ticloud version
```

If not, update to the latest version:

```shell
ticloud update
```

### Connecting to the database with public access

You can use the below command to set a SQL root password on a new Essential instance. This command uses hidden input and asks to confirm password by entering twice.

```shell
ticloud essential-v2 password -c ESSENTIAL_ID
```

You can also choose to use a protected file containing the password. This is useful in building automation.

```shell
ticloud essential-v2 password -c ESSENTIAL_ID --password-stdin < /absolute/path/to/password-file
```

Ordinary passwords must be 8–64 bytes. The password command does not accept --password. --password-stdin requires an instance ID and a file or pipe. It reads to EOF and removes one trailing LF or CRLF. 

Do not put plaintext passwords in echo commands.


To enable public access and connect, use the following command, first configure the console's IP allowlist to permit your client address. Then run the below command to enable public endpoint.

```shell
ticloud essential-v2 public-endpoint enable -c ESSENTIAL_ID
```

Run the describe command to ensure the instance is ACTIVE and the update succeeded. Check local DNS and network access, then connect by using the below command.

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID
```

The default SQL user is root. To use an existing user, use the following command

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID -u app_user
```
Enter the password at the hidden prompt. Then run SELECT 1;, and exit with \q.


### Connecting to the database with private endpoint

To connect using a private endpoint, create the cloud-provider Endpoint and configure networking and DNS separately. Availability depends on the plan, cloud, region, and permissions. If a usable ACTIVE connection already exists, skip creation and binding.

```shell
ticloud essential-v2 private-endpoint service -c ESSENTIAL_ID -o json
```

Use the returned service name, availability zones, and other details to create an Endpoint in your cloud console or cloud CLI. Save its ID as CLOUD_ENDPOINT_ID (an AWS ID starts with vpce-).

Then run the following commands to bind and inspect the connection.

```shell
ticloud essential-v2 private-endpoint bind -c ESSENTIAL_ID --endpoint-id CLOUD_ENDPOINT_ID -o json

ticloud private-endpoint list -c ESSENTIAL_ID -o json

```

Save the returned privateEndpointConnectionId as CONNECTION_ID. It is different from the cloud-provider Endpoint ID. 

The list command retrieves all pages automatically.For Alibaba Cloud, add --private-domain-name PRIVATE_DOMAIN_NAME to bind when needed. For Azure, add --private-ip-address PRIVATE_IPV4.

Wait until both endpointState and privateLinkServiceState are ACTIVE, and complete routing, security rules, and DNS configuration. Inspect message on failure. After a timeout, query the connection before retrying the binding.

You can run the below command to connect to the database using private endpoint.

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID --connection-type private-endpoint
```

If multiple addresses are available, you can use the below sample command to choose an intended host and port (4000 is an example):

```shell
ticloud essential-v2 shell -c ESSENTIAL_ID --connection-type private-endpoint --endpoint 'ESSENTIAL_PRIVATE_HOST:4000'
```

### Unbinding 

To unbind the connection, use the following command and enter 'yes' to confirm or Ctrl+C to cancel the execution.

```shell
ticloud essential-v2 private-endpoint unbind -c ESSENTIAL_ID --connection-id CONNECTION_ID
```

To use non-interactive execution, add --force.

```shell
ticloud essential-v2 private-endpoint unbind -c ESSENTIAL_ID --connection-id CONNECTION_ID --force
```
Unbinding interrupts the connection but does not delete the cloud-provider endpoint.

To confirm, run the list command and wait for the connection to disappear from the paginated list output.

```shell
ticloud essential-v2 private-endpoint list -c ESSENTIAL_ID -o json
```

### Cleanup

To disable public access run the below command and enter yes, or add --force for non-interactive execution. Disabling public access interrupts public connections. 

```shell
ticloud essential-v2 public-endpoint disable -c ESSENTIAL_ID
```


To delete an Essential instance, run the below command and enter the instance name to confirm. 

```shell
ticloud essential-v2 --delete -c ESSENTIAL_ID
```

Alternatively, you can run the below command for non-interactive execution. You may also add --force with --confirm-name for force deletion. Using --confirm-name is  recommended.

```shell
ticloud --delete -c ESSENTIAL_ID --confirm-name 'EXACT_INSTANCE_NAME'
```

### Managing a Premium instance with TiDB Cloud CLI

Before creating a Premium instance, you can check supported regions using the following command.

```shell
ticloud premium region -o json
```

> **Note:**
>
> In the following examples, a project display name of premium-project, and region of aws-ap-northeast-1 have been used.

You can create a Premium instance with Max RCU or baseline RCU. For example to create a Premium instance with 5000 Max RCUs, enter the below command:

```shell
ticloud premium --create --project-id PROJECT_ID --display-name premium-project \
  --region aws-ap-northeast-1 --max-rcu 5000 -o json
```

To create an instance in a project with default encryption key, run the below command.

```shell
ticloud premium --create --project-name 'PROJECT_NAME' --display-name premium-project \
--region aws-ap-northeast-1 --max-rcu 5000 --encryption default-key -o json
```


To create a Premium instance with 5000 baseline RCUs, enter the below command:

```shell
ticloud premium --create --project-id PROJECT_ID --display-name premium-project \
--region aws-ap-northeast-1 --baseline-rcu 5000 -o json
```

Save the returned tidbId as PREMIUM_ID and run the below command to describe and check the status of the instance. When the status shows ACTIVE, it is ready to connect. If creation times out, check the instance list before retrying to avoid duplicates.

```shell
ticloud premium --describe -c PREMIUM_ID -o json
ticloud premium --list -o json
```

### Updating a premium instance with TiDB Cloud CLI

Update commands in ticloud CLI support updating name, capacity mode (Max RCU/Baseline RCU) and RCU count.

To update the name of a premium instance, run the below command.

```shell
ticloud premium --update -c PREMIUM_ID --display-name premium-project -o json
```

To switch to MAX_RCU mode, use --max-rcu and provide the RCU count. 

```shell
ticloud premium --update -c PREMIUM_ID --max-rcu 10000 -o json
```

After running the update command, run a describe command and wait for capacityMode=MAX_RCU, maxRcu=10000, and state=ACTIVE to confirm the update.

```shell
ticloud premium --describe -c PREMIUM_ID -o json
```



### Connecting to the database with public access

You can use the below command to set a SQL root password on a new Premium instance. This command uses hidden input and asks to confirm password by entering twice.

```shell
ticloud premium password -c PREMIUM_ID
```

You can also choose to use a protected file containing the password. This is useful in building automation.

```shell
ticloud premium password -c PREMIUM_ID --password-stdin < /absolute/path/to/password-file
```

Ordinary passwords must be 8–64 bytes. The password command does not accept --password. --password-stdin requires an instance ID and a file or pipe. It reads to EOF and removes one trailing LF or CRLF. 

Do not put plaintext passwords in echo commands.

To enable public access and connect, use the following command, first configure the console's IP allowlist to permit your client address. Then run the below command to enable public endpoint.

```shell
ticloud premium public-endpoint enable -c PREMIUM_ID
```

Run the describe command to ensure the instance is ACTIVE and the update succeeded. Check local DNS and network access, then connect by using the below command.

```shell
ticloud premium shell -c PREMIUM_ID
```

The default SQL user is root. To use an existing user, use the following command

```shell
ticloud premium shell -c PREMIUM_ID -u app_user
```
Enter the password at the hidden prompt. Then run SELECT 1;, and exit with \q.


### Connecting to the database with private endpoint

To connect using a private endpoint, create the cloud-provider Endpoint and configure networking and DNS separately. Availability depends on the plan, cloud, region, and permissions. If a usable ACTIVE connection already exists, skip creation and binding.

```shell
ticloud premium private-endpoint service -c PREMIUM_ID -o json
```

Use the returned service name, availability zones, and other details to create an Endpoint in your cloud console or cloud CLI. Save its ID as CLOUD_ENDPOINT_ID (an AWS ID starts with vpce-).

Then run the following commands to bind and inspect the connection.

```shell
ticloud premium private-endpoint bind -c PREMIUM_ID --endpoint-id CLOUD_ENDPOINT_ID -o json

ticloud private-endpoint list -c PREMIUM_ID -o json

```

Save the returned privateEndpointConnectionId as CONNECTION_ID. It is different from the cloud-provider Endpoint ID. 

The list command retrieves all pages automatically.For Alibaba Cloud, add --private-domain-name PRIVATE_DOMAIN_NAME to bind when needed. For Azure, add --private-ip-address PRIVATE_IPV4.

Wait until both endpointState and privateLinkServiceState are ACTIVE, and complete routing, security rules, and DNS configuration. Inspect message on failure. After a timeout, query the connection before retrying the binding.

You can run the below command to connect to the database using private endpoint.

```shell
ticloud premium shell -c PREMIUM_ID --connection-type private-endpoint
```

If multiple addresses are available, you can use the below sample command to choose an intended host and port (4000 is an example):

```shell
ticloud premium shell -c PREMIUM_ID --connection-type private-endpoint --endpoint 'PREMIUM_PRIVATE_HOST:4000'
```

### Unbinding 

To unbind the connection, use the following command and enter 'yes' to confirm or Ctrl+C to cancel the execution.

```shell
ticloud premium private-endpoint unbind -c PREMIUM_ID --connection-id CONNECTION_ID
```

To use non-interactive execution, add --force.

```shell
ticloud premium private-endpoint unbind -c PREMIUM_ID --connection-id CONNECTION_ID --force
```
Unbinding interrupts the connection but does not delete the cloud-provider endpoint.

To confirm, run the list command and wait for the connection to disappear from the paginated list output.

```shell
ticloud premium private-endpoint list -c PREMIUM_ID -o json
```

### CMEK
Premium supports CMEK in AWS / Alibaba Cloud regions. You can run the below commands to query the principal, configure the KMS key policy, and then create the instance. The below example uses the aws-us-west-2 region.

```shell
ticloud premium cmek principal --region aws-us-west-2 -o json

ticloud premium --create --project-id PROJECT_ID --display-name premium-project \
  --region aws-us-west-2 --max-rcu 5000 \
  --encryption cmek --cmek-key-arn KMS_KEY_ARN -o json
```

The KMS key ARN must match the target cloud and region. 



### Cleanup

To disable public access run the below command and enter yes, or add --force for non-interactive execution. Disabling public access interrupts public connections. 

```shell
ticloud premium public-endpoint disable -c PREMIUM_ID
```


To delete a Premium instance, run the below command and enter the instance name to confirm. 

```shell
ticloud premium --delete -c PREMIUM_ID
```

Alternatively, you can run the below command for non-interactive execution. You may also add --force with --confirm-name for force deletion. Using --confirm-name is  recommended.

```shell
ticloud --delete -c PREMIUM_ID --confirm-name 'EXACT_INSTANCE_NAME'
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


### Troubleshooting

- 401 / 403 / 404: Check whether API keys override OAuth in your profile, as well as the target organization/project, instance ID, and role permissions. 401 indicates an authentication problem, 403 indicates the request was denied, and 404 indicates the resource was not found or its existence is not disclosed. Keep the redacted status, method, path, and requestId when available. A 403 alone does not identify an RCU or encryption error.

- Timeout: Each ordinary Cloud API request has a 30-second timeout. A change may already have taken effect. Query using list / describe commands before retrying.

- Endpoint types: PUBLIC and PRIVATE_ENDPOINT entries may coexist, each with its own connectionReachability. Enabling public access preserves the existing IP allowlist and does not add your IP or replace private access. If no PUBLIC endpoint is present, enable it only if public access is intended and wait for readiness. Private access still needs its cloud endpoint, routing/security rules, and DNS.

- DNS_NOT_REACHABLE / no such host: The API probe and your machine's DNS are separate checks. See the specific PUBLIC probe exception in the connection sections. Local DNS and networking must still work. A password reset cannot fix a DNS failure.

- TLS failure: Check the CA, certificate chain, and hostname. Keep certificate verification enabled.

## What's next

Check out [CLI reference](/tidb-cloud/cli-reference.md) to explore more features of TiDB Cloud CLI.

## Feedback

If you have any questions or suggestions on the TiDB Cloud CLI, feel free to create an [issue](https://github.com/tidbcloud/tidbcloud-cli/issues/new/choose). Also, we welcome any contributions.
