---
title: TiDB Cloud Filesystem Layers
summary: Learn how to isolate file changes in a layer, fork a layer to try alternatives, and merge or discard changes.
---

# TiDB Cloud Filesystem Layers

A file system layer lets you edit files in a shared directory without changing the files that others see in the base file system. For example, two agents can each edit the same file in a separate layer. After you review the results, you can merge one layer into the base file system and delete the other.

File system layers are independent of Git branches and do not require a Git repository.

For step-by-step instructions, see [Manage File System Layers](/tidb-cloud-filesystem/manage-filesystem-layers.md).

> **Note:**
>
> TiDB Cloud Filesystem is currently in public preview. Its features and interfaces are subject to change without notice.

## Layers and the base file system

The base file system is the shared file system that you access when you do not select a layer. When you create a layer, you specify the base path that the layer covers. Changes you make through the layer are visible in that layer and remain separate from the base until you merge them.

Creating a layer does not take a snapshot of the directory. For example, suppose you edit `proposal.md` in a layer but still read `notes.md` from the base file system. If someone updates `notes.md` in the base file system, you can see that update in the layer.

## Fork a layer

To try an alternative without changing your current work, fork the layer before you start the experiment. The new writable child layer inherits the current state of the parent layer. After the fork, changes in the parent and child layers are independent.

For example, you can prepare a draft in the parent layer and edit it in a child layer. If you decide to keep the original draft, delete the child layer and continue working in the parent.

## Merge or discard changes

When you merge a layer, the base file system receives all the changes in that layer. You cannot select individual files to merge. If you merge a child layer, its changes go directly to the base file system, not to the parent layer. If the changes conflict with changes in the base file system, the merge fails.

To discard an experiment, delete the unmerged layer. Deleting a layer does not undo changes already merged into the base file system.

## Boundaries and limitations

- Do not use layers to back up files or control who can access them. To restrict access to file system paths or operations, use [scoped tokens](/tidb-cloud-filesystem/filesystem-authorization.md#scoped-tokens).
- Git-style merge and rebase operations are not supported.
- With TiDB Cloud CLI v0.2.12 or later and LayerFS v36, you can fork only from the current state of a parent layer. You cannot create or mount a checkpoint or roll back a layer.

For command syntax, flags, and output fields, see the [`ti fs` command reference](/ai/ti/reference/ti-filesystem.md).
