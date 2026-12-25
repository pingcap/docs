---
title: Snapshot Backup Repository Layout
summary: Learn how to use the BR snapshot backup repository layout to manage multiple snapshot backups under a single storage path, including creating, listing, viewing metadata, restoring, using with PITR, breakpoint resume, and deleting backups.
---

# Snapshot Backup Repository Layout

Starting from v8.5.9, you can use the BR snapshot backup repository layout in object storage to create a backup repository. This feature allows you to create, restore, and manage multiple snapshot backups under the same storage path.

> **Warning:**
>
> This feature is currently an experimental feature and is not recommended for use in the production environment. It might change or be removed without prior notice. If you encounter bugs, please submit an [issue](https://github.com/pingcap/tidb/issues) on GitHub.

Under the traditional snapshot backup layout (`legacy`), each snapshot backup must use a brand-new empty storage directory. In large-scale object storage environments such as Amazon S3, writing a large number of SST files to a brand-new prefix can easily trigger cold prefix throttling or time out. In addition, managing multiple historical backups requires manually planning directories and cleaning up expired files.

By enabling the repository layout (`--storage-layout=repo`) during backup, you can use a single storage path as the repository root directory to continuously store multiple snapshot backups:

- **Reduce the risk of object storage throttling**: Data files are written under `_data/snapshot/<store-id>/` by TiKV store ID. Subsequent backups reuse these prefixes, reducing the throttling risk caused by writing a large number of files to new prefixes.
- **Manage snapshot backups centrally**: Use `br repo snapshot` to list backups, view metadata, or delete a specified backup by `backup-id`.

Under the traditional layout, each backup is written to an independent directory, and the data prefix changes with each backup:

```text
<backup-root-A>/
├─ <store-id-1>/*.sst
└─ <store-id-2>/*.sst

<backup-root-B>/
├─ <store-id-1>/*.sst
└─ <store-id-2>/*.sst
```

After the repository layout is enabled, multiple backups share the same repository root directory and are organized by metadata and data partitions:

```text
<repo-root>/
├─ backup.lock
├─ _meta/
│  ├─ repo.json
│  ├─ pending/<config-hash>/<backup-id-hex>.json
│  └─ snapshot/
│     ├─ <backup-id-A-hex>/backupmeta
│     └─ <backup-id-B-hex>/backupmeta
└─ _data/
   └─ snapshot/
      ├─ <store-id-1>/
      │  ├─ <backup-id-A-hex>/*.sst
      │  └─ <backup-id-B-hex>/*.sst
      └─ <store-id-2>/
         ├─ <backup-id-A-hex>/*.sst
         └─ <backup-id-B-hex>/*.sst
```

In the repository path, `<backup-id-hex>` is a 16-digit uppercase hexadecimal encoding (whose lexicographical order is consistent with numeric order), while the `--backup-id` displayed on and passed through the command line is a decimal 64-bit unsigned integer (for example, `471022643179683846`). The `backup.lock` file in the root directory identifies that the path is managed by a BR repository and prevents backup tasks using the traditional layout from mistakenly writing to it.

## Usage scenarios

The snapshot backup repository is suitable for the following scenarios:

- **Periodic snapshot backups to large-scale object storage**: If the cluster has a large amount of data and you regularly execute in full volume or database/table snapshot backups to supported object storage (such as Amazon S3), you can reuse storage prefixes to reduce the risk of throttling or time out caused by writing to new prefixes each time.
- **Centralized management of multiple historical snapshots**: If you want to keep multiple snapshot backups under a fixed storage path and directly view the backup list, inspect table-level or file-level metadata, and clean up individual expired or failed backups as needed through the command line.

## Prerequisites

Before using the repository layout, make sure the following conditions are met:

| Condition | Description |
| :-- | :-- |
| Install a compatible version of BR | Use a BR tool that supports `--storage-layout=repo` and the `br repo` subcommands (v8.5.9 or later; before the official release, you can get the development version through `tiup install br:nightly`). For installation methods, see [Deploy and use BR](/br/br-use-overview.md#部署和使用-br). |
| Supported external storage | The repository layout currently supports Amazon S3 (and S3-compatible storage), Google Cloud Storage (GCS), and local/shared file system (`local://` or `file://`). For details, see [Usage limitations](#使用限制) and [URI formats of external storage services](/external-storage-uri.md). |
| Install `jq` (optional) | If you need to filter the JSON output of `br repo snapshot get --view tables` on the command line, it is recommended to install `jq` in advance. |

## Usage

This section uses Amazon S3 as an example to describe the complete workflow of the repository layout. Before running the following commands, configure Amazon S3 access credentials through environment variables to avoid writing keys in plaintext in command-line parameters:

```shell
export AWS_ACCESS_KEY_ID="${ACCESS_KEY}"
export AWS_SECRET_ACCESS_KEY="${SECRET_ACCESS_KEY}"
```

> **Note:**
>
> - If you use IAM Role grant, you do not need to set the preceding environment variables. Instead, set `--send-credentials-to-tikv=false` when executing the command.
> - If you use other storage backends or authentication methods, refer to [Backup Storages](/br/backup-and-restore-storages.md) to adjust the storage URI and authentication parameters.

### Create a snapshot backup

Execute `br backup full` and specify `--storage-layout=repo` to create a snapshot backup in the target repository. When writing to this path for the first time, BR automatically initializes the repository metadata (`_meta/repo.json`) and protection file (`backup.lock`).

```shell
tiup br backup full \
    --pd "${PD_IP}:2379" \
    --storage-layout=repo \
    --storage "s3://backup-101/repo"
```

After the backup is complete, the output summary includes the `backup-id` and `BackupTS` of this backup:

```text
Full Backup <----------------------------------------------------------> 100.00%
Checksum <-------------------------------------------------------------> 100.00%
[2026/12/09 17:33:12.547 +08:00] [INFO] [collector.go:77] ["Full Backup success summary"] [total-ranges=22] [ranges-succeed=22] [ranges-failed=0] [backup-checksum=20.049699ms] [backup-total-ranges=149] [backup-total-regions=149] [write-CF-files=21] [default-CF-files=1] [total-take=3.581038196s] [BackupTS=471022643179683847] [total-kv=1515] [total-kv-size=479.9kB] [average-speed=134kB/s] [backup-id=471022643179683846] [backup-data-size(after-compressed)=119.6kB] [Size=119587]
```

When creating a new snapshot backup, you can reuse the same `--storage` path. BR assigns a unique `backup-id` to each new backup through PD [TSO](/tso.md), even if multiple backups use the same `--backupts`. When resuming an incomplete backup, BR reuses the original `backup-id`.

In addition to full backup, database-level backups (`br backup db`) and table-level backups (`br backup table`) also support `--storage-layout=repo`.

### List snapshot backups in the repository

Execute `br repo snapshot list` to view all snapshot backups in the repository and their status:

```shell
tiup br repo snapshot list \
    --storage "s3://backup-101/repo"
```

Example command output:

```text
Listing snapshot backups...  :: DONE
BACKUP ID           BACKUP TIME (EST.)             STATUS
471022643179683846  2026-12-09 17:33:08.985 +0800  DONE
471022655605571588  2026-12-09 17:33:56.386 +0800  DONE
471022714928496643  2026-12-09 17:37:42.685 +0800  PENDING
```

The output fields are described as follows:

- `BACKUP ID`: The unique identifier of the backup, which can be used to restore, view metadata, or delete the backup.
- `BACKUP TIME (EST.)`: The local physical time converted from the TSO corresponding to `backup-id`.
- `STATUS`: The current lifecycle status of the backup. See the following table for details.

| Status | Description | Recommended next action |
| :-- | :-- | :-- |
| `DONE` | The backup is complete and the final `backupmeta` has been persisted. | It can be used for restore or as the full backup baseline for PITR. |
| `PENDING` | BR has recorded the backup task, but the final `backupmeta` has not yet been written. The task might still be running or might have been interrupted. | For interrupted tasks that still retain a usable breakpoint, you can retry with the same configuration. After confirming that the task has stopped and no resume is needed, you can use `br repo snapshot delete` to clean it up. |
| `PARTIAL_REMOVED` | The previous deletion of this backup was interrupted, and some metadata or data files still remain. | Execute `br repo snapshot delete` again to complete the cleanup. |

### View backup metadata

Run `br repo snapshot get` to view the metadata of a specified completed backup in the repository. You can use the `--view` parameter to choose from three views: `basic` (default), `tables`, and `files`.

- **View summary information (`--view basic`)**

    If you omit `--view` or specify `--view basic`, the command outputs a single JSON object that contains basic information such as the cluster ID, cluster version, BR version, snapshot timestamp range, and backup size:

    ```shell
    tiup br repo snapshot get \
        --storage "s3://backup-101/repo" \
        --backup-id 471022643179683846
    ```

    > **Note:**
    >
    > If you use `jq` to process the `basic` view, use `jq 1.7` or a later version. `jq 1.6` converts integers larger than `2^53` to double-precision floating-point numbers, which causes precision loss in fields such as `cluster-id` and `end-version`.

    Example output (the actual output is a single-line JSON object; the following example is indented for readability):

    ```json
    {
      "cluster-id": 7717234378784252394,
      "cluster-version": "<cluster-version>",
      "br-version": "BR\nRelease Version: <br-version>\n...",
      "version": 1,
      "start-version": 0,
      "end-version": 471022643179683847,
      "is-raw-kv": false,
      "is-txn-kv": false,
      "api-version": 0,
      "new-collations-enabled": "True",
      "backup-size": 471675,
      "mode": 0
    }
    ```

- **View the list of backed-up databases and tables (`--view tables`)**

    When you specify `--view tables`, the command streams information about each backed-up table in NDJSON format (one JSON object per line), including `db-name`, `table-name`, `kv-count`, `kv-size`, and `tiflash-replica`. With `jq`, you can quickly list all database and table names:

    ```shell
    tiup br repo snapshot get \
        --storage "s3://backup-101/repo" \
        --backup-id 471022643179683846 \
        --view tables | jq '"\(."db-name").\(."table-name")"'
    ```

    Example output (full backup results include system tables such as `__TiDB_BR_Temporary_mysql.*`):

    ```text
    "__TiDB_BR_Temporary_mysql.advisory_locks"
    "repo_demo.orders"
    "repo_demo.users"
    ```

- **View the list of backed-up SST files (`--view files`)**

    When you specify `--view files`, the command streams SST file information recorded in `backupmeta` in NDJSON format, with one line for each file. The output fields include the file's relative path, key range, column family (CF), size, and SHA-256 checksum.

    ```shell
    tiup br repo snapshot get \
        --storage "s3://backup-101/repo" \
        --backup-id 471022643179683846 \
        --view files | head -n 1
    ```

    Example output (the actual output is a single-line JSON object; the following example is indented for readability):

    ```json
    {
      "name": "_data/snapshot/5/068968992FE40006/5/22_10_9f6b09ce..._write.sst",
      "start-key": "7480000000000000045f69800000000000000100",
      "end-key": "7480000000000000045f698000000000000001fb",
      "cf": "write",
      "size": 1813,
      "total-kvs": 1,
      "total-bytes": 47,
      "sha256": "18472ce90981b1f8256adf5c473f099496f093417dfc9363fa8f076a90aeaf5e"
    }
    ```

### Restore snapshot backups

When restoring a snapshot backup from the repository, you must specify both `--storage-layout=repo` and the target backup's `--backup-id`.

- **Full restore**

    ```shell
    tiup br restore full \
        --pd "${PD_IP}:2379" \
        --storage-layout=repo \
        --backup-id 471022643179683846 \
        --storage "s3://backup-101/repo"
    ```

- **Single-database or single-table restore**

    `br restore db` and `br restore table` also support `--storage-layout=repo` and `--backup-id`. For example, to restore only the `repo_demo` database:

    ```shell
    tiup br restore db \
        --pd "${PD_IP}:2379" \
        --db "repo_demo" \
        --storage-layout=repo \
        --backup-id 471022655605571588 \
        --storage "s3://backup-101/repo"
    ```

If you need to stop a restore task midway and clean up the registration information, you can use `br abort restore full|db|table|point` and pass the same `--storage-layout=repo` and `--backup-id`.

### Use log backup for PITR restore

If log backup is also enabled for the cluster, you can use a completed full snapshot in the repository as the full backup baseline for Point-in-time Recovery (PITR). When running `br restore point`, set `--full-backup-storage` to the repository root directory, specify `--storage-layout=repo` and the target full backup's `--backup-id` (`${BACKUP_ID}`), and set `--storage` to the log backup path:

```shell
tiup br restore point \
    --pd "${PD_IP}:2379" \
    --full-backup-storage "s3://backup-101/repo" \
    --storage-layout=repo \
    --backup-id "${BACKUP_ID}" \
    --storage "s3://backup-101/logbackup" \
    --restored-ts "2026-12-09 17:35:32+0800"
```

For the complete workflow of starting log backup, checking its status, and performing PITR, see [TiDB Log Backup and PITR Guide](/br/br-pitr-guide.md).

### Breakpoint backup and resume

The repository layout enables [Checkpoint Backup](/br/br-checkpoint-backup.md) by default (`--use-checkpoint=true`). Breakpoint data is stored under the metadata directory of the corresponding backup (`_meta/snapshot/<backup-id-hex>/checkpoints/backup/`), and unfinished tasks are indexed through `_meta/pending/<config-hash>/`.

If a repository backup fails to complete because of a network failure or manual interruption (for example, pressing `Ctrl+C`), that backup is shown as `PENDING` in `br repo snapshot list`. When you run the backup command again with the same configuration, BR determines how to handle it based on the operating environment and parameters:

- **Interactive terminal (confirm by default)**: After BR detects a uniquely matched unfinished backup, it prints the backup details and asks whether to resume:

    ```text
    Found an unfinished repo snapshot backup that matches this backup command.
         backup-id: 471022714928496643
       backup-time: 2026-12-09 17:37:42.685 +0800
       config-hash: EF73DDD95B52128BD71AF8636E85590D06C9B945DC235C409A5B3048834D6ACA
      metadata-uri: s3://backup-101/repo/_meta/snapshot/068968A9E4740003
    pending-marker: _meta/pending/EF73DDD95B52128BD71AF8636E85590D06C9B945DC235C409A5B3048834D6ACA/068968A9E4740003.json
    Choosing yes resumes from its checkpoint. Choosing no aborts this backup command and leaves the unfinished backup unchanged.
    Resume this backup? (Y/n)
    ```

    Enter `y` (or press Enter directly) to reuse the original `backup-id` and original snapshot time to continue the backup. After completion, the status changes to `DONE`. Enter `n` to abort the current command and leave the unfinished backup unchanged.

- **Non-interactive environment or skip confirmation (`-y` / `--yes`)**: If BR runs without an interactive terminal, such as in an automation script or Kubernetes controller, or if you explicitly pass `--yes` (short form `-y`), BR skips the interactive prompt and automatically resumes the uniquely matched unfinished backup.
- **Skip the breakpoint and start a brand-new backup (`--use-checkpoint=false`)**: If you do not want to resume and instead want to assign a new `backup-id` and immediately start a new backup, pass `--use-checkpoint=false`. The original unfinished backup remains in the repository and can be cleaned up later with `br repo snapshot delete`.

> **Note:**
>
> - After a new backup task is started, the GC safepoint protection for the previous unfinished backup might be removed, causing the original unfinished backup to soon become impossible to resume because cluster data has been garbage collected.
> - If multiple unfinished backups exist for the same backup configuration, for example because of manual intervention or partial cleanup, BR reports an error and refuses to resume automatically when `--use-checkpoint=true` is enabled, to avoid ambiguity. In this case, first use `br repo snapshot delete` to delete the extra `PENDING` backups, or pass `--use-checkpoint=false` to start a new backup.
> - If the previous backup process terminated abnormally and `checkpoint.lock` has not yet expired, BR displays the remaining lock expiration time and the lock file path when you try to resume. You can wait for the lock to expire, or manually delete the lock file and try again after confirming that no other BR process is running.

### Delete snapshot backups

Run `br repo snapshot delete` and specify `--backup-id` to permanently delete a specified completed backup (`DONE`), unfinished backup (`PENDING`), or leftover backup from an interrupted previous deletion (`PARTIAL_REMOVED`) from the repository:

```shell
tiup br repo snapshot delete \
    --storage "s3://backup-101/repo" \
    --backup-id 471022707391856644
```

In an interactive terminal, BR first shows summary information about the backup to be deleted and asks for confirmation:

```text
About to delete snapshot backup 471022707391856644 (2026-12-09 17:37:13.935 +0800).
This permanently removes snapshot metadata, data files, and pending markers for this backup.
backup-size: 53653 (53.65kB)
Continue? (y/N) y
deleted snapshot 471022707391856644: metadata=3 data=2 pending=0
```

In a non-interactive environment, BR deletes the backup directly without requiring `--yes`. If you want to skip the confirmation prompt in an interactive terminal, you can explicitly pass `-y` or `--yes`.

```shell
tiup br repo snapshot delete \
    --storage "s3://backup-101/repo" \
    --backup-id 471022714928496643 \
    --yes
```

> **Warning:**
>
> `br repo snapshot delete` permanently deletes the metadata files of the backup, all SST data files under all stores, and the corresponding pending markers. This operation cannot be undone. Before deleting, make sure that the target `backup-id` is no longer needed by subsequent restore or PITR operations.

Even if the `backupmeta` metadata file of a backup has already been lost, `br repo snapshot delete` still scans and cleans up the corresponding data files by the `_data/snapshot/<store-id>/<backup-id-hex>/` prefix.

## Parameter descriptions

The following table summarizes the core command-line parameters related to repository layout:

| Parameter | Applicable commands | Default value | Required | Description |
| :-- | :-- | :-- | :-- | :-- |
| `--storage-layout` | `backup full/db/table`, `restore full/db/table/point`, `abort restore full/db/table/point`, `operator checksum-as` | `legacy` | No | Specifies the storage layout for snapshot backup. Valid values are `legacy` or `repo`. When using repository layout, this parameter must be set to `repo`. |
| `--backup-id` | `restore full/db/table/point`, `abort restore full/db/table/point`, `operator checksum-as`, `repo snapshot get/delete` | None | Required when reading from or managing a repository | Specifies the decimal `backup-id` of the target snapshot backup in the repository. In restore and checksum commands, this parameter is allowed and required only when `--storage-layout=repo`. |
| `-y`, `--yes` | `backup full/db/table`, `repo snapshot delete` | `false` | No | In repository backup, skips the interactive confirmation for breakpoint resume and resumes directly; in `repo snapshot delete`, skips the deletion confirmation and deletes directly. |
| `--use-checkpoint` | `backup full/db/table` | `true` | No | Controls the behavior when a repository backup encounters a matching unfinished task: `true` means resuming from the breakpoint; `false` means assigning a new `backup-id` to start a brand-new backup (and this new backup does not generate a breakpoint). |
| `--view` | `repo snapshot get` | `basic` | No | Specifies the metadata view type in the output. Valid values are `basic`, `tables`, or `files`. |

## Usage limitations

When using repository layout, note the following limitations:

- **Storage backend limitations**: Backup, restore, and deletion of repository snapshots depend on the WalkDir `StartAfter` capability of external storage. Currently, only `s3://` (Amazon S3 and S3-compatible storage, including MinIO, Alibaba Cloud OSS, and Volcano Engine TOS), `gcs://` (Google Cloud Storage), and `local://` (`file://`, which requires all TiKV nodes and BR to share the same mount) are supported. Kingsoft Cloud KS3, Azure Blob Storage, HDFS, and `noop://` are not supported yet.
- **Backup type limitations**: `--storage-layout=repo` supports only logical snapshot backup (`backup full`, `backup db`, `backup table`) and their restore and PITR scenarios. It does not support RawKV backup (`backup raw`) or TxnKV backup (`backup txn`). For log backup (`br log start`), the log storage directory still needs to be planned separately.
- **Do not mix paths with the legacy layout**: Do not start a snapshot backup with the legacy layout (`--storage-layout=legacy` or omitting this parameter) in the repository root directory, and do not directly use a directory that already stores legacy backup files as the repository root directory.
- **No cross-backup deduplication or merging**: Different snapshot backups in the same repository each store complete SST data independently. Data blocks are not reused or deduplicated across backups.
- **Management parameters for encrypted backups**: If snapshot backups in the repository use client-side encryption (`--crypter.method`, `--crypter.key`, or `--crypter.key-file`), when executing `br repo snapshot get` or `br repo snapshot delete` with interactive preview, you must also pass the same encryption parameters to decrypt `backupmeta`.

## Compatibility information

- **TiKV and PD compatibility**: Repository layout implements data sharding by having BR rewrite the storage prefix of each backup request by store. It does not require TiKV to additionally adapt to a new path protocol. Backup IDs rely on PD TSO allocation.
- **BR version compatibility**: The default value of `--storage-layout` remains `legacy`, so existing backup and restore scripts can continue to be used without modification. For repositories that have already been created, use a BR version that supports repository layout (v8.5.9 or later) consistently for backup, restore, checksum, and management operations, and avoid using older BR versions to write to or operate on repository paths.
- **Compatibility with other BR features**: Repository layout is compatible with `--use-backupmeta-v2`, external statistics backup, checkpoint backup, and the checksum command `br operator checksum-as --storage-layout=repo --backup-id "${BACKUP_ID}"`.

## Learn more

- [Snapshot Backup and Restore Guide](/br/br-snapshot-guide.md)
- [TiDB Log Backup and PITR Guide](/br/br-pitr-guide.md)
- [Checkpoint Backup](/br/br-checkpoint-backup.md)
- [Backup Storages](/br/backup-and-restore-storages.md)