---
title: Import Snapshot Files into {{{ .starter }}}
summary: Amazon Auroraまたは RDS for MySQL スナップショットファイルを{{{ .starter }}} にインポートする方法を学びます。
---

# スナップショットファイルをTiDB Cloud Starterにインポートする {#import-snapshot-files-into-tidb-cloud-starter-or-essential}

Amazon Auroraまたは RDS for MySQL からTiDB Cloud Starter にスナップショットファイルをインポートできます。まず、これらのスナップショットファイルを Amazon Auroraまたは RDS for MySQL から Parquet ファイルとしてエクスポートする必要があります。インポートを正常に実行するには、データファイルは特定の命名規則に従う必要があります。例えば、各ソースデータファイルは`.parquet`サフィックスを持ち、 `{db_name}.{table_name}/`というフォルダーに保存されている必要があります。詳細については、 [データインポートの命名規則](/tidb-cloud/naming-conventions-for-data-import.md)を参照してください。

スナップショットファイルのインポートプロセスは、他のParquetファイルと同じです。手順については、 [クラウドストレージからApache Parquetファイルをインポートする](/tidb-cloud/import-parquet-files-serverless.md)を参照してください。
