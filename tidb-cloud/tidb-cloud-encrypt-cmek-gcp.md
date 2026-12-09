---
title: 使用 Google Cloud 上的客户管理加密密钥进行静态加密
summary: 了解如何使用客户管理加密密钥（CMEK）对托管在 Google Cloud 上的 TiDB Cloud 集群数据进行加密。
---

# 使用 Google Cloud 上的客户管理加密密钥进行静态加密

客户管理加密密钥（Customer-Managed Encryption Key，CMEK）允许你使用完全由自己控制的对称加密密钥来保护 TiDB Cloud Dedicated 集群中的静态数据。该密钥称为 CMEK 密钥。

为某个项目启用 CMEK 后，在该项目中创建的所有集群都会使用 CMEK 密钥对其静态数据进行加密。此外，这些集群生成的任何备份数据也会使用同一密钥进行加密。如果未启用 CMEK，TiDB Cloud 会在 TiDB Cloud Dedicated 集群中的所有数据处于静态时，使用托管密钥对其进行加密。

> **Note:**
>
> CMEK 与 Bring Your Own Key（BYOK，由用户自行提供 API 密钥）类似。使用 BYOK 时，通常由你在本地生成密钥并上传。不过，TiDB Cloud 支持使用在 [Cloud KMS](https://cloud.google.com/kms/docs) 中生成的密钥。

## 限制 {#restrictions}

- 要使用 CMEK，你需要在创建 Dedicated 项目时启用 CMEK，并在创建集群之前完成 CMEK 配置。你无法为现有项目启用 CMEK。
- 在启用了 CMEK 的项目中，你只能创建 [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) 集群。
- 在启用了 CMEK 的项目中，不支持[双 Region 备份](/tidb-cloud/backup-and-restore-concepts.md#dual-region-backup)。
- 对于每个云服务提供商，你可以为每个 Region 配置一个唯一的加密密钥。创建后，Dedicated 项目的 CMEK 配置无法删除或更改。如果你选择了错误的 Google Cloud 项目、Region 或密钥，则需要创建一个新的 Dedicated 项目并重新配置 CMEK。如果服务代理只是失去了对密钥的访问权限，例如因为你回收了该权限，请按[（权限）回收并恢复 CMEK](#revoke-and-restore-cmek)中的说明恢复访问权限。
- 你只能在已配置加密密钥的 Region 中创建集群。
- CMEK 密钥只能被托管在同一云服务提供商且位于同一 Region 的集群使用。
- CMEK 密钥的 key ring 必须与你的集群位于同一 Region。不支持 `global` 和多 Region key ring 位置。

## 前提条件 {#prerequisites}

- 你在组织中拥有 `Organization Owner` 角色。
- 你已有一个启用了 CMEK 的 Dedicated 项目。如果没有，请参见[步骤 1](#step-1-create-a-cmek-enabled-dedicated-project)。
- 将用于存放密钥的 Google Cloud 项目中已启用 [Cloud KMS API](https://console.cloud.google.com/apis/library/cloudkms.googleapis.com)。
- 你在该 Google Cloud 项目中拥有创建 key ring 和密钥、创建密钥版本以及更新密钥 IAM policy 和密钥版本状态的权限。[Cloud KMS Admin](https://cloud.google.com/kms/docs/create-key#required-roles)（`roles/cloudkms.admin`）角色包含这些权限。如果你改用自定义角色，则该角色还必须包含 `cloudkms.cryptoKeyVersions.update`（用于禁用和重新启用密钥版本）以及 `cloudkms.cryptoKeys.update`（用于开启和关闭自动轮转）。请联系你的 Google Cloud 管理员授予所需权限。

## 启用 CMEK {#enable-cmek}

如果你希望使用由自己账户拥有的密钥来加密数据，请执行以下步骤。

### 步骤 1. 创建启用 CMEK 的 Dedicated 项目 {#step-1-create-a-cmek-enabled-dedicated-project}

如果你在组织中拥有 `Organization Owner` 角色，可以按照以下步骤创建启用 CMEK 的项目：

1. 在 [TiDB Cloud console](https://tidbcloud.com) 中，进入你组织的 [**My TiDB**](https://tidbcloud.com/tidbs) 页面，然后点击 **Create Project**。
2. 在弹出的对话框中，输入项目名称。
3. 选择 **Create for Dedicated Cluster** 选项。
4. 选择启用该项目的 CMEK 功能。
5. 点击 **Confirm** 完成项目创建。

### 步骤 2. 添加 CMEK 配置 {#step-2-add-the-cmek-configuration}

> **Note:**
>
> 请确保密钥配置正确，且不存在权限不足或位置不匹配等错误。这些错误可能导致集群错误地使用该密钥创建。

1. 在你组织的 [**My TiDB**](https://tidbcloud.com/tidbs) 页面中，点击左侧导航栏的 **Organization Settings** > **CMEK**。

2. 点击 **Dedicated** 页签，然后点击右上角的 **Add CMEK**。

    > **Note:**
    >
    > 项目列表中仅显示已启用 CMEK 的 Dedicated 项目。

3. 在 **Add CMEK** 页面中，选择目标 **Project**，将 **Cloud Provider** 设置为 **Google Cloud**，然后选择你要创建集群的 **Region**。

4. 在 **Key Name** 区域中，输入密钥名称前缀，然后点击生成后缀旁边的复制图标，以复制**完整密钥名称**。

    > **Warning:**
    >
    > 为了增强安全性，TiDB Cloud 会为你的密钥名称添加唯一后缀。在 Cloud KMS 中创建密钥时，请使用完整密钥名称（前缀加后缀）。完整密钥名称属于敏感信息。请勿在组织外共享或转发。

5. 在你的 Google Cloud 项目中，使用上一步复制的完整密钥名称创建一个 key ring 和一个对称密钥。key ring 必须位于步骤 3 中选择的 Region。

    <SimpleTab groupId="method">
    <div label="Use Google Cloud console" value="console">

    要创建 key ring 和密钥，请执行以下步骤：

    1. 在 [Google Cloud console](https://console.cloud.google.com/) 中，进入 **Security** > **Key Management**。
    2. 点击 **Create key ring**，输入 key ring 名称，选择步骤 3 中选择的 Region，然后点击 **Create**。
    3. 在已创建的 key ring 中，点击 **Create key**。
    4. 在 **Key name** 中，输入从 TiDB Cloud console 复制的完整密钥名称。
    5. 在 **Protection level** 中，选择 **Software** 或 **HSM**（两者都受支持）。
    6. 在 **Key material** 中，保持 **Generated key**。
    7. 在 **Purpose** 中，选择 **Symmetric encrypt/decrypt**。
    8. 点击 **Create**。

    </div>
    <div label="Use gcloud CLI" value="cli">

    运行以下命令。将 `<PROJECT_ID>`、`<KEY_RING>`、`<FULL_KEY_NAME>` 和 `<REGION>` 替换为你自己的值。`--project` （命令行）标记/参数指定要在哪个 Google Cloud 项目中创建密钥。后续步骤中在 TiDB Cloud console 输入密钥资源名称时，请使用相同的 `<PROJECT_ID>`。`--purpose=encryption` （命令行）标记/参数会创建一个用于加密和解密操作的对称密钥。

    ```shell
    gcloud kms keyrings create <KEY_RING> --location=<REGION> --project=<PROJECT_ID>

    gcloud kms keys create <FULL_KEY_NAME> \
        --keyring=<KEY_RING> \
        --location=<REGION> \
        --project=<PROJECT_ID> \
        --purpose=encryption \
        --protection-level=software
    ```

    </div>
    </SimpleTab>

6. 为两个 TiDB Cloud 服务代理都授予该密钥上的 **Cloud KMS CryptoKey Encrypter/Decrypter**（`roles/cloudkms.cryptoKeyEncrypterDecrypter`）角色。这两个授权都必不可少：集群磁盘和备份数据分别由两个不同的 Google 服务代理处理。

    这两个身份会显示在 TiDB Cloud console 的 **Add CMEK** 页面上：

    - **Compute Engine Service Agent (Cluster Disks)**：`service-<PROJECT_NUMBER>@compute-system.iam.gserviceaccount.com`
    - **Cloud Storage Service Agent (Backups)**：`service-<PROJECT_NUMBER>@gs-project-accounts.iam.gserviceaccount.com`

    `<PROJECT_NUMBER>` 是与相应服务代理关联的 Google Cloud 项目编号，而不是 TiDB Cloud Dedicated 项目 ID。请从 TiDB Cloud console 复制这两个完整的服务代理身份。不要假设包含 KMS 密钥的 Google Cloud 项目就是与这些服务代理关联的项目。

    <SimpleTab groupId="method">
    <div label="Use Google Cloud console" value="console">

    要授予该角色，请执行以下步骤：

    1. 在 [Google Cloud console](https://console.cloud.google.com/) 中，进入 **Security** > **Key Management**，然后打开步骤 5 中创建的密钥。
    2. 在 **Permissions** 页签中，点击 **Add principal**。
    3. 在 **New principals** 中，粘贴从 TiDB Cloud console 复制的 **Compute Engine Service Agent** 身份。
    4. 在 **Role** 中，选择 **Cloud KMS CryptoKey Encrypter/Decrypter**。
    5. 点击 **Save**。
    6. 对 **Cloud Storage Service Agent** 身份重复步骤 2 到 5。

    </div>
    <div label="Use gcloud CLI" value="cli">

    运行以下命令。将 `<PROJECT_ID>`、`<KEY_RING>`、`<FULL_KEY_NAME>` 和 `<REGION>` 替换为你自己的值。在第一条命令中，使用 TiDB Cloud console 中显示的 **Compute Engine Service Agent** 身份里的 `<PROJECT_NUMBER>`。在第二条命令中，使用 **Cloud Storage Service Agent** 身份里的 `<PROJECT_NUMBER>`。

    ```shell
    gcloud kms keys add-iam-policy-binding <FULL_KEY_NAME> \
        --keyring=<KEY_RING> \
        --location=<REGION> \
        --project=<PROJECT_ID> \
        --member=serviceAccount:service-<PROJECT_NUMBER>@compute-system.iam.gserviceaccount.com \
        --role=roles/cloudkms.cryptoKeyEncrypterDecrypter

    gcloud kms keys add-iam-policy-binding <FULL_KEY_NAME> \
        --keyring=<KEY_RING> \
        --location=<REGION> \
        --project=<PROJECT_ID> \
        --member=serviceAccount:service-<PROJECT_NUMBER>@gs-project-accounts.iam.gserviceaccount.com \
        --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
    ```

    </div>
    </SimpleTab>

7. 返回 TiDB Cloud console 的 **Add CMEK** 页面，在 **Cloud KMS Key Resource Name** 字段中输入密钥的完整资源名称。资源名称格式如下：

    ```
    projects/<PROJECT_ID>/locations/<REGION>/keyRings/<KEY_RING>/cryptoKeys/<FULL_KEY_NAME>
    ```

    - `<PROJECT_ID>` 是包含 key ring 的 Google Cloud 项目 ID。
    - `<REGION>` 是 key ring 所在的 Region。它必须与步骤 3 中选择的 Region 相同。
    - `<KEY_RING>` 是 key ring 的名称。
    - `<FULL_KEY_NAME>` 是在步骤 4 中复制的完整密钥名称。

8. 点击 **Verify and Add**。TiDB Cloud 会验证该密钥并保存配置。

### 步骤 3. 创建集群 {#step-3-create-a-cluster}

在[步骤 2](#step-2-add-the-cmek-configuration)中已配置的项目下，创建一个托管在 Google Cloud 上的 TiDB Cloud Dedicated 集群。更多信息，请参见[创建 TiDB Cloud Dedicated 集群](/tidb-cloud/create-tidb-cluster.md)。

当你选择云服务提供商和 Region 时，系统会自动匹配相应的加密密钥。如果你的提供商和 Region 没有可用密钥，控制台会显示提示，帮助你创建一个。

> **Note:**
>
> 启用 CMEK 后，TiDB Cloud 会使用 CMEK 密钥同时加密集群节点使用的持久磁盘以及用于集群备份的 Cloud Storage 存储桶。

## 轮转 CMEK {#rotate-cmek}

你可以在 Cloud KMS 中配置[自动密钥轮转](https://cloud.google.com/kms/docs/key-rotation)。启用该轮转后，你无需在 TiDB Cloud 中更新 CMEK 配置。

> **Warning:**
>
> Cloud KMS 轮转会创建新的密钥版本；它不会自动重新加密现有数据。只要集群数据或保留的备份仍依赖较早的密钥版本，就应保持这些版本处于启用状态。禁用所需版本会导致相应数据无法访问，而销毁该版本则可能造成永久性数据丢失。

## （权限）回收并恢复 CMEK {#revoke-and-restore-cmek}

如果你需要临时回收 TiDB Cloud 对 CMEK 密钥的访问权限，请按以下步骤操作：

> **Note:**
>
> 第 2 步会暂停受影响的集群。你不能暂停已启用 [changefeeds](/tidb-cloud/changefeed-overview.md) 或 [Point-in-Time Restore (PITR)](/tidb-cloud/backup-and-restore.md#turn-on-point-in-time-restore) 的集群。暂停之前，请删除所有 changefeeds，并在已启用 PITR 时将其关闭。重新关闭再开启 PITR 会导致以下版本可恢复时间范围无法访问。删除 changefeed 会留下复制缺口：在你重新创建它之前所做的更改不会被复制，并且增量数据默认会保留 24 小时。重新创建 changefeed 后，请从源端补齐这些更改。有关暂停限制的更多信息，请参见 [限制](/tidb-cloud/pause-or-resume-tidb-cluster.md#limitations)。

1. 在 [Google Cloud console](https://console.cloud.google.com/) 中，移除你在[步骤 2](#step-2-add-the-cmek-configuration)中授予的 `roles/cloudkms.cryptoKeyEncrypterDecrypter` 角色绑定。

    > **Note:**
    >
    > 移除密钥级别的角色绑定会回收对该密钥所有版本的访问权限，前提是两个 service agent 都没有在 key ring、project、folder 或 organization 级别被授予具备解密能力的角色。如果存在此类继承的授权，请在其被授予的级别将其移除。移除后，也会同时移除 service agent 对同一作用域内所有其他密钥的访问权限，这可能会影响其他集群和备份，因此请先确认没有其他密钥依赖该授权。或者，你也可以禁用该密钥的所有已启用版本，而不仅仅是当前版本。轮换之前写入的数据和备份仍然受以下版本保护，因此仅禁用最新版本仍会使它们可以被解密。如果该密钥启用了自动轮换，请在回收访问权限期间将其关闭；否则 Google Cloud 会创建一个新的版本，service agent 又可以再次使用它。请记录轮换周期，以便后续恢复。还请记录你禁用了哪些版本，以便在恢复访问时重新启用它们。

2. 在 TiDB Cloud console 中，仅暂停使用此密钥的 TiDB Cloud Dedicated 集群。

> **Note:**
>
> 禁用某个密钥版本并不会立即阻止其被使用。[Cloud KMS](https://docs.cloud.google.com/kms/docs/consistency) 通常会在一分钟内应用更改，但在异常情况下，传播可能需要数小时。[Compute Engine](https://docs.cloud.google.com/compute/docs/disks/customer-managed-encryption#disable_or_destroy_a_cmek) 文档说明，密钥禁用最多可能延迟一小时生效。仅凭某个密钥版本已被禁用，或某个集群已被暂停，并不能确认回收已生效。
>
> 在你回收 TiDB Cloud 对 CMEK 密钥的访问权限后，附加到正在运行的 VM 的 Compute Engine 磁盘在 VM 关闭之前仍然可以访问。在你暂停使用此密钥的集群后，TiDB Cloud 将无法再解密其数据。因此，所有需要访问该密钥的操作（例如恢复已暂停的集群、创建备份和恢复备份）都会失败，直到你恢复访问权限为止。

在回收 TiDB Cloud 对 CMEK 密钥的访问权限后，如果你需要恢复访问权限，请按以下步骤操作：

1. 在 [Google Cloud console](https://console.cloud.google.com/) 中，重新启用你禁用的密钥版本，恢复你为两个 service agent 移除的所有 IAM 角色绑定（在它们最初被授予的级别恢复），并使用你记录的周期重新开启自动轮换。
2. 在 TiDB Cloud console 中，恢复你已暂停的集群。
3. 对于每个你关闭了 PITR 的集群，在 **Backup Setting** 中重新开启 **Point-in-time Restore**。更多信息，请参见 [Point-in-Time Restore](/tidb-cloud/backup-and-restore.md#turn-on-point-in-time-restore)。
4. 重新创建你删除的 changefeeds。更多信息，请参见 [Changefeed overview](/tidb-cloud/changefeed-overview.md)。