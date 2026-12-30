---
title: Manage File System Layers
summary: Learn how to create, inspect, mount, fork, merge, and delete file system layers using TiDB Cloud CLI.
aliases: ['/ai/manage-filesystem-layers']
---

# Manage File System Layers

A [file system layer](/tidb-cloud-filesystem/filesystem-layers-checkpoints.md) lets you make and test changes without affecting the base file system. You can fork a layer to try different approaches, merge the changes you want to keep, or discard unwanted changes.

This document describes how to create, inspect, mount, fork, merge, and delete file system layers.

## Prerequisites

Before you begin:

- [Install TiDB Cloud CLI](/tidb-cloud-filesystem/filesystem-quick-start.md#step-1-install-tidb-cloud-cli) v0.2.12 or later with the LayerFS v36 runtime.
- To mount a layer, [set up FUSE](/tidb-cloud-filesystem/filesystem-mount.md#choose-a-mount-method). WebDAV does not support layer mounts.
- Have an owner token or a scoped token that grants the permissions required for your operations.
- Select the file system and make its token available to `ti`. For more information, see [Access an Existing File System](/tidb-cloud-filesystem/access-filesystem.md).

The examples use two versions of `proposal.md` to show how to test changes and choose which version to publish. To follow along, use a directory where your token grants `read,list,write,delete` permissions. Run the commands in the same Bash or Zsh session so you can reuse the shell variables.

## Create a layer

To create a layer, use `ti fs create-layer` with `--base-root-path` set to the directory where you want to make isolated changes.

The following example creates a separate directory for the sample files. If you use a scoped token, set `parent_path` to a directory within its scope, such as `/workspace`:

```shell
parent_path="/"
base_path="${parent_path%/}/layer-example-$(date +%s)-$$"
ti fs create-directory --path "$base_path"
```

Create a layer named `agent-task` for the new directory:

```shell
ti fs create-layer \
  --base-root-path "$base_path" \
  --layer-name agent-task \
  --tag task=review
```

Because multiple layers can have the same name, save the returned `layer_id` for subsequent commands:

```shell
layer_id="<returned-layer-id>"
```

For more information, see the [`create-layer` command reference](/ai/ti/reference/ti-fs-create-layer.md).

## Write files to a layer

Use `ti fs copy-file` with `--layer-id` to write to a layer. For example, the following command creates `proposal.md` in the layer:

```shell
printf 'Layer review proposal\n' | ti fs copy-file \
  --from-stdin \
  --to-remote "$base_path/proposal.md" \
  --layer-id "$layer_id"
```

To copy an entire directory into the layer, add `--recursive` to a `ti fs copy-file` command that uses `--from-local` and `--to-remote`.

## Inspect and list layers

Use `ti fs describe-layer` to check the layer ID, base root path, and state:

```shell
ti fs describe-layer --layer-id "$layer_id"
```

In this example, the ID and base root path should match `$layer_id` and `$base_path`.

To list all layers in the selected file system, run:

```shell
ti fs list-layers --output text
```

## Mount a writable layer

To read, edit, or search files with local tools, mount the layer using `--driver fuse` and specify the layer ID with `--layer-ref`. You can mount a writable layer at only one local path at a time.

The following commands mount the layer and read `proposal.md`:

```shell
layer_mount="$(mktemp -d "$HOME/ti-fs-layer.XXXXXX")"
ti fs mount-file-system \
  --mount-path "$layer_mount" \
  --remote-path "$base_path" \
  --layer-ref "$layer_id" \
  --driver fuse &&
  cat "$layer_mount/proposal.md"
```

The `cat` command should print `Layer review proposal`. To check that the file exists only in the layer, try reading it directly from the base file system:

```shell
ti fs read-file --path "$base_path/proposal.md"
```

Because you created `proposal.md` only in the layer, the base file system should return a not-found error. If the command returns the file contents, stop and check that you specified `--layer-id "$layer_id"` when you copied the file.

## Fork a layer

Use `ti fs fork-layer` to create a writable child layer from the current state of a parent layer. You can then edit files in the child without changing the parent.

If the parent layer is mounted, close open files and unmount it to flush pending writes before forking. In this example, the child layer expires after one hour because the command specifies `--ttl 1h`:

```shell
ti fs unmount-file-system --mount-path "$layer_mount" &&
  ti fs fork-layer --parent-layer-ref "$layer_id" --layer-name experiment --ttl 1h
```

Save the `layer_id` returned by `fork-layer` as `child_layer_id`. Keep `layer_id` set to the parent ID. Finish the following steps before the child layer expires.

```shell
child_layer_id="<returned-child-layer-id>"
ti fs describe-layer --layer-id "$child_layer_id"
```

To try a different version of the proposal, reuse the parent mount path to mount the child layer and edit the file:

```shell
ti fs mount-file-system \
  --mount-path "$layer_mount" \
  --remote-path "$base_path" \
  --layer-ref "$child_layer_id" \
  --driver fuse &&
  printf 'Experimental proposal\n' > "$layer_mount/proposal.md"
```

Unmount the child layer to flush the write:

```shell
ti fs unmount-file-system --mount-path "$layer_mount"
```

If the unmount fails, keep the original mount and cache available and resolve the failure before continuing. If the command succeeds but the mount process [exits abnormally](/tidb-cloud-filesystem/filesystem-troubleshooting.md#unmount-returns-success-but-the-mount-process-exits-abnormally), stop and [verify the child layer](/tidb-cloud-filesystem/filesystem-mount.md#verify-a-layer-after-unmounting) before proceeding.

## Merge or discard changes

Use `ti fs merge-layer` to apply all changes in the selected layer directly to the base file system. To discard unmerged changes, use `ti fs delete-layer`. Deleting a layer does not undo a merge.

If you forked a layer, merge the child to publish its edits. Merging the parent alone leaves those edits unpublished.

For the two versions of `proposal.md`, choose **one** of the following options:

- **Publish the experiment.** Merge the child layer and read the file from the base file system:

    ```shell
    ti fs merge-layer --layer-id "$child_layer_id" &&
      ti fs read-file --path "$base_path/proposal.md"
    ```

    After you confirm that `ti fs read-file` returns `Experimental proposal`, delete the parent layer if you no longer need it:

    ```shell
    ti fs delete-layer --layer-ref "$layer_id"
    ```

- **Publish the original proposal.** Delete the child layer, merge the parent layer, and read the file from the base file system:

    ```shell
    ti fs delete-layer --layer-ref "$child_layer_id" &&
      ti fs merge-layer --layer-id "$layer_id" &&
      ti fs read-file --path "$base_path/proposal.md"
    ```

    The expected file content is `Layer review proposal`.

- **Discard both versions.** Delete the child layer first, then delete the parent layer without merging either one:

    ```shell
    ti fs delete-layer --layer-ref "$child_layer_id" &&
      ti fs delete-layer --layer-ref "$layer_id"
    ```

## Clean up the example files

This step deletes the entire example directory, including any version of `proposal.md` you published. Skip it if you want to keep the published file.

Run `echo "$base_path"` and confirm that the path ends with the `layer-example-...` directory you created. Then delete the remote directory and remove the empty local mount directory:

```shell
ti fs delete-file --path "${base_path:?Set the example directory first}" --recursive
rmdir "$layer_mount"
```

## What's next

- [Mount a File System](/tidb-cloud-filesystem/filesystem-mount.md)
- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
