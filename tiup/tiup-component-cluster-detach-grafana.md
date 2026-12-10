---
title: tiup cluster detach-grafana
summary: The `tiup cluster detach-grafana` command removes the specified Grafana instance from TiUP management while keeping its process and files intact for independent maintenance by operators. This command only updates local metadata, does not connect to cluster nodes or PD, validates instance registration information and recorded directories before execution, and does not provide an automatic reattach command.
---

# tiup cluster detach-grafana

When a Grafana instance is maintained by an independent team or external process and no longer needs to be managed by TiUP, use `tiup cluster detach-grafana` to remove it from TiUP management. This command only updates local metadata (`meta.yaml`). It does not connect to cluster nodes or PD, and it does not stop the service. Existing processes, systemd services, binaries, configuration files, dashboards, and data are all retained. Subsequent TiUP cluster operations will no longer manage these instances. Modifying the original deployment topology file does not affect the management status of already registered instances.

> **Note:**
>
> To run `tiup cluster detach-grafana`, use TiUP Cluster v1.17.2 or later.

> **Warning:**
>
> - This command does not have a corresponding reattach command. After execution, TiUP no longer reserves ports, directories, or systemd service names for these instances.
> - Before executing this command, wait for any other ongoing TiUP operations on the cluster to complete. Otherwise, those operations might continue to start, stop, or modify the Grafana instances that have been removed from TiUP management, and might even cause them to reappear in the list of instances managed by TiUP. This command does not prevent other TiUP operations from executing concurrently. If the cluster has an unfinished two-phase scale-out, TiUP rejects this command.
> - This command applies only to TiDB clusters and does not support DM clusters.

## Syntax

```shell
tiup cluster detach-grafana <cluster-name> [flags]
```

`<cluster-name>` is the cluster name. If you forget the cluster name, you can check it in the [cluster list](/tiup/tiup-component-cluster-list.md).

## Options

### -N, --node (strings, no default value, must be non-empty)

- Specifies the Grafana instance ID to remove from TiUP management, in the format `host:port`. To specify multiple instances, separate them with commas, or repeat the `-N` or `--node` option.
- Only registered Grafana instances in the cluster are accepted. Metadata is updated only after all target instances pass validation.

### -h, --help

- Outputs help information.
- Data type: `BOOLEAN`
- This option is disabled by default, with a default value of `false`. To enable this feature, add this option to the command and either pass `true` or omit the value.

## Directory checks

Before removing the instances from TiUP management, TiUP checks for directory conflicts using the paths recorded in local metadata. These checks help protect the Grafana files and directories from deletion or overwriting by subsequent TiUP cluster operations.

- The target Grafana locations include its deploy, data, and log directories, as well as values in the Grafana configuration that appear as paths, such as the locations of the data directory, database file, certificates, and log files.
- These locations must not overlap with directories on the same managed host that are still under TiUP management: these locations must not be identical to, contain, or be contained in those directories. Otherwise, the command exits with an error and leaves metadata unchanged. The check covers relevant directories recorded for all registered TiDB clusters under the current cluster profile (`TIUP_HOME`), such as directories used by other managed instances and monitoring components like Node Exporter and Blackbox Exporter.
- If TiUP cannot validate a recorded directory path, for example, if it is a relative path or contains whitespace or shell metacharacters, the command also exits with an error and asks you to fix it first with `tiup cluster edit-config`. Metadata written by normal deployment and scale-out already meets this requirement.
- If TiUP cannot determine the location specified by a Grafana configuration item, for example, if the value of the data directory or database location contains `%` or uses an environment variable expression, the command does not reject the operation. Instead, it displays warnings for each such configuration item before confirmation. The locations pointed to by these configuration items are not checked. If they fall within directories managed by TiUP, later scale-in, destroy, or cleanup operations might delete or overwrite them. The warnings cannot cover all configurations, so even if no warning appears, verify the actual files and directories used by Grafana before confirming.
- `tiup cluster edit-config` only modifies the local topology and does not modify remote configuration. First verify the actual remote paths, make sure the registered configuration matches reality, and then retry. This command does not provide a `--force` bypass option.
- The checks are based only on local metadata. Hosts are matched using their recorded management addresses. If the same machine is recorded under different hostnames in different clusters, directories on the two sides are not compared with each other. Remote symlinks, mount points, environment variables, and modified startup scripts also cannot be checked. Passing the checks does not guarantee that the actual directory layout is safe, so manual verification is still required.

## Maintenance after removal from TiUP management

- You are responsible for start and stop operations, version upgrades, security fixes, plugins, configuration, database, backup, restore, and dashboard maintenance for the detached instances. If the Prometheus or VictoriaMetrics address, authentication settings, or TLS settings change, you must update the Grafana data source accordingly.
- The next time the Prometheus configuration is refreshed, the `monitor_port_probe` health check target for the detached instance is removed. This check only probes whether the Grafana service port is reachable. It is not the data source for metrics displayed by Grafana, and it is unrelated to the Grafana link in TiDB Dashboard. You need to arrange health checks for these instances yourself.
- If a host has no other instances in this cluster, this cluster no longer manages the exporter's service on that host. Subsequent refreshes remove the corresponding scrape target, but the exporter process might continue running. Before taking over or cleaning it up, first confirm whether the host is maintained by another cluster.
- Detached instances no longer appear in the output of `tiup cluster display`.

### Grafana link in TiDB Dashboard

Removing a Grafana instance from TiUP management does not modify the Grafana discovery record in PD. TiDB Dashboard uses this record to generate the link to Grafana, so the link does not change immediately.

- If only some instances are detached, a subsequent topology refresh points the link to a remaining managed instance. Even if you manually change it to a detached instance, it might later be changed back.
- If all instances are detached, TiUP no longer rewrites or recreates this record. If the detached Grafana changes address, you need to update this record yourself.

The only exception is removing the last managed Grafana through `tiup cluster scale-in`: TiUP deletes the discovery record only if it matches the record TiUP wrote for that instance. If deletion fails, a later topology refresh retries it. After a new managed Grafana is added, the link points to that instance.

> **Note:**
>
> In TiUP v1.17.1 and earlier, if the cluster has no managed Grafana, a topology refresh deletes this record instead of keeping it.

## Output

The execution log of tiup-cluster. The command lists the instances to be detached and the effects of removing them, and saves the changes only after confirmation. If validation fails or confirmation is canceled, metadata remains unchanged. Metadata saving uses TiUP's existing backup mechanism. If saving fails or is interrupted, first check `meta.yaml` and the backup directory, confirm the current state, and then retry.
