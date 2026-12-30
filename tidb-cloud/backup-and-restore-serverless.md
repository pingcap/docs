---
title: Back Up and Restore TiDB Cloud Starter or Essential Data
summary: TiDB Cloud StarterまたはTiDB Cloud Essentialインスタンスのバックアップと復元方法を学びましょう。
aliases: ['/ja/tidbcloud/restore-deleted-tidb-cluster']
---

# TiDB Cloud StarterまたはEssentialデータのバックアップと復元 {#back-up-and-restore--starter--or-essential-data}

このドキュメントでは、TiDB Cloud StarterまたはTiDB Cloud Essentialインスタンス上のデータのバックアップと復元方法について説明します。

> **Tip:**
>
> TiDB Cloud Dedicatedクラスター上のデータをバックアップおよび復元する方法については、 [TiDB Cloud Dedicatedデータのバックアップと復元](/tidb-cloud/backup-and-restore.md)を参照してください。

## バックアップページを確認する {#view-the-backup-page}

1. [**My TiDB**](https://tidbcloud.com/tidbs)ページで、対象のTiDB Cloud StarterまたはEssentialインスタンスの名前をクリックすると、その概要ページに移動します。

    > **Tip:**
    >
    > 複数の組織に所属している場合は、左上隅のコンボボックスを使用して、まず目的の組織に切り替えてください。

2. 左側のナビゲーションペインで、 **Data** > **Backup**をクリックします。

## 自動バックアップ {#automatic-backups}

TiDB Cloudはデータを自動的にバックアップするため、災害発生時にバックアップスナップショットからデータを復元することで、データ損失を最小限に抑えることができます。

### バックアップ設定について学ぶ {#learn-about-the-backup-setting}

自動バックアップの設定は、 TiDB Cloud StarterインスタンスとTiDB Cloud Essentialインスタンスで異なり、以下の表に示されています。

| バックアップ設定   | TiDB Cloud Starter （無料） | TiDB Cloud Starter （支出限度額 > 0） | TiDB Cloud Essential |
| ---------- | ----------------------- | --------------------------------- | -------------------- |
| Backup Cycle | 毎日                      | 毎日                                | 毎日                   |
| Backup Retention   | 1日                      | 最大30日間                            | 最大30日間               |
| Backup Time   | 固定時間                    | 設定可能                              | 設定可能                 |

> **Note:**
>
> PostgreSQL互換のTiDB Cloud Starterインスタンスは現在パブリックプレビュー期間中は無料ですが、自動バックアップ設定は支出限度額が0より大きいTiDB Cloud Starterインスタンスと同じです。
>
> - バックアップ保持期間は1日から30日まで設定可能です。
> - バックアップ時刻は設定可能です。

- **Backup Cycle**とは、バックアップが実行される頻度のことです。

- **Backup Retention**とは、バックアップが保持される期間のことです。期限切れのバックアップは復元できません。

    - 無料のMySQL互換TiDB Cloud Starterインスタンスの場合、バックアップの保持期間は1日間です。
    - TiDB Cloud Starter （支出限度額が0より大きい場合）またはTiDB Cloud Essentialインスタンスの場合、バックアップの保持期間を1日から30日の間の任意の値に設定できます。デフォルトの保持期間は14日です。

- **Backup Time**とは、バックアップのスケジュールが開始される時刻です。最終的なバックアップ時刻は、設定されたバックアップ時刻よりも遅れる場合があることにご注意ください。

    - 無料のMySQL互換TiDB Cloud Starterインスタンスの場合、バックアップ時間はランダムに固定された時間になります。
    - TiDB Cloud Starter （支出限度額が0より大きい場合）またはTiDB Cloud Essentialインスタンスの場合、バックアップ時刻を30分単位で設定できます。デフォルト値はランダムに固定された時間です。

### バックアップ設定を構成する {#configure-the-backup-setting}

TiDB Cloud Essentialインスタンスのバックアップ時間を設定するには、以下の手順を実行します。

1. TiDB Cloud StarterまたはEssentialインスタンスの[**Backup**](#view-the-backup-page)ページに移動します。

2. **Backup Setting**をクリックしてください。すると**Backup Setting**ウィンドウが開きます。ここで、必要に応じて自動バックアップの設定を構成できます。

3. **Backup Time**で、毎日のバックアップの開始時刻を設定します。

4. **Confirm**をクリックしてください。

## 手動バックアップ {#manual-backups}

TiDBバージョン `CLOUD.202603.x` 以降の {{{ .essential }}} インスタンスでは、重要なデータ削除や元に戻せないスキーマ変更などの高リスクな操作の前に、手動バックアップを作成できます。

> **Note:**
>
> - {{{ .essential }}} インスタンスのTiDBバージョンは、TiDB Cloudコンソールの概要ページで確認できます。
> - TiDBバージョン `v8.5.3` 以前の {{{ .essential }}} インスタンスおよび {{{ .starter }}} では、手動バックアップはサポートされていません。

### 保持と削除 {#retention-and-deletion}

手動バックアップは、明示的に削除するまで保持されます。自動バックアップの保持設定は手動バックアップには適用されません。{{{ .essential }}} インスタンスを削除すると、その手動バックアップは Recycle Bin に移動し、手動で削除するまでそこに保持されます。Recycle Bin 内のバックアップは、削除されるまで引き続き課金対象となります。詳細については、[TiDB Cloudリソースを削除する](/tidb-cloud/delete-tidb-cluster.md) を参照してください。

### コンソールで手動バックアップを作成する {#create-a-manual-backup-in-the-console}

1. {{{ .essential }}} インスタンスの [**Backup**](#view-the-backup-page) ページに移動します。

2. 右上隅の **...** をクリックし、**Manual Backup** をクリックします。

3. 操作を確認します。バックアップが **Backup List** に表示されます。

4. [スナップショット復元](#restore-to-a-new-instance) に使用する前に、バックアップが正常に完了するまで待ちます。

### 手動バックアップを削除する {#delete-a-manual-backup}

1. {{{ .essential }}} インスタンスの [**Backup**](#view-the-backup-page) ページに移動します。インスタンスが削除されている場合は、[Recycle Bin](#restore-from-recycle-bin) でそのバックアップを探します。

2. 削除したい手動バックアップを見つけて、その行の **...** をクリックし、**Delete** をクリックします。

3. 削除を確認します。削除されたバックアップは、データの復元には使用できなくなります。

## 復元する {#restore}

TiDB Cloudは、偶発的なデータ損失や破損が発生した場合にデータを復旧するための復元機能を提供します。

### 復元モード {#restore-mode}

TiDB Cloudは、 TiDB Cloud StarterまたはEssentialインスタンスのスナップショット復元と特定時点への復元をサポートしています。

- **Snapshot Restore**：特定のバックアップスナップショットからデータを新しいTiDB Cloud StarterまたはEssentialインスタンスに復元します。TiDBバージョン `CLOUD.202603.x` 以降の {{{ .essential }}} インスタンスでは、自動バックアップまたは手動バックアップのいずれからでも復元できます。

- **Point-in-Time Restore（PREVIEW）** ： TiDB Cloud Essentialインスタンスを特定の時点の状態に復元します。

    - TiDB Cloud Starterインスタンス：サポートされていません。
    - TiDB Cloud Essentialインスタンス：バックアップ保持期間内の任意の時点に復元できますが、 TiDB Cloud Essentialインスタンスの作成時刻より前、または現在時刻の1分前より後には復元できません。

    特定時点への復元は自動バックアップに適用され、手動バックアップではサポートされていません。

### 復元先 {#restore-destination}

TiDB Cloudは、新しいTiDB Cloud StarterまたはEssentialインスタンスへのデータ復元をサポートしています。

AWS でホストされ、TiDB バージョン `CLOUD.202603.x` 以降を実行している {{{ .essential }}} インスタンスでは、バックアップスナップショットを新しい {{{ .premium }}} インスタンスに復元することもできます。詳細については、[異なるプランタイプから Premium にバックアップを復元する](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type) を参照してください。

### 復元タイムアウト {#restore-timeout}

復元プロセスは通常数分以内に完了します。復元に3時間以上かかる場合は、自動的にキャンセルされ、新しいTiDB Cloud StarterまたはEssentialインスタンスは削除されますが、元のインスタンスは変更されません。

キャンセルされた復元後にデータが破損し、復旧できない場合は、 [TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md)にお問い合わせください。

### 新しいTiDB Cloud StarterまたはEssentialインスタンスに復元します {#restore-to-a-new-instance}

> **Note:**
>
> 元のTiDB Cloud StarterまたはEssentialインスタンスのユーザー認証情報と権限は、新しいTiDB Cloud StarterまたはEssentialインスタンスには復元されません。

新しいTiDB Cloud StarterまたはEssentialインスタンスにデータを復元するには、以下の手順に従ってください。

1. TiDB Cloud StarterまたはEssentialインスタンスの[**Backup**](#view-the-backup-page)ページに移動します。

2. **Restore**をクリックしてください。

3. **Restore Mode**では、特定のバックアップから復元するか、任意の時点から復元するかを選択できます。

     <SimpleTab>
     <div label="Snapshot Restore">

    選択したバックアップスナップショットから復元するには、次の手順を実行します。

    1. **Snapshot Restore**をクリックします。
    2. 復元元のバックアップスナップショットを選択してください。{{{ .essential }}} インスタンスの手動バックアップを復元するには、完了済みの手動バックアップを選択します。

    </div>
     <div label="Point-in-Time Restore">

    TiDB Cloud Essentialインスタンスを特定の時点に復元するには、以下の手順を実行してください。

    1. **Point-in-Time Restore**をクリックします。
    2. 復元したい日時を選択してください。

    </div>
     </SimpleTab>

4. 新しいインスタンスの名前を入力してください。

5. 必要に応じてキャパシティを更新してください。

    - MySQL互換のTiDB Cloud Starterインスタンスの場合、 [無料割り当て](/tidb-cloud/select-cluster-tier.md#usage-quota)よりも多くのリソースが必要な場合は、毎月の支出限度額を設定してください。
    - 新しいTiDB Cloud Essentialインスタンスの場合、TiDBカーネルバージョンに基づいて次のキャパシティ設定を構成し、その後必要に応じて詳細設定を構成してください。

        - CLOUD.202603.x以降で実行される新しいTiDB Cloud Essentialインスタンスでは、デフォルトで**Elastic Mode**が選択され、2,000 RCUの固定**Baseline RCU**が使用されます。キャパシティを制限する必要がある場合は、**Limited Mode**に切り替えて最大RCUを設定してください。最小課金RCUは自動的に計算されます。
        - 以前のTiDBバージョンで実行される新しいTiDB Cloud Essentialインスタンスでは、最小RCUと最大RCUを設定してください。

6. **Restore**をクリックして復元プロセスを開始してください。

復元処理が開始されると、 TiDB Cloud StarterまたはEssentialインスタンスのステータスが**Restoring**に変わります。復元が完了し、ステータスが**Available**に変わるまで、 TiDB Cloud StarterまたはEssentialインスタンスは利用できません。

### Recycle Bin から復元 {#restore-from-recycle-bin}

> **Note:**
>
> TiDB Cloud Starterは、Recycle Bin からの復元をサポートしていません。

Recycle Bin から削除されたTiDB Cloud Essentialインスタンスを復元するには、次の手順を実行します。

1. [TiDB Cloudコンソール](https://tidbcloud.com)で、組織の[**My TiDB**](https://tidbcloud.com/tidbs)ページに移動し、右上隅の**...**をクリックして、 **Recycle Bin**をクリックします。

    > **Tip:**
    >
    > 複数の組織に所属している場合は、左上隅のコンボボックスを使用して、まず目的の組織に切り替えてください。

2. **Recycle Bin**ページで、 **Essential**タブをクリックすると、 TiDB Cloud Essentialインスタンスのごみ箱に移動します。

3. 復元したいTiDB Cloud Essentialインスタンスを見つけて、 **>**ボタンをクリックして、そのインスタンスで使用可能なバックアップを展開します。TiDBバージョン `CLOUD.202603.x` 以降のインスタンスでは、この一覧に手動バックアップが含まれる場合があります。手動バックアップは、明示的に削除するまで引き続き利用できます。

    > **Note:**
    >
    > TiDB Cloud Essentialインスタンス**にバックアップがない**場合、削除されたインスタンスは Recycle Bin に表示されません。

4. 復元したいバックアップの行で、 **...**をクリックし、次に**Restore**を選択します。

5. **Restore**ページで、[新しいインスタンスに復元する](#restore-to-a-new-instance)と同じ手順に従って、バックアップを新しいインスタンスに復元します。

<CustomContent plan="essential">

### 異なるプランタイプからバックアップを復元する {#restore-backups-from-a-different-plan-type}

**Cross Plan Restore** 機能を使用すると、AWS でホストされているアクティブまたは削除済みの {{{ .dedicated }}} クラスターのバックアップスナップショットを、新しい {{{ .essential }}} インスタンスに復元できます。新しいインスタンスは、バックアップと同じクラウドプロバイダーおよびリージョンを使用する必要があります。

1. [**My TiDB**](https://tidbcloud.com/tidbs) ページで、右上隅の **...** をクリックし、**Cross Plan Restore** をクリックします。

2. **Select Backup** ステップで、以下のフィールドを設定し、**Next** をクリックします。

    - **Plan**: **Dedicated** を選択します。
    - **Status**: 既存のクラスターの場合は **Active (From My TiDB)** を、削除済みクラスターの場合は **Deleted (From Recycle Bin)** を選択します。
    - **Cloud Provider**: このフィールドは **AWS** に固定されています。
    - **Project**: ソースクラスターを含むプロジェクトを選択します。ソースバックアップが Recycle Bin 内の削除済み {{{ .dedicated }}} クラスターのものである場合、このフィールドは任意であり、選択したプロジェクトに基づいてクラスターをフィルタリングするためにのみ使用されます。
    - **Cluster Name**: ソースクラスターを選択します。
    - **Backup Snapshot**: 復元するスナップショットを選択します。

3. **Backup Information** を確認し、**Restore to New Instance** を設定します。

    - **Plan**: **Essential** を選択します。
    - **Project** と **Instance Name**: 必要に応じて宛先プロジェクトを選択し、新しいインスタンスの名前を入力します。ロールが `Organization Owner` の場合、プロジェクトの選択は任意です。ロールが `Project Owner` の場合、自分が所有するプロジェクトを選択する必要があります。
    - **Cloud Provider** と **Region**: これらのフィールドはバックアップから引き継がれ、変更できません。
    - 必要に応じて、キャパシティ、暗号化、高可用性を設定します。詳細は、[TiDB Cloud StarterまたはEssentialインスタンスを作成する](/tidb-cloud/create-tidb-cluster-serverless.md) を参照してください。

    > **Note:**
    >
    > 選択したバックアップのリージョンで {{{ .essential }}} を利用できない場合、復元を続行できません。そのリージョンで {{{ .essential }}} を有効にするには [TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md) にお問い合わせいただくか、**Previous** をクリックして別のバックアップを選択してください。

4. 推定月額料金と設定を確認し、**Restore** をクリックして、新しいインスタンスへのバックアップの復元を開始します。

> **Note:**
>
> AWS でホストされ、TiDB バージョン `CLOUD.202603.x` 以降を実行している {{{ .essential }}} インスタンスのバックアップスナップショットを、新しい {{{ .premium }}} インスタンスに復元することもできます。詳細は、[異なるプランタイプから Premium にバックアップを復元する](https://docs.pingcap.com/tidbcloud/backup-and-restore-premium/?plan=premium#restore-backups-from-a-different-plan-type) を参照してください。

</CustomContent>

## 制限事項 {#limitations}

- TiFlashレプリカが有効になっている場合、データの再構築がTiFlash内で行われるため、復元後一定期間は利用できなくなります。
- TiDB Cloud Starterインスタンスでは、手動バックアップはサポートされていません。TiDB Cloud Essentialインスタンスでは、手動バックアップにはTiDBバージョン `CLOUD.202603.x` 以降が必要です。
- 手動バックアップでは、特定時点への復元や、テーブルレベルまたはデータベースレベルのバックアップなどの部分バックアップはサポートされていません。復元のたびに新しいインスタンスが作成されます。既存のインスタンスに手動バックアップを復元することはサポートされていません。
- TiDB Cloud StarterまたはTiDB Cloud Essentialインスタンスで、1 TiBを超えるデータが含まれている場合、デフォルトでは新しいインスタンスへの復元はサポートされません。より大規模なデータセットに関するサポートが必要な場合は[TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md)にお問い合わせください。
