---
title: Import Snapshot Files from Cloud Storage into {{{ .essential }}} or {{{ .premium }}}
summary: Learn how to import Amazon Aurora or RDS for MySQL snapshot files exported to Amazon S3 into {{{ .essential }}} or {{{ .premium }}}.
---

# Import Snapshot Files from Cloud Storage into {{{ .essential }}} or {{{ .premium }}}

You can import snapshot files from Amazon Aurora MySQL or Amazon RDS for MySQL into {{{ .essential }}} or {{{ .premium }}}. Export the snapshot from AWS to Amazon S3 as Parquet files, and then import the exported files into your target TiDB Cloud instance.

> **Note:**
>
> - For {{{ .starter }}}, see [Import Snapshot Files into {{{ .starter }}}](/tidb-cloud/import-snapshot-files-serverless.md). For {{{ .dedicated }}}, see [Import Snapshot Files into {{{ .dedicated }}}](/tidb-cloud/import-snapshot-files.md).
> - A snapshot export contains table data only. It does not include the database or table schemas. Before importing, you must create the target databases and tables in your target TiDB Cloud instance, and make sure that every target table is empty.
> - Snapshot exports from Amazon Aurora MySQL and Amazon RDS for MySQL are encrypted using AWS Key Management Service (KMS). In addition to Amazon S3 permissions, the IAM role or IAM user that TiDB Cloud uses must have the `kms:Decrypt` and `kms:DescribeKey` permissions on the KMS key used for the export.

## Step 1. Export the snapshot to Amazon S3

1. In AWS, create or select the Aurora or RDS for MySQL snapshot that you want to import.

2. Export the snapshot to an Amazon S3 bucket in Parquet format. For Aurora, see [Exporting DB cluster data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/export-cluster-data.html). For RDS for MySQL, see [Exporting DB snapshot data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ExportSnapshot.html).

3. Wait for the export task to complete, and then record the export task root URI. The root URI is in the `s3://[bucket_name]/[prefix]/[export_identifier]/` format, where `[prefix]` is optional. You need this URI in [Step 3](#step-3-import-snapshot-files).

4. Check the AWS export task for warnings about skipped tables, and compare the table folders in Amazon S3 with the list of tables you intend to import. AWS writes the data for each exported table to the `[export_identifier]/[db_name]/[db_name].[table_name]/` folder, under the optional S3 prefix. The folder can contain Parquet files directly or in batch index subfolders. TiDB Cloud maps the Parquet files under each table folder to the corresponding `${db_name}.${table_name}` table.

    For more information about the folder structure and file naming, see [Naming Conventions for Data Import](/tidb-cloud/naming-conventions-for-data-import.md#aurora-snapshot).

5. Record the KMS key ARN used for the export. You need this ARN when you add the KMS permissions in [Step 3](#step-3-import-snapshot-files).

> **Tip:**
>
> If you need the database and table schemas, capture the DDL from an instance whose schema matches the snapshot. If the source schema has changed since the snapshot was created, restore the snapshot to a temporary Aurora or RDS instance, and then extract the DDL from that instance.

## Step 2. Create the target table schemas

Because Aurora and RDS snapshot exports do not include schema files, TiDB Cloud cannot create the target tables for you. Before importing, create the target databases and tables, and make sure that their names match the source database and table names in the export folder structure.

1. Review the DDL captured from the source, and adapt it for TiDB compatibility.

2. In your target TiDB Cloud instance, create the target databases and tables.

3. Verify that each target table is empty. If a table contains data, back up the data before you truncate the table. Truncating deletes all rows in the table. You can also prepare a new empty table instead.

> **Note:**
>
> Each target table must exist and be empty before the import starts. If a target table is missing or not empty, the import job fails. Create every target table and make sure that it is empty first.

## Step 3. Import snapshot files

> **Note:**
>
> - The following steps apply to all {{{ .premium }}} instances. For {{{ .essential }}}, these steps require TiDB version `CLOUD.202603.x` or later.
> - If your {{{ .essential }}} instance runs TiDB v8.5.3 or earlier, follow the Amazon S3 steps in [Import Parquet files](/tidb-cloud/import-parquet-files-serverless.md#step-4-import-parquet-files) to import the snapshot files. In **Destination Mapping**, keep automatic mapping enabled and select **Aurora Snapshot** as the data format.

1. Open the **Import** page for your target TiDB Cloud instance.

    1. Log in to the [TiDB Cloud console](https://tidbcloud.com/) and navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page.

        > **Tip:**
        >
        > If you are in multiple organizations, use the combo box in the upper-left corner to switch to your target organization first.

    2. Click the name of your target TiDB Cloud instance to go to its overview page.

    3. In the left navigation panel, click **Data** > **Import** to open the **Import** page.

2. Click **Create Import Task**.

3. On the **Source and Target Connection** page, provide the following information:

    - **Import Task Name**: keep the default name in `import-YYYYMMDDHHmm` format or enter your own.
    - **Cloud Storage Provider**: select **Amazon S3**.
    - **Source Files URI**: enter the export task root S3 URI. For example, `s3://sampledata/export-261125-1600/`.

        > **Note:**
        >
        > Enter the export task root, not an individual Parquet file or table folder. TiDB Cloud needs the complete folder structure to detect the Aurora or RDS snapshot layout and map all tables.

    - **Access Type**: if your target TiDB Cloud instance is hosted on AWS, select **AWS Role ARN** or **AWS Access Key**. If it is hosted on another supported cloud provider, enter your AWS access key credentials directly.

        If you select **AWS Role ARN**, use one of the following methods:

        <SimpleTab>
        <div label="AWS CloudFormation (recommended)">

        Use AWS CloudFormation to create the role ARN:

        1. Under **Role ARN**, click **Learn how to create a new IAM role in AWS**.
        2. In the **Add New Role ARN** dialog, click **AWS Console with CloudFormation Template**.
        3. On the AWS CloudFormation **Quick create stack** page, enter a **Role Name**.
        4. Acknowledge that CloudFormation might create IAM resources, and then click **Create stack**.
        5. Wait until the stack status becomes `CREATE_COMPLETE`.
        6. Open the IAM role that CloudFormation created. On the **Permissions** tab, open the permission policy, click **Edit**, and add the following statement to the policy:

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

            Replace the KMS key ARN with the key that was used for the export, and save the policy.

        7. On the **Outputs** tab, copy the **Role ARN** value.

        8. Return to TiDB Cloud, paste the value into the **Role ARN** field, and click **Test Access**.

        </div>
        <div label="Manual setup">

        Create the role ARN manually:

        1. In the **Add New Role ARN** dialog, expand **Having trouble? Create Role ARN manually**, and copy the **TiDB Cloud Account ID** and **TiDB Cloud External ID**.

        2. In the IAM console, create a policy for the export bucket. Open the [IAM console](https://console.aws.amazon.com/iam/), click **Policies**, click **Create policy**, and then click the **JSON** tab. Enter the following policy. Replace `your-bucket` with your bucket name, `your-export-prefix` with the path of the export task root within the bucket, and the sample KMS key ARN with your export key ARN. For example, for `s3://sampledata/export-261125-1600/`, use `arn:aws:s3:::sampledata/export-261125-1600/*` as the object resource.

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

            Click **Next**, enter a policy name, and click **Create policy**.

        3. Create a role and attach the policy:

            - In the IAM console, click **Roles**, and then click **Create role**.
            - For **Trusted entity type**, select **AWS account**.
            - Select **Another AWS account**, and enter the TiDB Cloud account ID.
            - Select **Require external ID**, and enter the TiDB Cloud external ID.
            - Click **Next**, select the policy that you created, and click **Next**.
            - Enter a role name, and click **Create role**.

        4. Open the role, and copy the role ARN.

        5. Return to TiDB Cloud, paste the role ARN into the **Role ARN** field, and click **Test Access**.

        For more information about creating a role ARN manually, see [Configure Amazon S3 access using a Role ARN](/tidb-cloud/configure-external-storage-access.md#configure-amazon-s3-access-using-a-role-arn).

        </div>
        </SimpleTab>

        If you use AWS access keys, enter the access key ID and secret access key. The IAM user must have the same Amazon S3 and KMS permissions as the role. Click **Test Access**.

    - **Target Connection**: enter the TiDB username and password for the import job. The user must have `SELECT`, `INSERT`, `UPDATE`, and `DELETE` privileges on the target tables you created in [Step 2](#step-2-create-the-target-table-schemas). Click **Test Connection** to validate the credentials.

4. Click **Connect and Next**.

5. On the **Source-Target Mapping** page, keep **Automatic Mapping** selected, and then click **Scan and Pre-Check Mapping**. TiDB Cloud scans the export root and proposes a mapping for each table folder.

    Automatic mapping combines all Parquet files under each table folder into a single mapping, so you do not need to map the individual `part-*` files.

    > **Note:**
    >
    > If the scan reports that some snapshot files could not be mapped to a target, update the mappings and click **Scan and Pre-Check Mapping** again.

6. Review the **Pre-check Mapping Results**. For each row, check the **Source**, **Data Format**, **Target Database and Table**, and **Target Readiness** columns. The **Data Format** column shows **Aurora Snapshot** for a detected snapshot export.

    - **Ready** indicates that the source has been mapped to a target database and table. **Failed** indicates that the mapping is incomplete.
    - Separately verify that each mapped target table exists and is empty as described in [Step 2](#step-2-create-the-target-table-schemas).

7. If the scan detects an Aurora Snapshot, the **Complete Following Steps for Aurora Snapshot** section appears below the **Pre-check Mapping Results** table. Complete the following steps in that section:

    - Under **Create Empty Target Tables**, confirm that all mapped target databases and tables exist and are empty, and then select **I confirm that all target tables exist and are empty**.
    - Under **Grant KMS Permissions**, copy the policy snippet and add the required KMS permissions to the IAM role or IAM user that TiDB Cloud uses to access your Amazon S3 bucket. If you use AWS access keys, update the corresponding IAM user's policy. Then select **I confirm that the required KMS permissions have been added to my import IAM role**.

8. After you complete the confirmations, click **Start Import**.

9. When the import progress shows **Completed**, check the imported tables.
