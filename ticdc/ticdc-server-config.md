---
title: TiCDC Server Configurations
summary: Learn the CLI and configuration parameters used in TiCDC.
---

# TiCDC Server Configurations

This document describes the CLI and configuration file parameters used in TiCDC.

## `cdc server` CLI parameters

The following are descriptions of options available in a `cdc server` command:

- `addr`: The listening address of TiCDC, the HTTP API address, and the Prometheus address of the TiCDC service. The default value is `127.0.0.1:8300`.
- `advertise-addr`: The advertised address via which clients access TiCDC. If unspecified, the value is the same as that of `addr`.
- `pd`: A comma-separated list of PD endpoints.
- `config`: The address of the configuration file that TiCDC uses (optional). This option is supported since TiCDC v5.0.0. This option can be used in the TiCDC deployment since TiUP v1.4.0. For detailed configuration description, see [TiCDC Changefeed Configurations](/ticdc/ticdc-changefeed-config.md)
- `data-dir`: Specifies the directory that TiCDC uses when it needs to use disks to store files. The sort engine used by TiCDC and redo logs use this directory to store temporary files. It is recommended to ensure that the free disk space for this directory is greater than or equal to 500 GiB. If you are using TiUP, you can configure `data_dir` in the [`cdc_servers`](/tiup/tiup-cluster-topology-reference.md#cdc_servers) section, or directly use the default `data_dir` path in `global`.
- `gc-ttl`: The TTL (Time To Live) of the service level `GC safepoint` in PD set by TiCDC, and the duration that the replication task can suspend, in seconds. The default value is `86400`, which means 24 hours. Note: Suspending of the TiCDC replication task affects the progress of TiCDC GC safepoint, which means that it affects the progress of upstream TiDB GC, as detailed in [Complete Behavior of TiCDC GC safepoint](/ticdc/ticdc-faq.md#what-is-the-complete-behavior-of-ticdc-garbage-collection-gc-safepoint).
- `log-file`: The path to which logs are output when the TiCDC process is running. If this parameter is not specified, logs are written to the standard output (stdout).
- `log-level`: The log level when the TiCDC process is running. The default value is `"info"`.
- `ca`: Specifies the path of the CA certificate file in PEM format for TLS connection (optional).
- `cert`: Specifies the path of the certificate file in PEM format for TLS connection (optional).
- `cert-allowed-cn`: Specifies the allowed Common Names (CNs) of client certificates, separated by commas. This parameter is optional, and you can find the matching rules in [`security.cert-allowed-cn`](#cert-allowed-cn).
- `key`: Specifies the path of the private key file in PEM format for TLS connection (optional).
- `tz`: Time zone used by the TiCDC service. TiCDC uses this time zone when it internally converts time data types such as `TIMESTAMP` or when it replicates data to the downstream. The default is the local time zone in which the process runs. Note that the `time-zone` parameter in `sink-uri` only takes effect for `mysql` and `tidb` sinks, and is used to set the time zone of the downstream connection session. If both the `tz` parameter and the `time-zone` parameter are specified, ensure that both parameters use the same time zone, because TiCDC processes internally use the time zone specified by `tz`, while MySQL and TiDB sinks use the time zone specified by `time-zone` when executing downstream operations.
- `cluster-id`: (optional) The ID of the TiCDC cluster. The default value is `default`. `cluster-id` is the unique identifier of a TiCDC cluster. TiCDC nodes with the same `cluster-id` belong to the same cluster. The length of a `cluster-id` is 128 characters at most. `cluster-id` must follow the pattern of `^[a-zA-Z0-9]+(-[a-zA-Z0-9]+)*$` and cannot be one of the following: `owner`, `capture`, `task`, `changefeed`, `job`, and `meta`.

## `cdc server` configuration file parameters

The following describes the configuration file specified by the `config` option in the `cdc server` command. You can find the default configuration file in [`pkg/cmd/util/ticdc.toml`](https://github.com/pingcap/tiflow/blob/master/pkg/cmd/util/ticdc.toml).

### `newarch` <span class="version-mark">New in v8.5.4-release.1</span>

- Controls whether to enable the [TiCDC new architecture](/ticdc/ticdc-architecture.md).
- Default value: `false`, indicating that the [TiCDC classic architecture](/ticdc/ticdc-classic-architecture.md) is used.
- When it is set to `true`, the TiCDC new architecture is enabled.

<!-- The configuration method of the following parameters is the same as that of CLI parameters, but the CLI parameters have higher priorities. -->

### `addr`

- Example: `"127.0.0.1:8300"`

### `advertise-addr`

- Example: `""`

### `log-file`

- Example: `""`

### `log-level`

- Example: `"info"`

### `data-dir`

- Example: `""`

### `gc-ttl`

- Example: `86400` (24h)

### `tz`

- Example: `"System"`

### `cluster-id`

- Example: `"default"`

### `gc-tuner-memory-threshold`

- Specifies the maximum memory threshold for tuning GOGC. Setting a smaller threshold increases the GC frequency. Setting a larger threshold reduces GC frequency and consumes more memory resources for the TiCDC process. Once the memory usage exceeds this threshold, GOGC Tuner stops working.
- Default value: `0`, indicating that GOGC Tuner is disabled
- Unit: Bytes

### security

#### `ca-path`

- Example: `""`

#### `cert-path`

- Example: `""`

#### `key-path`

- Example: `""`

#### `cert-allowed-cn`

- Specifies the list of allowed Common Names (CNs) for client certificates.
- When TLS is enabled and this list is non-empty, TiCDC requires clients to provide certificates and verifies their identities even if `mtls` is set to `false`.
- Starting from v8.5.9 and v9.0.0, TiCDC matches only the CNs of client leaf certificates and no longer matches the CNs of intermediate CA or root CA certificates. If you previously relied on a CA certificate CN for identity verification, make sure this list includes the leaf certificate CNs of all required clients before you upgrade.

#### `mtls`

- Controls whether to enable the TLS client authentication.
- Default value: `false`

#### `client-user-required`

- Controls whether to use username and password for client authentication. The default value is false.
- Default value: `false`

#### `client-allowed-user`

- Lists the usernames that are allowed for client authentication. Authentication requests with usernames not in this list will be rejected.
- Default value: `null`

<!-- Example: `["username_1", "username_2"]` -->

#### `redact-info-log` <span class="version-mark">New in v8.5.6</span>

- Controls log redaction. This parameter is supported only in the [TiCDC new architecture](/ticdc/ticdc-architecture.md).
- Default value: `true`. Before v8.5.9 and v9.0.0, the default value is `false`.
- If this parameter is omitted, log redaction is enabled, including after an upgrade. To keep logs unredacted, set this parameter to `false`.
- This configuration item cannot be changed online. Restart TiCDC after changing it.
- Set the value to `true` to replace sensitive values in logs with `?`, or set it to `"marker"` to enclose sensitive values in `‹` and `›` while preserving their original values.

### `capture-session-ttl`

- Specifies the session duration between TiCDC and etcd services. This parameter is optional.
- Default value: `10`
- Unit: Seconds

### `owner-flush-interval`

- Specifies the interval at which the Owner module in the TiCDC cluster attempts to push the replication progress. This parameter is optional and its default value is `50000000` nanoseconds (that is, 50 milliseconds).
- You can configure this parameter in two ways: specifying only the number (for example, configuring it as `40000000` represents 40000000 nanoseconds, which is 40 milliseconds), or specifying both the number and unit (for example, directly configuring it as `40ms`).
- Default value: `50000000`, that is, 50 milliseconds

### `processor-flush-interval`

- Specifies the interval at which the Processor module in the TiCDC cluster attempts to push the replication progress. This parameter is optional and its default value is `50000000` nanoseconds (that is, 50 milliseconds).
- The configuration method of this parameter is the same as that of `owner-flush-interval`.
- Default value: `50000000`, that is, 50 milliseconds

### log

#### `error-output`

- Specifies the output location for internal error logs of the zap log module. This parameter is optional.
- Default value: `"stderr"`

#### log.file

##### `max-size`

- Specifies the maximum size of a single log file. This parameter is optional.
- Default value: `300`
- Unit: MiB

##### `max-days`

- Specifies the maximum number of days to retain log files. This parameter is optional.
- Default value: `0`, indicating never to delete

##### `max-backups`

- Specifies the number of log files to retain. This parameter is optional.
- Default value: `0`, indicating to keep all log files

### sorter

#### `cache-size-in-mb`

- Specifies the size of the shared pebble block cache in the Sorter module for the 8 pebble DBs started by default.
- Default value: `128`
- Unit: MiB

#### `sorter-dir`

- Specifies the directory where sorter files are stored relative to the data directory (`data-dir`). This parameter is optional.
- Default value: `"/tmp/sorter"`

### kv-client

#### `worker-concurrent`

- Specifies the number of threads that can be used in a single Region worker. This parameter is optional.
- Default value: `8`

#### `worker-pool-size`

- Specifies the number of threads in the shared thread pool of TiCDC, mainly used for processing KV events. This parameter is optional.
- Default value: `0`, indicating that the default pool size is twice the number of CPU cores

#### `region-retry-duration`

- Specifies the retry duration of Region connections. This parameter is optional.
- You can configure this parameter in two ways:
    - Specify only the number, for example, `50000000` represents 50000000 nanoseconds (50 milliseconds)
    - Specify both the number and the unit, for example, `50ms`
- Default value: `60000000000` (1 minute)