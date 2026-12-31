---
title: TiDB Cloud Premium で TiFlash の容量を管理する
summary: TiDB Cloud Premium で TiFlash を有効化・無効化する方法、容量を変更する方法、および容量に応じた課金の仕組みについて説明します。
---

# TiDB Cloud Premium で TiFlash の容量を管理する

[TiFlash](/tiflash/tiflash-overview.md) は、大規模な集計や結合などの分析クエリを高速化するカラム指向ストレージエンジンです。これにより、同じ TiDB インスタンス上で、リアルタイム分析ワークロードをトランザクションワークロードと並行して実行できます。

新しい TiDB Cloud Premium インスタンスでは、TiFlash はデフォルトで無効になっています。インスタンス作成時、または作成後の任意のタイミングで有効化できます。TiFlash を有効化した後は、SQL ステートメントを使用して、どのテーブルを TiFlash にレプリケートするかを指定できます。

トランザクション処理がワークロードの中心である場合は、追加のコンピュート料金を避けるために TiFlash を無効のままにしておくことができます。

## 容量を選択する {#choose-a-capacity}

TiFlash のコンピューティング容量は Capacity Unit（CU）で表します。1 CU は 1 vCPU に相当します。

TiDB Cloud Premium で設定できる TiFlash の容量は次のとおりです。

| 設定する容量 | コンピューティング容量 |
|---|---|
| 4 CU（デフォルト） | 4 vCPUs |
| 8 CU | 8 vCPUs |
| 16 CU | 16 vCPUs |
| 32 CU | 32 vCPUs |
| 48 CU | 48 vCPUs |
| 64 CU | 64 vCPUs |
| 96 CU | 96 vCPUs |

分析ワークロードの要件に応じて、TiFlash の容量を増減できます。設定した TiFlash の容量は、クエリの負荷に応じて自動的に増減することはありません。

料金の詳細については、[課金](#billing) を参照してください。

## TiFlash を有効化する {#enable-tiflash}

TiDB Cloud Premium インスタンスの作成時、または既存インスタンスの容量を変更する際に、TiFlash を有効化できます。

### インスタンス作成時 {#when-you-create-an-instance}

1. [TiDB Cloud Premium インスタンスを作成する](/tidb-cloud/premium/create-tidb-instance-premium.md) の手順に従います。

2. **Capacity** セクションで、**TiFlash (Columnar) Storage** をオンにします。

3. 希望する **Provisioned Capacity** を選択します。デフォルト値は **4 CU** です。

4. **Summary** セクションで設定内容を確認し、**Create** をクリックします。

> **Note:**
>
> **Summary** セクションに表示される見積もりコストには、TiFlash に割り当てた容量の料金は含まれません。この料金は、選択した容量とその容量が割り当てられている時間に基づいて別途請求されます。

### 既存インスタンスの場合 {#for-an-existing-instance}

1. [TiDB Cloud コンソール](https://tidbcloud.com/) にログインします。

2. **My TiDB** ページで対象インスタンスの名前をクリックし、その **Overview** ページに移動します。

3. **Capacity** セクションで、**Update Capacity** をクリックします。

4. **TiFlash (Columnar) Storage** をオンにし、希望する **Provisioned Capacity** を選択します。

5. 設定内容を確認し、**Update Capacity** をクリックします。

6. インスタンスのステータスが **Active** に変わったら、**Overview** ページで **TiFlash Capacity** を確認します。

> **Note:**
>
> インスタンスのバージョンが古いために TiFlash を設定できない場合は、[TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md) に連絡してアップグレードを依頼してください。

## TiFlash レプリカを作成して確認する {#create-and-verify-tiflash-replicas}

TiFlash を有効化すると、コンピューティング容量が割り当てられます。データレプリケーションは自動的には開始されません。分析したいテーブルに対して TiFlash レプリカを作成する必要があります。

詳細な手順については、[TiFlashレプリカを作成する](/tiflash/create-tiflash-replicas.md) を参照してください。

レプリケーションの進行状況を確認するには、次の SQL ステートメントを実行します。

```sql
SELECT TABLE_SCHEMA, TABLE_NAME, AVAILABLE, PROGRESS
FROM information_schema.tiflash_replica;
```

- `AVAILABLE` は、テーブルの TiFlash レプリカが利用可能かどうかを示します。`1` は利用可能、`0` は利用不可を意味します。
- `PROGRESS` は、`0` から `1` の値でレプリケーションの進行状況を示します。

TiFlash レプリカが利用可能になったら、[TiFlash からデータを読み取る](/tiflash/use-tidb-to-read-tiflash.md) ことができます。

## TiFlash の容量を変更する {#change-tiflash-capacity}

分析ワークロードの変化に応じて、TiFlash に割り当てた容量を調整できます。

1. **My TiDB** ページで、対象インスタンスの名前をクリックします。

2. **Overview** ページで **Capacity** セクションを見つけ、**Update Capacity** をクリックします。

3. **TiFlash (Columnar) Storage** の下で、別の **Provisioned Capacity** を選択します。

4. 設定内容を確認し、**Update Capacity** をクリックします。

5. インスタンスのステータスが **Active** に変わったら、**Overview** ページで更新後の **TiFlash Capacity** を確認します。

## TiFlash を無効化する {#disable-tiflash}

TiFlash が不要になった場合は、TiFlash を無効化して、割り当てた容量に対する課金を停止できます。

TiFlash を無効化する前に、インスタンスからすべての TiFlash レプリカを削除する必要があります。

1. どのテーブルに TiFlash レプリカがあるかを確認します。

    ```sql
    SELECT TABLE_SCHEMA, TABLE_NAME
    FROM information_schema.tiflash_replica;
    ```

2. TiFlash レプリカがある各テーブルに対して、次の SQL ステートメントを実行します。`db_name` と `table_name` は実際のデータベース名とテーブル名に置き換えてください。

    ```sql
    ALTER TABLE db_name.table_name SET TIFLASH REPLICA 0;
    ```

3. `information_schema.tiflash_replica` を再度クエリし、TiFlash レプリカが残っていないことを確認します。

4. インスタンスの **Overview** ページで、**Capacity** セクションを見つけて **Update Capacity** をクリックします。

5. **TiFlash (Columnar) Storage** をオフにし、**Update Capacity** をクリックします。

6. インスタンスのステータスが **Active** に変わったら、**Overview** ページで **TiFlash Capacity** が **Disabled** と表示されていることを確認します。

> **Note:**
>
> TiFlash レプリカを削除しても、TiKV に保存されている元のデータには影響しません。必要になったときに、TiFlash を再度有効化してレプリカを再作成できます。

## スナップショットから復元する {#restore-from-a-snapshot}

スナップショットを新しい TiDB Cloud Premium インスタンスに復元する場合、ソースインスタンスで TiFlash が有効になっていても、新しいインスタンスでは TiFlash はデフォルトで無効です。

復元時には、ソースインスタンスの設定に関係なく、TiFlash を有効化して割り当てる容量を選択できます。

詳細については、[TiDB Cloud Premium のデータをバックアップおよび復元する](/tidb-cloud/premium/backup-and-restore-premium.md) を参照してください。

## 課金 {#billing}

### TiFlash の容量に対する料金 {#tiflash-capacity-charges}

TiFlash のコンピュート料金は、割り当てた容量とその容量を確保していた時間に基づいて別途請求されます。

**TiFlash のコンピュート料金 = 割り当てた CU 数 × 容量を確保していた時間（h） × 対象リージョンの 1 CU-hour あたりの単価**

たとえば、4 CU を 10 時間、その後 8 CU を 2 時間プロビジョニングした場合、合計使用量は 56 CU-hours（4 × 10 + 8 × 2）です。

- 分析クエリが実行されていない場合でも、容量が割り当てられている間は課金が継続されます。
- 容量を変更すると、変更が反映された時点から新しい容量に基づいて課金されます。
- すべての TiFlash レプリカを削除しても、容量に対する課金は継続されます。課金は、TiFlash の無効化が反映された時点で停止します。

カラム指向ストレージは別途課金されます。料金の詳細については、[TiDB Cloud Premium Pricing Details](https://www.pingcap.com/tidb-cloud-premium-pricing-details/) を参照してください。

### TiFlash の料金を確認する {#view-tiflash-charges}

1. [TiDB Cloud コンソール](https://tidbcloud.com) で、左上隅のコンボボックスを使用して対象の組織に切り替えます。

2. 左側のナビゲーションペインで **Billing** をクリックします。**Billing** ページでは、デフォルトで **Bills** タブが表示されます。

3. **Bills** タブで、**Summary by Service** に移動します。

4. **TiDB Cloud Premium** > **TiFlash** を展開して、**TiFlash Capacity** の料金を確認します。

また、[Cost Explorer](/tidb-cloud/tidb-cloud-billing.md#cost-explorer) を使用して、**Cluster** と **Service** でフィルタリングすることで、特定インスタンスの TiFlash 料金を確認することもできます。