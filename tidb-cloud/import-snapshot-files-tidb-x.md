---
title: 从 Cloud Storage 将快照文件导入到 {{{ .essential }}} 或 {{{ .premium }}}
summary: 了解如何将导出到 Amazon S3 的 Amazon Aurora 或 RDS for MySQL 快照文件导入到 {{{ .essential }}} 或 {{{ .premium }}}。
---

# 从 Cloud Storage 将快照文件导入到 {{{ .essential }}} 或 {{{ .premium }}}

你可以将来自 Amazon Aurora MySQL 或 Amazon RDS for MySQL 的快照文件导入到 {{{ .essential }}} 或 {{{ .premium }}}。先将 AWS 中的快照导出为 Amazon S3 上的 Parquet 文件，然后再将导出的文件导入到目标 TiDB Cloud 实例中。

> **Note:**
>
> - 对于 {{{ .starter }}}，请参见[将快照文件导入 TiDB Cloud Starter](/tidb-cloud/import-snapshot-files-serverless.md)。对于 {{{ .dedicated }}}，请参见[将快照文件导入到 {{{ .dedicated }}}](/tidb-cloud/import-snapshot-files.md)。
> - 快照导出仅包含表数据，不包含数据库或表结构。在导入之前，你必须先在目标 TiDB Cloud 实例中创建目标数据库和表，并确保每个目标表都是空的。
> - 来自 Amazon Aurora MySQL 和 Amazon RDS for MySQL 的快照导出使用 AWS Key Management Service (KMS) 加密。除了 Amazon S3 权限外，TiDB Cloud 使用的 IAM role 或 IAM user 还必须对用于导出的 KMS key 具有 `kms:Decrypt` 和 `kms:DescribeKey` 权限。

## 步骤 1. 将快照导出到 Amazon S3 {#step-1-export-the-snapshot-to-amazon-s3}

1. 在 AWS 中，创建或选择你要导入的 Aurora 或 RDS for MySQL 快照。

2. 将快照以 Parquet 格式导出到一个 Amazon S3 存储桶。对于 Aurora，请参见 [Exporting DB cluster data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/export-cluster-data.html)。对于 RDS for MySQL，请参见 [Exporting DB snapshot data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ExportSnapshot.html)。

3. 等待导出任务完成，然后记录导出任务的根 URI。根 URI 的格式为 `s3://[bucket_name]/[prefix]/[export_identifier]/`，其中 `[prefix]` 为可选项。你将在[步骤 3](#step-3-import-snapshot-files)中用到此 URI。

4. 检查 AWS 导出任务中关于已跳过表的警告，并将 Amazon S3 中的表文件夹与计划导入的表列表进行比对。AWS 会将每个已导出表的数据写入可选 S3 前缀下的 `[export_identifier]/[db_name]/[db_name].[table_name]/` 文件夹中。该文件夹可以直接包含 Parquet 文件，也可以包含按批次索引划分的子文件夹。TiDB Cloud 会将每个表文件夹下的 Parquet 文件映射到对应的 `${db_name}.${table_name}` 表。

    有关文件夹结构和文件命名的更多信息，请参见[数据导入的命名约定](/tidb-cloud/naming-conventions-for-data-import.md#aurora-snapshot)。

5. 记录用于导出的 KMS key ARN。在[步骤 3](#step-3-import-snapshot-files)中添加 KMS 权限时，你需要用到此 ARN。

> **Tip:**
>
> 如果你需要数据库和表结构，请从一个数据库结构与该快照一致的实例中获取 DDL。如果自创建快照以来源数据库结构已经发生变化，请先将快照恢复到一个临时的 Aurora 或 RDS 实例，然后再从该实例中提取 DDL。

## 步骤 2. 创建目标表结构 {#step-2-create-the-target-table-schemas}

由于 Aurora 和 RDS 快照导出不包含 schema 文件，TiDB Cloud 无法为你创建目标表。在导入之前，请先创建目标数据库和表，并确保它们的名称与导出文件夹结构中的源数据库名和表名一致。

1. 检查从源端获取的 DDL，并根据 TiDB 兼容性进行调整。

2. 在目标 TiDB Cloud 实例中，创建目标数据库和表。

3. 验证每个目标表都是空的。如果表中包含数据，请先备份数据，再截断该表。截断会删除表中的所有行。你也可以改为准备一个新的空表。

> **Note:**
>
> 在导入开始之前，每个目标表都必须已存在且为空。如果目标表缺失或不为空，导入任务将失败。请先创建所有目标表，并确保它们为空。

## 第 3 步：导入快照文件 {#step-3-import-snapshot-files}

> **Note:**
>
> - 以下步骤适用于所有 {{{ .premium }}} 实例。对于 {{{ .essential }}}，这些步骤要求 TiDB 版本为 `CLOUD.202603.x` 或更高版本。
> - 如果你的 {{{ .essential }}} 实例运行的是 TiDB v8.5.3 或更早版本，请按照 [导入 Parquet 文件](/tidb-cloud/import-parquet-files-serverless.md#step-4-import-parquet-files) 中的 Amazon S3 步骤导入快照文件。在 **Destination Mapping** 中，保持自动映射启用，并选择 **Aurora Snapshot** 作为数据格式。

1. 打开目标 TiDB Cloud 实例的 **Import** 页面。

    1. 登录 [TiDB Cloud console](https://tidbcloud.com/)，然后进入 [**My TiDB**](https://tidbcloud.com/tidbs) 页面。

        > **Tip:**
        >
        > 如果你属于多个组织，请先使用左上角的下拉框切换到目标组织。

    2. 点击目标 TiDB Cloud 实例的名称，进入其实例概览页面。

    3. 在左侧导航面板中，点击 **Data** > **Import**，打开 **Import** 页面。

2. 点击 **Create Import Task**。

3. 在 **Source and Target Connection** 页面，提供以下信息：

    - **Import Task Name**：保留默认名称（格式为 `import-YYYYMMDDHHmm`），或输入你自己的名称。
    - **Cloud Storage Provider**：选择 **Amazon S3**。
    - **Source Files URI**：输入导出任务根目录的 S3 URI。例如，`s3://sampledata/export-261125-1600/`。

        > **Note:**
        >
        > 输入导出任务根目录，而不是单个 Parquet 文件或表目录。TiDB Cloud 需要完整的目录结构来识别 Aurora 或 RDS 快照布局，并映射所有表。

    - **Access Type**：如果目标 TiDB Cloud 实例托管在 AWS 上，请选择 **AWS Role ARN** 或 **AWS Access Key**。如果它托管在其他受支持的云服务提供商上，请直接输入你的 AWS access key 凭证。

        如果你选择 **AWS Role ARN**，请使用以下任一方法：

      <SimpleTab>
      <div label="AWS CloudFormation (recommended)">

      使用 AWS CloudFormation 创建 role ARN：

      1. 在 **Role ARN** 下，点击 **Learn how to create a new IAM role in AWS**。
      2. 在 **Add New Role ARN** 对话框中，点击 **AWS Console with CloudFormation Template**。
      3. 在 AWS CloudFormation 的 **Quick create stack** 页面中，输入 **Role Name**。
      4. 确认 CloudFormation 可能会创建 IAM 资源，然后点击 **Create stack**。
      5. 等待堆栈状态变为 `CREATE_COMPLETE`。
      6. 打开 CloudFormation 创建的 IAM role。在 **Permissions** 选项卡中，打开权限策略，点击 **Edit**，并将以下语句添加到策略中：

          ```json
          {
            "Sid": "ReadExportKmsKey",
            "Effect": "Allow",
            "Action": [
              "kms:Decrypt",
              "kms:DescribeKey"
            ],
            "Resource": "arn:aws:kms:us-east-1:123456789012:key/your-kms-key-id"
          }
          ```

          将 KMS key ARN 替换为导出时使用的密钥，然后保存策略。

      7. 在 **Outputs** 选项卡中，复制 **Role ARN** 的值。

      8. 返回 TiDB Cloud，将该值粘贴到 **Role ARN** 字段中，然后点击 **Test Access**。

      </div>
      <div label="Manual setup">

      手动创建 role ARN：

      1. 在 **Add New Role ARN** 对话框中，展开 **Having trouble? Create Role ARN manually**，并复制 **TiDB Cloud Account ID** 和 **TiDB Cloud External ID**。

      2. 在 IAM 控制台中，为导出存储桶创建策略。打开 [IAM console](https://console.aws.amazon.com/iam/)，点击 **Policies**，点击 **Create policy**，然后点击 **JSON** 选项卡。输入以下策略。将 `your-bucket` 替换为你的存储桶名称，将 `your-export-prefix` 替换为存储桶中导出任务根目录的路径，并将示例 KMS key ARN 替换为你的导出密钥 ARN。例如，对于 `s3://sampledata/export-261125-1600/`，对象资源应使用 `arn:aws:s3:::sampledata/export-261125-1600/*`。

          ```json
          {
            "Version": "2012-10-17",
            "Statement": [
              {
                "Sid": "ReadExportObjects",
                "Effect": "Allow",
                "Action": [
                  "s3:GetObject",
                  "s3:GetObjectVersion"
                ],
                "Resource": "arn:aws:s3:::your-bucket/your-export-prefix/*"
              },
              {
                "Sid": "ListExportBucket",
                "Effect": "Allow",
                "Action": [
                  "s3:ListBucket"
                ],
                "Resource": "arn:aws:s3:::your-bucket"
              },
              {
                "Sid": "ReadExportKmsKey",
                "Effect": "Allow",
                "Action": [
                  "kms:Decrypt",
                  "kms:DescribeKey"
                ],
                "Resource": "arn:aws:kms:us-east-1:123456789012:key/your-kms-key-id"
              }
            ]
          }
          ```

          点击 **Next**，输入策略名称，然后点击 **Create policy**。

      3. 创建 role 并附加该策略：

          - 在 IAM 控制台中，点击 **Roles**，然后点击 **Create role**。
          - 对于 **Trusted entity type**，选择 **AWS account**。
          - 选择 **Another AWS account**，并输入 TiDB Cloud account ID。
          - 选择 **Require external ID**，并输入 TiDB Cloud external ID。
          - 点击 **Next**，选择你创建的策略，然后点击 **Next**。
          - 输入 role 名称，然后点击 **Create role**。

      4. 打开该 role，并复制 role ARN。

      5. 返回 TiDB Cloud，将 role ARN 粘贴到 **Role ARN** 字段中，然后点击 **Test Access**。

      有关手动创建 role ARN 的更多信息，请参见[使用 Role ARN 配置 Amazon S3 访问](/tidb-cloud/configure-external-storage-access.md#configure-amazon-s3-access-using-a-role-arn)。

      </div>
      </SimpleTab>

        如果你使用 AWS access key，请输入 access key ID 和 secret access key。IAM user 必须具有与该 role 相同的 Amazon S3 和 KMS 权限。点击 **Test Access**。

    - **Target Connection**：输入导入任务使用的 TiDB 用户名和密码。该用户必须对你在[第 2 步](#step-2-create-the-target-table-schemas)中创建的目标表具有 `SELECT`、`INSERT`、`UPDATE` 和 `DELETE` 权限。点击 **Test Connection** 以验证凭证。

4. 点击 **Connect and Next**。

5. 在 **Source-Target Mapping** 页面，保持选中 **Automatic Mapping**，然后点击 **Scan and Pre-Check Mapping**。TiDB Cloud 会扫描导出根目录，并为每个表目录建议一个映射关系。

    自动映射会将每个表目录下的所有 Parquet 文件合并为一个映射，因此你无需单独映射各个 `part-*` 文件。

    > **Note:**
    >
    > 如果扫描报告某些快照文件无法映射到目标，请修改映射关系，然后再次点击 **Scan and Pre-Check Mapping**。

6. 查看 **Pre-check Mapping Results**。对于每一行，检查 **Source**、**Data Format**、**Target Database and Table** 和 **Target Readiness** 列。对于检测到的快照导出，**Data Format** 列会显示 **Aurora Snapshot**。

    - **Ready** 表示源已映射到目标数据库和表。**Failed** 表示映射不完整。
    - 另外，请按照[第 2 步](#step-2-create-the-target-table-schemas)中的说明，验证每个已映射的目标表都已存在且为空。

7. 如果扫描检测到 Aurora Snapshot，**Pre-check Mapping Results** 表下方会出现 **Complete Following Steps for Aurora Snapshot** 部分。在该部分中完成以下步骤：

    - 在 **Create Empty Target Tables** 下，确认所有已映射的目标数据库和表都已存在且为空，然后选择 **I confirm that all target tables exist and are empty**。
    - 在 **Grant KMS Permissions** 下，复制策略片段，并将所需的 KMS 权限添加到 TiDB Cloud 用于访问你的 Amazon S3 存储桶的 IAM role 或 IAM user 中。如果你使用 AWS access key，请修改相应 IAM user 的策略。然后选择 **I confirm that the required KMS permissions have been added to my import IAM role**。

8. 完成确认后，点击 **Start Import**。

9. 当导入进度显示为 **Completed** 时，检查已导入的表。