---
title: Mount a File System
summary: Learn when to mount a file system, which mount method to use, and the capabilities and limitations of file system mounts.
aliases: ['/ai/mount-filesystem']
---

# Mount a File System

In TiDB Cloud Filesystem, you can mount a file system as a local directory when an editor, application, agent, or other tool needs local file paths. The mount lets these tools read and write remote files using local file operations.

For CLI-only access, use [`ti fs` commands](/tidb-cloud-filesystem/work-with-filesystem-data.md) to read, copy, organize, and search files without mounting.

> **Note:**
>
> TiDB Cloud Filesystem is currently in public preview. Its features and interfaces are subject to change without notice.

## Choose a mount method

The available mount method depends on your environment:

| Environment | Mount method | Guide |
| --- | --- | --- |
| Linux | FUSE | [Mount a File System on Linux](/tidb-cloud-filesystem/filesystem-mount-linux.md) |
| macOS | WebDAV for general file access, or FUSE with macFUSE for FUSE-specific features | [Mount a File System on macOS](/tidb-cloud-filesystem/filesystem-mount-macos.md) |
| Docker on Linux | FUSE with access to `/dev/fuse` and additional container privileges | [Mount a File System in Docker](/tidb-cloud-filesystem/filesystem-mount-docker.md) |

Native file system mounting is not supported on Windows. On Windows, use direct commands such as `ti fs copy-file`, `ti fs read-file`, and `ti fs list-files` instead.

On macOS, WebDAV is sufficient for general file access and does not require additional mount software. FUSE is required for features such as mounting layers, creating a local read-only mount with `--read-only`, and using `drain-file-system`.

## Use a token without configuring a profile

With a file system token and region, you can access files without configuring a `ti` profile or supplying TiDB Cloud API keys:

```bash
export TI_FS_TOKEN="<filesystem-token>"
export TI_REGION_CODE="<filesystem-region-code>"
```

Then follow the guide for your environment. The token identifies the file system and limits the paths and operations available to the current environment. Treat the token as a secret.

## Common mount capabilities

File system mounts support several options that change what is exposed through the local mount:

### Mount only part of the file system

By default, a mount exposes the file system root `/`. Use `--remote-path` to expose a specific remote directory instead. This is also useful when a scoped token grants access only to a specific path.

### Create a read-only mount

Use `--driver fuse --read-only` to prevent writes through a FUSE mount. WebDAV does not support this option. To enforce read-only access across mounts and CLI commands, use a scoped token with only `read` and `list` permissions. The mount option does not change token permissions.

### Mount a layer

To work with files in a layer, specify `--driver fuse` and set `--layer-ref` to the layer ID. WebDAV does not support layer mounts.

For more information, see [Manage File System Layers](/tidb-cloud-filesystem/manage-filesystem-layers.md).

## Verify a mount before using it

A successful mount command or directory listing does not confirm that file reads and writes work. Read a small file with known content through the mount. If the read takes more than 30 seconds, interrupt it and follow [Mount succeeds but file access hangs](/tidb-cloud-filesystem/filesystem-troubleshooting.md#mount-succeeds-but-file-access-hangs).

For a writable mount, create a new file such as `test.txt` in the mounted directory and write a unique message to it. Avoid directories that your [mount profile](/ai/ti/reference/ti-filesystem.md#mount-profiles-and-local-overlays) stores only on your machine, such as `.git` with the `coding-agent` profile. Close the file and unmount successfully. Then check that the service received the write:

- For a base file system mount, use `ti fs read-file` to read the test file and compare its contents with what you wrote. For complete examples, see the [Linux verification steps](/tidb-cloud-filesystem/filesystem-mount-linux.md#mount-and-verify-the-file-system) or the [macOS WebDAV verification steps](/tidb-cloud-filesystem/filesystem-mount-macos.md#mount-with-webdav).
- For a layer mount, [verify the layer after unmounting](#verify-a-layer-after-unmounting). The base file system does not show unmerged changes.

After you verify the write, mount the file system again with the original options before starting your applications.

### Verify a layer after unmounting

If you remount the layer at a different path on the same machine, you might still read a cached copy. To check what the service has stored, use another machine or a fresh environment, such as a new virtual machine. Make sure it has never mounted the layer and does not share the original cache or local overlay.

1. In the verification environment, [set up FUSE](#choose-a-mount-method) and [select the same file system](/tidb-cloud-filesystem/access-filesystem.md). Use credentials that allow you to read the affected files.

2. Mount the layer read-only. Use the same `--remote-path` as the original mount and replace `<layer-id>` with the ID of the layer you wrote to.

    ```shell
    verify_mount="$(mktemp -d "$HOME/ti-fs-verify.XXXXXX")"
    ti fs mount-file-system \
      --mount-path "$verify_mount" \
      --remote-path "<remote-path>" \
      --layer-ref "<layer-id>" \
      --driver fuse --read-only --mount-profile none
    ```

3. After the mount succeeds, read each file you want to verify. For example, if you wrote `test.txt` at the root of the mount, run:

    ```shell
    cat "$verify_mount/test.txt"
    ```

    Compare the contents with what you wrote. If the mount fails, a file is missing, or the contents differ, keep the original machine and its cache available. Do not merge or delete the layer until you resolve the discrepancy.

4. Unmount the verification mount and remove its empty directory:

    ```shell
    ti fs unmount-file-system --mount-path "$verify_mount" &&
      rmdir "$verify_mount"
    ```

## Finish safely

### Unmount when you are finished

Stop applications from writing to the mounted directory, close open files, and follow your platform guide to run `ti fs unmount-file-system`. Normal FUSE unmount drains pending writes before stopping the mount. Before removing the machine or its local cache, verify that the service has received all required writes. Unmounting removes the local mount but does not delete the file system or its data.

### FUSE write behavior

FUSE mounts can buffer writes locally before sending them to the service. Normal unmount includes a drain, so you do not need to run `drain-file-system` first. If the mount log reports `force_quit` or pending writes after unmount, follow [Unmount returns success but the mount process exits abnormally](/tidb-cloud-filesystem/filesystem-troubleshooting.md#unmount-returns-success-but-the-mount-process-exits-abnormally).

Use `drain-file-system` only when you need pending writes to reach the file system while keeping the mount running, for example, to make updated files available to another environment.

WebDAV mounts do not support `drain-file-system`.

> **Warning:**
>
> If a FUSE drain or unmount fails, keep the mount and machine available until you resolve the error and verify that required files have reached the file system. Some pending writes might still exist only on that machine.

## What's next

Choose the guide for your environment:

- [Mount a File System on Linux](/tidb-cloud-filesystem/filesystem-mount-linux.md)
- [Mount a File System on macOS](/tidb-cloud-filesystem/filesystem-mount-macos.md)
- [Mount a File System in Docker](/tidb-cloud-filesystem/filesystem-mount-docker.md)

For all mount options, see the [`mount-file-system` command reference](/ai/ti/reference/ti-fs-mount-file-system.md).
