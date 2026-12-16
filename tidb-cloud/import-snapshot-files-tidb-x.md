---
title: クラウドストレージから {{{ .essential }}} または {{{ .premium }}} にスナップショットファイルをインポートする
summary: Amazon S3 にエクスポートされた Amazon Aurora または RDS for MySQL のスナップショットファイルを {{{ .essential }}} または {{{ .premium }}} にインポートする方法を学びます。
---

# クラウドストレージから {{{ .essential }}} または {{{ .premium }}} にスナップショットファイルをインポートする

Amazon Aurora MySQL または Amazon RDS for MySQL のスナップショットファイルを {{{ .essential }}} または {{{ .premium }}} にインポートできます。スナップショットを AWS から Amazon S3 に Parquet ファイルとしてエクスポートし、その後、エクスポートしたファイルを対象の TiDB Cloud インスタンスにインポートします。

> **Note:**
>
> - {{{ .starter }}} については、[スナップショットファイルをTiDB Cloud Starterにインポートする](/tidb-cloud/import-snapshot-files-serverless.md) を参照してください。{{{ .dedicated }}} については、[{{{ .dedicated }}} にスナップショットファイルをインポートする](/tidb-cloud/import-snapshot-files.md) を参照してください。
> - スナップショットのエクスポートにはテーブルデータのみが含まれます。データベースまたはテーブルのスキーマは含まれません。インポート前に、対象の TiDB Cloud インスタンスで対象のデータベースとテーブルを作成し、すべての対象テーブルが空であることを確認する必要があります。
> - Amazon Aurora MySQL および Amazon RDS for MySQL からのスナップショットエクスポートは、AWS Key Management Service (KMS) を使用して暗号化されます。Amazon S3 の権限に加えて、TiDB Cloud が使用する IAM ロールまたは IAM ユーザーには、エクスポートに使用した KMS キーに対する `kms:Decrypt` および `kms:DescribeKey` 権限が必要です。

## ステップ 1. スナップショットを Amazon S3 にエクスポートする {#step-1-export-the-snapshot-to-amazon-s3}

1. AWS で、インポートしたい Aurora または RDS for MySQL のスナップショットを作成するか、既存のものを選択します。

2. スナップショットを Parquet 形式で Amazon S3 バケットにエクスポートします。Aurora については [Exporting DB cluster data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/export-cluster-data.html) を参照してください。RDS for MySQL については [Exporting DB snapshot data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ExportSnapshot.html) を参照してください。

3. エクスポートタスクが完了するまで待機し、その後、エクスポートタスクのルート URI を記録します。ルート URI は `s3://[bucket_name]/[prefix]/[export_identifier]/` 形式で、`[prefix]` は省略可能です。この URI は [ステップ 3](#step-3-import-snapshot-files) で必要になります。

4. スキップされたテーブルに関する警告がないか AWS のエクスポートタスクを確認し、Amazon S3 内のテーブルフォルダーと、インポート予定のテーブル一覧を比較します。AWS は、エクスポートされた各テーブルのデータを、省略可能な S3 プレフィックス配下の `[export_identifier]/[db_name]/[db_name].[table_name]/` フォルダーに書き込みます。このフォルダーには、Parquet ファイルが直接含まれる場合と、batch index のサブフォルダー内に含まれる場合があります。TiDB Cloud は、各テーブルフォルダー配下の Parquet ファイルを、対応する `${db_name}.${table_name}` テーブルにマッピングします。

    フォルダー構造とファイル命名の詳細については、[データインポートの命名規則](/tidb-cloud/naming-conventions-for-data-import.md#aurora-snapshot) を参照してください。

5. エクスポートに使用した KMS キー ARN を記録します。この ARN は、[ステップ 3](#step-3-import-snapshot-files) で KMS 権限を追加する際に必要です。

> **Tip:**
>
> データベースおよびテーブルのスキーマが必要な場合は、スナップショットと一致するスキーマを持つインスタンスから DDL を取得してください。スナップショット作成後にソーススキーマが変更されている場合は、スナップショットを一時的な Aurora または RDS インスタンスに復元し、そのインスタンスから DDL を抽出してください。

## ステップ 2. 対象テーブルのスキーマを作成する {#step-2-create-the-target-table-schemas}

Aurora および RDS のスナップショットエクスポートにはスキーマファイルが含まれないため、TiDB Cloud は対象テーブルを自動作成できません。インポート前に、対象のデータベースとテーブルを作成し、それらの名前がエクスポートフォルダー構造内のソースデータベース名およびテーブル名と一致していることを確認してください。

1. ソースから取得した DDL を確認し、TiDB 互換になるように調整します。

2. 対象の TiDB Cloud インスタンスで、対象のデータベースとテーブルを作成します。

3. 各対象テーブルが空であることを確認します。テーブルにデータが含まれている場合は、テーブルを truncate する前にデータをバックアップしてください。truncate を実行すると、テーブル内のすべての行が削除されます。代わりに、新しい空のテーブルを用意することもできます。

> **Note:**
>
> インポート開始前に、各対象テーブルは存在しており、かつ空である必要があります。対象テーブルが存在しない、または空でない場合、インポートジョブは失敗します。まずすべての対象テーブルを作成し、それらが空であることを確認してください。

## Step 3. スナップショットファイルをインポートする {#step-3-import-snapshot-files}

> **Note:**
>
> - 以下の手順はすべての {{{ .premium }}} インスタンスに適用されます。{{{ .essential }}} の場合、これらの手順には TiDB バージョン `CLOUD.202603.x` 以降が必要です。
> - {{{ .essential }}} インスタンスが TiDB v8.5.3 以前で動作している場合は、[Import Parquet files](/tidb-cloud/import-parquet-files-serverless.md#step-4-import-parquet-files) の Amazon S3 の手順に従ってスナップショットファイルをインポートしてください。**Destination Mapping** では自動マッピングを有効のままにし、データ形式として **Aurora Snapshot** を選択します。

1. 対象の TiDB Cloud インスタンスの **Import** ページを開きます。

    1. [TiDB Cloud console](https://tidbcloud.com/) にログインし、[**My TiDB**](https://tidbcloud.com/tidbs) ページに移動します。

        > **Tip:**
        >
        > 複数の組織に所属している場合は、まず左上のコンボボックスを使用して対象の組織に切り替えてください。

    2. 対象の TiDB Cloud インスタンス名をクリックして、その概要ページに移動します。

    3. 左側のナビゲーションパネルで **Data** > **Import** をクリックし、**Import** ページを開きます。

2. **Create Import Task** をクリックします。

3. **Source and Target Connection** ページで、以下の情報を入力します。

    - **Import Task Name**: `import-YYYYMMDDHHmm` 形式のデフォルト名をそのまま使用するか、任意の名前を入力します。
    - **Cloud Storage Provider**: **Amazon S3** を選択します。
    - **Source Files URI**: エクスポートタスクのルート S3 URI を入力します。例: `s3://sampledata/export-261125-1600/`。

        > **Note:**
        >
        > 個別の Parquet ファイルやテーブルフォルダではなく、エクスポートタスクのルートを入力してください。TiDB Cloud は Aurora または RDS のスナップショットレイアウトを検出し、すべてのテーブルをマッピングするために完全なフォルダ構造を必要とします。

    - **Access Type**: 対象の TiDB Cloud インスタンスが AWS 上でホストされている場合は、**AWS Role ARN** または **AWS Access Key** を選択します。別のサポート対象クラウドプロバイダ上でホストされている場合は、AWS access key 認証情報を直接入力します。

        **AWS Role ARN** を選択した場合は、次のいずれかの方法を使用します。

      <SimpleTab>
      <div label="AWS CloudFormation (recommended)">

      AWS CloudFormation を使用して role ARN を作成します。

      1. **Role ARN** の下で、**Learn how to create a new IAM role in AWS** をクリックします。
      2. **Add New Role ARN** ダイアログで、**AWS Console with CloudFormation Template** をクリックします。
      3. AWS CloudFormation の **Quick create stack** ページで、**Role Name** を入力します。
      4. CloudFormation が IAM リソースを作成する可能性があることを確認し、**Create stack** をクリックします。
      5. スタックのステータスが `CREATE_COMPLETE` になるまで待ちます。
      6. CloudFormation が作成した IAM ロールを開きます。**Permissions** タブで権限ポリシーを開き、**Edit** をクリックして、次のステートメントをポリシーに追加します。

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

          KMS key ARN をエクスポートに使用したキーに置き換え、ポリシーを保存します。

      7. **Outputs** タブで、**Role ARN** の値をコピーします。

      8. TiDB Cloud に戻り、その値を **Role ARN** フィールドに貼り付けて、**Test Access** をクリックします。

      </div>
      <div label="Manual setup">

      role ARN を手動で作成します。

      1. **Add New Role ARN** ダイアログで、**Having trouble? Create Role ARN manually** を展開し、**TiDB Cloud Account ID** と **TiDB Cloud External ID** をコピーします。

      2. IAM コンソールで、エクスポート用バケットのポリシーを作成します。[IAM console](https://console.aws.amazon.com/iam/) を開き、**Policies** をクリックし、**Create policy** をクリックしてから **JSON** タブをクリックします。次のポリシーを入力します。`your-bucket` はバケット名に、`your-export-prefix` はバケット内のエクスポートタスクルートのパスに、サンプルの KMS key ARN は実際のエクスポートキー ARN に置き換えてください。たとえば `s3://sampledata/export-261125-1600/` の場合、オブジェクトリソースには `arn:aws:s3:::sampledata/export-261125-1600/*` を使用します。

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

          **Next** をクリックし、ポリシー名を入力して、**Create policy** をクリックします。

      3. ロールを作成し、ポリシーをアタッチします。

          - IAM コンソールで **Roles** をクリックし、**Create role** をクリックします。
          - **Trusted entity type** で **AWS account** を選択します。
          - **Another AWS account** を選択し、TiDB Cloud account ID を入力します。
          - **Require external ID** を選択し、TiDB Cloud external ID を入力します。
          - **Next** をクリックし、作成したポリシーを選択して、**Next** をクリックします。
          - ロール名を入力し、**Create role** をクリックします。

      4. ロールを開き、role ARN をコピーします。

      5. TiDB Cloud に戻り、role ARN を **Role ARN** フィールドに貼り付けて、**Test Access** をクリックします。

      role ARN を手動で作成する方法の詳細については、[ロールARNを使用してAmazon S3へのアクセスを設定する](/tidb-cloud/configure-external-storage-access.md#configure-amazon-s3-access-using-a-role-arn) を参照してください。

      </div>
      </SimpleTab>

        AWS access key を使用する場合は、access key ID と secret access key を入力します。IAM ユーザーには、ロールと同じ Amazon S3 および KMS 権限が必要です。**Test Access** をクリックします。

    - **Target Connection**: インポートジョブ用の TiDB ユーザー名とパスワードを入力します。このユーザーには、[Step 2](#step-2-create-the-target-table-schemas) で作成した対象テーブルに対する `SELECT`、`INSERT`、`UPDATE`、`DELETE` 権限が必要です。**Test Connection** をクリックして認証情報を検証します。

4. **Connect and Next** をクリックします。

5. **Source-Target Mapping** ページで **Automatic Mapping** を選択したままにし、**Scan and Pre-Check Mapping** をクリックします。TiDB Cloud はエクスポートルートをスキャンし、各テーブルフォルダに対するマッピングを提案します。

    自動マッピングでは、各テーブルフォルダ配下のすべての Parquet ファイルを 1 つのマッピングにまとめるため、個々の `part-*` ファイルをマッピングする必要はありません。

    > **Note:**
    >
    > スキャン結果で一部のスナップショットファイルをターゲットにマッピングできなかったと報告された場合は、マッピングを更新してから再度 **Scan and Pre-Check Mapping** をクリックしてください。

6. **Pre-check Mapping Results** を確認します。各行について、**Source**、**Data Format**、**Target Database and Table**、**Target Readiness** の各列を確認します。検出されたスナップショットエクスポートでは、**Data Format** 列に **Aurora Snapshot** と表示されます。

    - **Ready** は、ソースがターゲットのデータベースおよびテーブルにマッピングされていることを示します。**Failed** は、マッピングが不完全であることを示します。
    - さらに、[Step 2](#step-2-create-the-target-table-schemas) で説明したとおり、マッピングされた各ターゲットテーブルが存在し、空であることを個別に確認してください。

7. スキャンで Aurora Snapshot が検出されると、**Pre-check Mapping Results** テーブルの下に **Complete Following Steps for Aurora Snapshot** セクションが表示されます。そのセクションで次の手順を完了します。

    - **Create Empty Target Tables** で、マッピングされたすべてのターゲットデータベースとテーブルが存在し、空であることを確認し、**I confirm that all target tables exist and are empty** を選択します。
    - **Grant KMS Permissions** で、ポリシースニペットをコピーし、TiDB Cloud が Amazon S3 バケットにアクセスするために使用する IAM ロールまたは IAM ユーザーに必要な KMS 権限を追加します。AWS access key を使用している場合は、対応する IAM ユーザーのポリシーを更新します。その後、**I confirm that the required KMS permissions have been added to my import IAM role** を選択します。

8. 確認を完了したら、**Start Import** をクリックします。

9. インポートの進行状況が **Completed** と表示されたら、インポートされたテーブルを確認します。