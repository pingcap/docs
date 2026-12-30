---
title: Manage File System Layers
summary: Create a layer, verify isolated file changes, fork a layer, and merge or discard your work.
aliases: ['/ai/manage-filesystem-layers']
---

# Manage File System Layers

This workflow uses TiDB Cloud CLI v0.2.12 with the LayerFS v36 runtime. A layer isolates your file changes until you merge them into the base file system.

## Prerequisites

Before you begin:

- [Install TiDB Cloud CLI](/tidb-cloud-filesystem/filesystem-quick-start.md#step-1-install-tidb-cloud-cli).
- Have an owner token or a scoped token with `read,list,write,delete` permissions on an existing directory. The example creates and deletes a child directory there.
- Select the file system and make its token available to `ti`. For available access options, see [Access an Existing File System](/tidb-cloud-filesystem/access-filesystem.md).
- Use Bash or Zsh and keep the same shell open throughout the examples.

## Create a layer

Choose an existing directory within your token's scope. Use `/` with an owner token, or replace it with the directory allowed by your scoped token, such as `/workspace`. Create a unique child directory for the example:

```shell
parent_path="/"
base_path="${parent_path%/}/layer-example-$(date +%s)-$$"
ti fs create-directory --path "$base_path"
```

Then create a layer:

```shell
ti fs create-layer \
  --base-root-path "$base_path" \
  --layer-name agent-task \
  --tag task=review
```

`--base-root-path` determines which part of the base file system the layer overlays.

For all available options, see the [`create-layer` command reference](/ai/ti/reference/ti-fs-create-layer.md).

Save the returned `layer_id` for the remaining commands:

```shell
layer_id="<returned-layer-id>"
```

Use the ID rather than the layer name, which might not be unique.

## Work with and inspect layer changes

Write a sample file to the layer using the returned layer ID:

```shell
printf 'Layer review proposal\n' | ti fs copy-file \
  --from-stdin \
  --to-remote "$base_path/proposal.md" \
  --layer-id "$layer_id"
```

Inspect the layer and its changes:

```shell
ti fs describe-layer --layer-id "$layer_id"
```

List all layers in the selected file system:

```shell
ti fs list-layers --output text
```

Changes that have not been committed remain in the layer. File operations that do not select the layer access the base file system and do not show its uncommitted changes.

Use `copy-file --recursive --layer-id` to copy a directory into the layer. To read or search layer files, mount the layer and use local tools.

### Mount a writable layer

To use local tools, complete the [FUSE prerequisites](/tidb-cloud-filesystem/filesystem-mount.md#choose-a-mount-method) and mount the layer. WebDAV does not support layers.

```shell
layer_mount="$(mktemp -d "$HOME/ti-fs-layer.XXXXXX")"
ti fs mount-file-system \
  --mount-path "$layer_mount" \
  --remote-path "$base_path" \
  --layer-ref "$layer_id" \
  --driver fuse
cat "$layer_mount/proposal.md"
```

Expected output: `Layer review proposal`. To verify isolation, read from the base file system without selecting a layer:

```shell
ti fs read-file --path "$base_path/proposal.md"
```

Expect a not-found error because the layer has not been committed. If the file is visible in the base, stop and inspect the layer selection before proceeding.

## Fork a layer

Close files and unmount the parent before forking so the child starts from the changes you have written.

```shell
ti fs unmount-file-system --mount-path "$layer_mount"
ti fs fork-layer --parent-layer-ref "$layer_id" --layer-name experiment --ttl 1h
```

The command returns the child’s `layer_id`. Use it to mount or inspect the child independently. To discard the child, delete it by its returned ID.

## Merge or discard changes

To publish the parent’s changes, merge it and verify the resulting file in the base file system:

```shell
ti fs merge-layer --layer-id "$layer_id"
ti fs read-file --path "$base_path/proposal.md"
```

The expected output is `Layer review proposal`. If you want to discard the parent’s changes instead, run `ti fs delete-layer --layer-ref "$layer_id"` before merging.

## What's next

- [Mount a File System](/tidb-cloud-filesystem/filesystem-mount.md)
- [TiDB Cloud Filesystem CLI Command Reference](/ai/ti/reference/ti-filesystem.md)
