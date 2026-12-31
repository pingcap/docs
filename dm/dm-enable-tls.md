---
title: Enable TLS for DM Connections
summary: Learn how to enable TLS for DM connections.
---

# Enable TLS for DM Connections

This document describes how to enable encrypted data transmission for DM connections, including connections between the DM-master, DM-worker, and dmctl components, and connections between DM and the upstream or downstream database.

## Enable encrypted data transmission between DM-master, DM-worker, and dmctl

This section introduces how to enable encrypted data transmission between DM-master, DM-worker, and dmctl.

### Configure and enable encrypted data transmission

1. Prepare certificates.

    It is recommended to prepare a server certificate for DM-master and DM-worker separately. Make sure that the two components can authenticate each other. You can choose to share one client certificate for dmctl.

    To generate self-signed certificates, you can use `openssl`, `cfssl` and other tools based on `openssl`, such as `easy-rsa`.

    If you choose `openssl`, you can refer to [generating self-signed certificates](/dm/dm-generate-self-signed-certificates.md).

2. Configure certificates.

    > **Note:**
    >
    > You can configure DM-master, DM-worker, and dmctl to use the same set of certificates.

    - DM-master

        Configure in the configuration file or command-line arguments:

        ```toml
        ssl-ca = "/path/to/ca.pem"
        ssl-cert = "/path/to/master-cert.pem"
        ssl-key = "/path/to/master-key.pem"
        ```

    - DM-worker

        Configure in the configuration file or command-line arguments:

        ```toml
        ssl-ca = "/path/to/ca.pem"
        ssl-cert = "/path/to/worker-cert.pem"
        ssl-key = "/path/to/worker-key.pem"
        ```

    - dmctl

        After enabling encrypted transmission in a DM cluster, if you need to connect to the cluster using dmctl, specify the client certificate. For example:

        {{< copyable "shell-regular" >}}

        ```bash
        ./dmctl --master-addr=127.0.0.1:8261 --ssl-ca /path/to/ca.pem --ssl-cert /path/to/client-cert.pem --ssl-key /path/to/client-key.pem
        ```

### Verify component caller's identity

DM-master and DM-worker can act as either servers that verify client certificates or clients that verify server certificates.

To verify the identity of both communicating parties, use `Common Name` (CN) to identify each component when you generate certificates. Then, configure the `cert-allowed-cn` lists of DM-master and DM-worker to specify the CNs of the peer certificates that are allowed to communicate with them.

For example, when DM-master actively connects to DM-worker, the list on DM-master should contain the CN of the DM-worker server certificate, and the list on DM-worker should contain the CN of the DM-master client certificate.

When you configure `cert-allowed-cn` on DM-master, place the CN of the DM-master certificate itself first in the list. When DM-master verifies a client certificate, it matches only the first CN in the list. Therefore, when another DM-master, DM-worker, or dmctl connects to this DM-master, the client certificate it uses must have the same CN as the first CN in the list.

Use the CN of the peer leaf certificate, and make sure that this CN differs from the CN of any intermediate CA or root CA in the certificate chain. Otherwise, when DM-master connects to DM-worker, both sides might accept other certificates issued by that CA because they match the CA CN.

The following example assumes that the certificate CNs of DM-master, DM-worker, and dmctl are all `dm`. In this configuration, DM-worker cannot distinguish DM-master from dmctl by CN alone, so a valid dmctl client certificate can also pass the CN check on DM-worker.

- DM-master

    Configure in the configuration file or command-line arguments:

    ```toml
    cert-allowed-cn = ["dm"]
    ```

- DM-worker

    Configure in the configuration file or command-line arguments:

    ```toml
    cert-allowed-cn = ["dm"]
    ```

### Reload certificates

To reload the certificates and the keys, DM-master, DM-worker, and dmctl reread the current certificates and the key files each time a new connection is created.

When the files specified by `ssl-ca`, `ssl-cert` or `ssl-key` are updated, restart DM components to reload the certificates and the key files and reconnect with each other.

## Enable encrypted data transmission between DM components and the upstream or downstream database

This section introduces how to enable encrypted data transmission between DM components and the upstream or downstream database.

### Enable encrypted data transmission for upstream database

1. Configure the upstream database, enable the encryption support, and set the server certificate. For detailed operations, see [Using encrypted connections](https://dev.mysql.com/doc/refman/8.0/en/using-encrypted-connections.html).

2. Set the MySQL client certificate in the source configuration file:

    > **Note:**
    >
    > Make sure that all DM-master and DM-worker components can read the certificates and the key files via specified paths.

    ```yaml
    from:
        security:
            ssl-ca: "/path/to/mysql-ca.pem"
            ssl-cert: "/path/to/mysql-cert.pem"
            ssl-key: "/path/to/mysql-key.pem"
    ```

### Enable encrypted data transmission for downstream TiDB

1. Configure the downstream TiDB to use encrypted connections. For detailed operations, refer to [Configure TiDB server to use secure connections](/enable-tls-between-clients-and-servers.md#configure-tidb-server-to-use-secure-connections).

2. Set the TiDB client certificate in the task configuration file:

    > **Note:**
    >
    > Make sure that all DM-master and DM-worker components can read the certificates and the key files via specified paths.

    ```yaml
    target-database:
        security:
            ssl-ca: "/path/to/tidb-ca.pem"
            ssl-cert: "/path/to/tidb-client-cert.pem"
            ssl-key: "/path/to/tidb-client-key.pem"
    ```
