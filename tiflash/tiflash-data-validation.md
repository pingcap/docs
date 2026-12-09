---
title: TiFlash Data Validation
summary: Learn the data validation mechanism and tools for TiFlash.
---

# TiFlash Data validation

This document introduces the data validation mechanism and tools for TiFlash.

Data corruptions are usually caused by serious hardware failures. In such cases, even if you attempt to manually recover data, your data become less reliable.

To ensure data integrity, by default, TiFlash performs basic data validation on data files, using the `City128` algorithm. In the event of any data validation failure, TiFlash immediately reports an error and exits, avoiding secondary disasters caused by inconsistent data. At this time, you need to manually intervene and replicate the data again before you can restore the TiFlash node.

Starting from v5.4.0, TiFlash introduces more advanced data validation features. TiFlash uses the `XXH3` algorithm by default and allows you to customize the validation frame size and algorithm.

## Validation mechanism

DTFile (DeltaTree File) is a storage file TiFlash uses to store data on disk. The TiFlash data validation mechanism is based on DTFile and currently has three versions:

| Data validation mechanism version | State | Validation mechanism | Notes |
| :-- | :-- | :-- |:-- |
| V1 | Deprecated | Hashes are embedded in data files. | |
| V2 | Default validation mechanism for versions < v6.0.0 | Hashes are embedded in data files. | Compared with V1, V2 adds statistics of column data. |
| V3 | Default validation mechanism for versions >= v6.0.0 | Contains metadata, records data validation information, and supports multiple hash algorithms. | Introduced in v5.4.0. |

> **Note:**
>
> V1, V2, and V3 in the preceding table refer to the versions of the validation mechanism that TiFlash uses to validate DTFile data. They are not the values of the DTFile storage format setting [`storage.format_version`](/tiflash/tiflash-configuration.md#format_version).

DTFile is stored in the `stable` folder in the data file directory. All formats currently enabled are in folder format, which means the data is stored in multiple files under a folder with a name like `dmf_<file id>`.

### Use data validation

TiFlash supports both automatic and manual data validation:

* Automatic data validation:

    TiFlash automatically validates data when reading and writing DTFiles. TiFlash uses different versions of the data validation mechanism for DTFiles with different [`storage.format_version`](/tiflash/tiflash-configuration.md#format_version) values:

    - When `storage.format_version` is set to `2`, newly generated DTFiles use the V2 validation mechanism.
    - When `storage.format_version` is set to `3` or higher, newly generated DTFiles use the V3 validation mechanism. Since TiFlash v6.0.0, the default value of this configuration item has been `3` or higher, depending on the TiFlash version.
    - To view the default value and available options for `storage.format_version` in your TiFlash version, refer to [TiFlash configuration file](/tiflash/tiflash-configuration.md#format_version). The default configuration has been extensively tested, and changing it is not recommended.
* Manual data validation:

    Use the `--check` option of `dttool inspect` to check the integrity of a single DTFile. For details, refer to [DTTool documentation](/tiflash/tiflash-command-line-flags.md#dttool-inspect).

> **Warning:**
>
> After you change `storage.format_version`, TiFlash continues to read existing DTFiles in their original format. When compaction subsequently rewrites this data, newly generated DTFiles use the currently configured format. Before rolling back TiFlash, consult the [TiFlash Upgrade Guide](/tiflash-upgrade-guide.md) and confirm that the target version supports the actual file formats of existing DTFiles. For example, after TiFlash v6.0 uses the enhanced validation format, an in-place downgrade to a version earlier than v5.4.0 is not supported. For offline migration of a single DTFile, see [DTTool migrate](/tiflash/tiflash-command-line-flags.md#dttool-migrate).

### Validation tool

In addition to automatic data validation performed when TiFlash reads data, a tool for manually checking data integrity is introduced in v5.4.0. For details, refer to [DTTool](/tiflash/tiflash-command-line-flags.md#dttool-inspect).
