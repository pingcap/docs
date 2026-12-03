---
title: Back Up and Restore {{{ .premium }}} or {{{ .byoc }}} Data
summary: "{{{ .premium }}}インスタンスまたは{{{ .byoc }}}インスタンスのバックアップと復元方法を学びましょう。"
aliases: ['/ja/tidbcloud/restore-deleted-tidb-cluster']
---

# {{{ .premium }}} または {{{ .byoc }}} データをバックアップおよび復元する

このドキュメントでは、{{{ .premium }}} または {{{ .byoc }}} インスタンス上のデータをバックアップおよび復元する方法について説明します。{{{ .premium }}} と {{{ .byoc }}} は、自動バックアップと手動バックアップの両方をサポートしており、必要に応じてバックアップデータを新しいインスタンスに復元できます。

バックアップファイルは、以下のソースから生成される可能性があります。

- アクティブな {{{ .premium }}} または {{{ .byoc }}} インスタンス
- 削除された {{{ .premium }}} または {{{ .byoc }}} インスタンスのバックアップ用の Recycle Bin

> **Tip:**
>
> - {{{ .dedicated }}}クラスター上のデータをバックアップおよび復元する方法については、 [{{{ .dedicated }}}データのバックアップと復元](/tidb-cloud/backup-and-restore.md)を参照してください。
> - {{{ .starter }}}または{{{ .essential }}}インスタンスのデータをバックアップおよび復元する方法については、 [{{{ .starter }}}またはEssentialデータのバックアップと復元](/tidb-cloud/backup-and-restore-serverless.md)を参照してください。

## バックアップページを確認する {#view-the-backup-page}

1. [**My TiDB**](https://tidbcloud.com/tidbs)ページで、対象の{{{ .premium }}}または{{{ .byoc }}}インスタンスの名前をクリックすると、その概要ページに移動します。

    > **Tip:**
    >
    > 複数の組織に所属している場合は、左上隅のコンボボックスを使用して、まず目的の組織に切り替えてください。

2. 左側のナビゲーションペインで、 **Data** > **Backup**をクリックします。

## 自動バックアップ {#automatic-backups}

{{{ .premium }}} と {{{ .byoc }}} は、本番環境向けに強化された自動バックアップ機能を提供します。高頻度スナップショットとログバックアップを組み合わせることで、データの信頼性を確保します。

### 自動バックアップモード {#automatic-backup-modes}

**Backup Settings** で自動バックアップモードを選択できます。利用可能なバックアップの種類、保持期間、および料金モデルは、選択したモードによって異なります。

<CustomContent plan="premium">

| バックアップモード | サポートされるバックアップタイプ | 保持期間と復元オプション | 料金モデル |
| --- | --- | --- | --- |
| **Standard Bundle Mode** | <ul><li>PITR</li><li>時間単位のバックアップスナップショット</li><li>日次バックアップスナップショット</li></ul> | <ul><li>PITR: 7日間</li><li>時間単位スナップショット: 7日間</li><li>日次スナップショット: 33日間</li><li>日次スナップショットは UTC 00:00 に作成されます。</li></ul> | 増分データ量に基づきます。 |
| **Custom Retention Mode** | <ul><li>PITR</li><li>日次バックアップスナップショット</li></ul> | 保持期間は 3日から 33日まで設定できます。PITR と日次スナップショットには、設定した保持期間が適用されます。 | スナップショットサイズに保持期間を乗じて課金されます。各バックアップは個別のオブジェクトとして課金されます。 |

</CustomContent>

<CustomContent plan="byoc">

| バックアップモード | サポートされるバックアップタイプ | 保持期間と復元オプション |
| --- | --- | --- |
| **Standard Bundle Mode** | <ul><li>PITR</li><li>時間単位のバックアップスナップショット</li><li>日次バックアップスナップショット</li></ul> | <ul><li>PITR: 7日間</li><li>時間単位スナップショット: 7日間</li><li>日次スナップショット: 33日間</li><li>日次スナップショットは 00:00 UTC に作成されます。</li></ul> |
| **Custom Retention Mode** | <ul><li>PITR</li><li>日次バックアップスナップショット</li></ul> | 保持期間は 3日から 33日まで設定できます。PITR と日次スナップショットには、設定した保持期間が適用されます。 |

</CustomContent>

PITR を使用すると、保持期間内の任意の時点にデータを復元できます。スナップショットを使用すると、保持期間内にある特定の時間単位または日次のスナップショットからデータを復元できます。

### 自動バックアップを構成する {#configure-automatic-backups}

1. [**My TiDB**](https://tidbcloud.com/tidbs) ページで、対象の {{{ .premium }}} または {{{ .byoc }}} インスタンス名をクリックします。

2. 左側のナビゲーションペインで、**Data** > **Backup** をクリックします。

3. 右上隅で **...** をクリックし、**Backup Settings** をクリックします。

4. 自動バックアップモードを選択します。

    - **Standard Bundle Mode** は、PITR、時間単位のスナップショット、および日次スナップショットに対して事前定義された設定を使用します。
    - **Custom Retention Mode** では、自動バックアップの保持期間と日次バックアップ時刻を指定できます。

5. **Custom Retention Mode** を選択した場合は、以下の設定を構成します。それ以外の場合は、この手順をスキップします。

    - **Backup Retention**: 3日から 33日の保持期間を選択します。デフォルト値は 7日です。
    - **Daily Backup Time**: 日次スナップショットの時刻を選択します。タイムゾーンはこの設定の横に表示されます。

6. **Overview** セクションを確認し、**Save** をクリックします。

    Overview には、選択したバックアップモードで有効になるバックアップの種類、対応する保持期間、および利用可能な復元オプションが表示されます。

<CustomContent plan="byoc">

> **Note:**
>
> - BYOC インスタンスの場合、TiDB Cloud はバックアップまたは復元操作に対して料金を請求しません。クラウドアカウント内のバックアップファイルのストレージおよびデータ転送コストはお客様の負担となります。復元操作によってクラウドアカウント内にノードがプロビジョニングされる場合があり、そのプロビジョニングされた vCPU コストもお客様の負担となります。
> - [バックアップモードを切り替える](#switch-between-automatic-backup-modes) か、保持期間を短縮すると、TiDB Cloud は新しい保持期間より古い既存の自動バックアップを完全に削除する場合があります。この操作は元に戻せません。

</CustomContent>

<CustomContent plan="premium">

> **Note:**
>
> - Custom Retention Mode の料金は、スナップショットのサイズと保持期間に基づいて決まります。PITR はパブリックプレビュー期間中、一時的に無料です。詳細は [TiDB Cloud Premium Pricing Details](https://www.pingcap.com/tidb-cloud-premium-pricing-details) を参照してください。
> - [バックアップモードを切り替える](#switch-between-automatic-backup-modes) か、保持期間を短縮すると、TiDB Cloud は新しい保持期間より古い既存の自動バックアップを完全に削除する場合があります。この操作は元に戻せません。

</CustomContent>

### 自動バックアップモードを切り替える {#switch-between-automatic-backup-modes}

**Standard Bundle Mode** と **Custom Retention Mode** を切り替えるには、次の手順を実行します。

1. インスタンスの [**Backup**](#view-the-backup-page) ページに移動します。
2. 右上隅の **...** をクリックし、**Backup Settings** をクリックします。
3. 表示されたダイアログで、新しいモードを選択します。

    - **Custom Retention Mode** に切り替える場合は、バックアップ保持期間と毎日のバックアップ時刻を設定する必要があります。
    - **Standard Bundle Mode** に切り替える場合は、保持期間と毎日のバックアップ時刻が標準バンドルのデフォルト値にリセットされます。

4. **Overview** セクションで保持設定を確認し、**Save** をクリックします。

<CustomContent plan="premium">

変更を保存すると、以降の自動バックアップは、選択したモードの料金モデルに従って課金されます。

</CustomContent>

新しい保持期間が現在の保持期間より短い場合、確認ダイアログに、新しい保持期間を超えて古くなり完全に削除される自動バックアップが一覧表示されます。これらのバックアップが不要であることを確認したうえでのみ、この操作を確定してください。

### バックアップの保護 {#backup-protection}

データ損失を防ぎ、リカバリポイントを保持できるようにするため、TiDB Cloud はインスタンスの**最新の成功した自動バックアップ**を、その保持期間が終了するまで保護します。そのため、インスタンスが削除された後でも、この保護された最新バックアップを手動で削除できません。削除を試みると、コンソールには、そのバックアップは保護されており、有効期限が切れる前には削除できないことを説明するメッセージが表示されます。

### バックアップファイルを削除する {#delete-backup-files}

{{{ .premium }}} または {{{ .byoc }}} インスタンスの既存のバックアップファイルを削除するには、以下の手順を実行してください。

1. インスタンスの[**Backup**](#view-the-backup-page)ページに移動します。

2. 削除したいバックアップファイルを見つけて、 **Action**列の**...** > **Delete**をクリックします。

    > **Note:**
    >
    > データ損失を防ぐため、TiDB Cloud はインスタンスの**最新の成功した自動バックアップ**を保護します。これを削除しようとすると、コンソールに、このバックアップは保護されており、有効期限が切れるまで削除できないことを説明するメッセージが表示されます。
    > TiDB Cloud で `Organization Owner` または `Project Owner` ロールを持っている場合は、最新の成功した自動バックアップ以外の自動バックアップ、または手動バックアップを削除できます。

## 手動バックアップ {#manual-backups}

自動バックアップに加えて、{{{ .premium }}} と {{{ .byoc }}} は手動バックアップもサポートしています。手動バックアップは、管理された確実な復元ポイントを提供します。システムアップグレード、重要なデータの削除、元に戻せないスキーマや設定の変更など、リスクの高い操作を実行する前に、手動バックアップを作成することを強くお勧めします。

### 主な特徴 {#key-characteristics}

- **保持と削除**：自動バックアップとは異なり、手動バックアップは保持ポリシーに基づいて自動的に削除されません。明示的に削除するまで保持されます。インスタンスを削除すると、その手動バックアップはごみ箱に移動し、手動で削除するまでそこに残ります。

<CustomContent plan="premium">

- **保存場所**：手動バックアップは、TiDBが管理するクラウドストレージに保存されます。

- **コスト**：手動バックアップは、削除するまで保持されるため、追加料金が発生します。

</CustomContent>

<CustomContent plan="byoc">

- **保存場所**：手動バックアップは、お客様のクラウドアカウントに保存されます。

- **コスト**：TiDB Cloud はバックアップまたは復元操作に対して料金を請求しません。クラウドアカウント内のバックアップファイルのストレージおよびデータ転送コストはお客様の負担となります。

</CustomContent>

- **制限事項**：手動バックアップは、ポイントインタイムリカバリ（PITR）や部分バックアップ（テーブルレベルまたはデータベースレベルのバックアップなど）をサポートしていません。手動バックアップを既存のインスタンスに復元できません。復元操作ごとに新しいインスタンスが作成されます。

- **権限**： `Organization Owner`と`Instance Manager`の両方が手動バックアップを作成できます。システム管理の手動バックアップを復元できるのは`Organization Owner`のみです。

### 手動バックアップを作成する {#create-a-manual-backup}

1. インスタンスの[**Backup**](#view-the-backup-page)ページに移動します。

2. 右上隅の**...**をクリックし、次に**Manual Backup**をクリックします。

3. 操作を確認します。バックアップが作成されると、**Backup List** に表示されます。

TiDB Cloudコンソールでは、外部ストレージの認証情報を入力することなく、手動バックアップを直接復元できます。

## 復元する {#restore}

TiDB Cloudは、偶発的なデータ損失や破損が発生した場合にデータを復旧するための復元機能を提供します。アクティブなインスタンスのバックアップ、または Recycle Bin 内の削除されたインスタンスから復元できます。

### 復元モード {#restore-mode}

TiDB Cloudは、インスタンスのスナップショット復元と特定時点への復元をサポートしています。

- **Snapshot Restore**：特定のバックアップスナップショットからインスタンスを復元します。この方法は、自動バックアップと手動バックアップの両方の復元に使用できます。**Backup List**では、手動バックアップには**Manual**タイプと**Permanent**有効期限ステータスが表示されます。

- **Point-in-Time Restore**：インスタンスを特定の時点の状態に復元します。

    - Premium または BYOC インスタンス：過去 7 日間の任意の時点に復元できますが、インスタンスの作成時刻より前、または現在時刻の 1 分前より後の時点には復元できません。なお、手動バックアップでは PITR はサポートされていません。

### 復元先 {#restore-destination}

TiDB Cloudは、新しいインスタンスへのデータ復元をサポートしています。

### 新しい {{{ .premium }}} または {{{ .byoc }}} インスタンスに復元する {#restore-to-a-new-instance}

データを新しい {{{ .premium }}} または {{{ .byoc }}} インスタンスに復元するには、以下の手順を実行してください。

1. インスタンスの[**Backup**](#view-the-backup-page)ページに移動します。

2. **Restore**をクリックしてください。

3. **Select Backup**ページで、使用する**Restore Mode**を選択します。特定のバックアップスナップショットから復元することも、特定の時点に復元することもできます。

     <SimpleTab>
     <div label="Snapshot Restore">

    選択したバックアップスナップショットから復元するには、次の手順を実行します。

    1. **Snapshot Restore**をクリックします。
    2. 復元元のバックアップスナップショットを選択してください。

    </div>
     <div label="Point-in-Time Restore">

    Premium または BYOC インスタンスの特定の時点に復元するには、以下の手順を実行してください。

    1. **Point-in-Time Restore**をクリックします。
    2. 復元したい日時を選択してください。

    </div>
     </SimpleTab>

4. **Next**をクリックして、 **Restore to a New Instance**ページに進んでください。

    <CustomContent plan="premium">

    CMEK で保護された {{{ .premium }}} バックアップの場合は、新しいインスタンスを設定する前に、対応するソースキーを確認してください。このキーは、元のクラウドプロバイダーとリージョンで登録済みかつ利用可能である必要があります。登録されていない場合は、続行する前に `Organization Owner` が元のキーを登録して認可する必要があります。復元後のインスタンスに対して別のキーを選択したり、CMEK を無効にしたりすることはできません。詳細については、[暗号化されたバックアップから復元する](/tidb-cloud/premium/enhanced-data-encryption-premium.md#restore-from-an-encrypted-backup)を参照してください。

    </CustomContent>

5. 復元用に新しい {{{ .premium }}} または {{{ .byoc }}} インスタンスを構成します。<CustomContent plan="premium">[{{{ .premium }}}インスタンスを作成する](/tidb-cloud/premium/create-tidb-instance-premium.md)</CustomContent><CustomContent plan="byoc">[{{{ .byoc }}} インスタンスを作成する](/tidb-cloud/byoc/create-tidb-instance-byoc.md)</CustomContent> の手順に従ってください。

    <CustomContent plan="byoc">

    {{{ .byoc }}} の場合は、バックアップと同じクラウドプロバイダーおよびリージョンにあるアクティブなリソースプールを選択します。復元されたインスタンスは、選択したリソースプールの高可用性モードを継承します。同じバックアップをゾーンリソースプールまたはリージョンリソースプールに復元できます。適切なリソースプールがない場合は、`Organization Owner` がインスタンスを復元する前に作成できます。その他のロールではリソースプールを作成できません。詳細については、[リソースプールを作成する](/tidb-cloud/byoc/create-resource-pool-byoc.md) を参照してください。

    選択したリソースプールに Pool vCPU Limit が設定されており、現在プロビジョニングされている vCPU がその制限以上である場合、TiDB Cloud は警告を表示し、そのリソースプールにはインスタンスを復元できません。続行するには、リソースプールの詳細ページに移動して Pool vCPU Limit を増やすか無効にするか、別のリソースプールを選択してください。

    > **Note:**
    >
    > 現在プロビジョニングされている vCPU が Pool vCPU Limit を下回っている場合でも、インスタンスを復元すると、プロビジョニングされる vCPU の合計がその制限を超える可能性があります。これにより、リソースのスケーリングが制約され、リソースプール内のすべてのインスタンスのパフォーマンスが低下する可能性があります。インスタンスを復元する前に、リソースプールに十分な vCPU キャパシティがあることを確認してください。必要に応じて、Pool vCPU Limit を増やすか無効にするか、別のリソースプールを選択してください。

    </CustomContent>

    > **Note:**
    >
    > 新しいインスタンスは、デフォルトではバックアップと同じクラウドプロバイダーとリージョンを使用します。

6. **Restore**をクリックして復元プロセスを開始してください。

    復元処理が開始されると、インスタンスの状態は最初に**Creating**に変わります。作成が完了すると、 **Restoring**に変わります。復元が完了し、状態が**Available**に変わるまで、インスタンスは利用できません。

### Recycle Bin から復元 {#restore-from-recycle-bin}

削除した {{{ .premium }}} または {{{ .byoc }}} インスタンスを Recycle Bin から復元するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)で、組織の[**My TiDB**](https://tidbcloud.com/tidbs)ページに移動し、右上隅の**...**をクリックして、 **Recycle Bin**をクリックします。

    > **Tip:**
    >
    > 複数の組織に所属している場合は、左上隅のコンボボックスを使用して、まず目的の組織に切り替えてください。

2. **Recycle Bin**ページで、<CustomContent plan="premium">**Premium**</CustomContent><CustomContent plan="byoc">**BYOC**</CustomContent> タブをクリックして、<CustomContent plan="premium">{{{ .premium }}}</CustomContent><CustomContent plan="byoc">{{{ .byoc }}}</CustomContent> インスタンスのごみ箱に移動します。

3. 復元したい<CustomContent plan="premium">{{{ .premium }}}</CustomContent><CustomContent plan="byoc">{{{ .byoc }}}</CustomContent>インスタンスを見つけて、**>** ボタンをクリックし、そのインスタンスで利用可能なバックアップを展開します。

4. 復元したいバックアップの行で、 **...**をクリックし、次に**Restore**を選択します。

5. **Restore**ページで、[新しいインスタンスに復元する](#restore-to-a-new-instance)と同じ手順に従って、バックアップを新しいインスタンスに復元します。

<CustomContent plan="premium">

### 別のプランタイプからバックアップを復元する {#restore-backups-from-a-different-plan-type}

**Cross Plan Restore** 機能を使用すると、次のいずれかのソースからバックアップスナップショットを新しい {{{ .premium }}} インスタンスに復元できます。

- AWS でホストされているアクティブまたは削除済みの {{{ .dedicated }}} クラスターのバックアップスナップショット
- TiDB バージョン `CLOUD.202603.x` 以降で実行され、AWS でホストされているアクティブまたは削除済みの {{{ .essential }}} インスタンスのバックアップスナップショット

新しいインスタンスは、バックアップと同じクラウドプロバイダーおよびリージョンを使用する必要があります。

{{{ .dedicated }}} クラスターまたは {{{ .essential }}} インスタンスによって生成されたバックアップを新しい {{{ .premium }}} インスタンスに復元するには、次の手順に従ってください。

1. [**My TiDB**](https://tidbcloud.com/tidbs) ページで、右上隅の **...** をクリックし、**Cross Plan Restore** をクリックします。

2. **Select Backup** ステップで、以下のフィールドを設定し、**Next** をクリックします。

    - **Plan**: バックアップのソースに合わせて **Dedicated** または **Essential** を選択します。
    - **Status**: 既存のクラスターまたはインスタンスの場合は **Active (From My TiDB)** を、削除済みのクラスターまたはインスタンスの場合は **Deleted (From Recycle Bin)** を選択します。
    - **Cloud Provider**: このフィールドは **AWS** に固定されています。
    - **Project**: ソースクラスターまたはインスタンスを含むプロジェクトを選択します。以下の点に注意してください。
        - ソースバックアップがアクティブな {{{ .essential }}} インスタンス、または Recycle Bin 内の削除済み {{{ .dedicated }}} クラスターからのものである場合、このフィールドは任意であり、選択したプロジェクトに基づいてインスタンスまたはクラスターをフィルタリングするためにのみ使用されます。
        - ソースバックアップが Recycle Bin 内の削除済み {{{ .essential }}} インスタンスからのものである場合、このフィールドは不要であり、コンソールには表示されません。
    - **Cluster Name** または **Instance Name**（選択したソースプランによって異なります）: ソースクラスターまたはインスタンスを選択します。
    - **Backup Snapshot**: 復元するスナップショットを選択します。

3. **Backup Information** を確認し、**Restore to New Instance** を設定します。

    - **Plan**: **Premium** を選択します。
    - **Project** と **Instance Name**: 必要に応じて復元先プロジェクトを選択し、新しいインスタンスの名前を入力します。ロールが `Organization Owner` の場合、プロジェクトの選択は任意です。ロールが `Project Owner` の場合、自分が所有するプロジェクトを選択する必要があります。
    - **Cloud Provider** と **Region**: これらのフィールドはバックアップから引き継がれ、変更できません。
    - 必要に応じて、キャパシティと高可用性を設定します。詳細については、[TiDB Cloud Premiumインスタンスを作成する](/tidb-cloud/premium/create-tidb-instance-premium.md)を参照してください。
    - ソースバックアップに基づいて、新しいインスタンスの暗号化を設定します。詳細については、[Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md#restore-from-an-encrypted-backup)を参照してください。

        - **{{{ .essential }}} バックアップ**: 新しいインスタンスは、バックアップのデータベースレイヤー暗号化設定を継承します。バックアップでサービス管理暗号化キー（SMEK）を使用している場合、新しいインスタンスは同じキーを使用します。復元中に、カスタマー管理暗号化キー（CMEK）を含む別のキーを選択することはできません。データベースレイヤー暗号化がオフだった場合、復元中もオフのままです。
        - **{{{ .dedicated }}} バックアップ**: ソースバックアップの暗号化設定とは独立して、新しいインスタンスに対してデータベースレイヤー暗号化を有効にするかどうかを選択できます。デフォルトのストレージレイヤー暗号化のみを使用するには Enhanced Data Encryption をオフのままにし、データベースレイヤー暗号化を追加するには有効にします。CMEK を使用するには、同じ AWS リージョン内で {{{ .premium }}} 用に登録されたキーを選択します。ソースバックアップで CMEK を使用している場合、新しいインスタンスに対して選択した暗号化設定に関係なく、TiDB Cloud がバックアップを読み取れるように、元のキーを有効かつ認可された状態に保ってください。

    > **Note:**
    >
    > 選択したバックアップリージョンで {{{ .premium }}} を利用できない場合、復元を続行できません。そのリージョンで {{{ .premium }}} を有効にするには [TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md) に連絡するか、**Previous** をクリックして別のバックアップを選択してください。

4. 推定月額料金と設定を確認し、**Restore** をクリックしてバックアップの新しいインスタンスへの復元を開始します。

</CustomContent>

### クラウドストレージからバックアップを復元する {#restore-backups-from-cloud-storage}

<CustomContent plan="premium">

{{{ .premium }}} は、クラウドストレージ（Amazon S3 や Alibaba Cloud Object Storage Service（OSS）など）から新しいインスタンスへのバックアップの復元をサポートしています。この機能は、{{{ .dedicated }}} クラスターまたは TiDB Self-Managed クラスターから生成されたバックアップと互換性があります。

</CustomContent>

<CustomContent plan="byoc">

{{{ .premium }}} と {{{ .byoc }}} は、クラウドストレージ（Amazon S3 など）から新しいインスタンスへのバックアップの復元をサポートしています。この機能は、{{{ .dedicated }}} クラスターまたは TiDB Self-Managed クラスターから生成されたバックアップと互換性があります。

</CustomContent>

<CustomContent plan="premium">

> **Note:**
>
> - 現在、復元対象としてサポートされているのは、**Amazon S3** および **Alibaba Cloud OSS** に保存されているバックアップのみです。
> - バックアップの復元は、ストレージバケットと同じクラウドプロバイダーでホストされている新しいインスタンスにのみ可能です。
> - CMEK で保護された {{{ .dedicated }}} バックアップの場合は、元のキーを有効な状態に保ち、バックアップを復号できるよう認可しておいてください。また、元のクラウドプロバイダーおよびリージョン内の新しい {{{ .premium }}} インスタンスに、登録済みの {{{ .premium }}} キー（同じキーまたはそのリージョン内の別の登録済みキー）を使用して復元してください。詳細については、[暗号化されたバックアップから復元する](/tidb-cloud/premium/enhanced-data-encryption-premium.md#restore-from-an-encrypted-backup)を参照してください。
> - データベースレイヤー暗号化を使用していないバックアップの場合、インスタンスとストレージバケットが異なるリージョンにあると、追加のリージョン間データ転送料金が発生する可能性があります。

</CustomContent>

<CustomContent plan="byoc">

> **Note:**
>
> - 現在、復元対象としてサポートされているのは、**Amazon S3** に保存されているバックアップのみです。
> - バックアップの復元は、ストレージバケットと同じクラウドプロバイダーがホストする新しいインスタンスにのみ可能です。
> - インスタンスとストレージバケットが異なるリージョンに配置されている場合、リージョン間データ転送料金が別途発生する可能性があります。

</CustomContent>

#### 手順 {#steps}

開始する前に、バックアップファイルにアクセスするための十分な権限を持つアクセスキーとシークレットキーを用意してください。

クラウドストレージからバックアップを復元するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)にログインし、[**My TiDB**](https://tidbcloud.com/tidbs) ページに移動します。右上隅の **...** をクリックし、<CustomContent plan="premium">**Restore from Cloud Storage to Premium**</CustomContent><CustomContent plan="byoc">**Restore from Cloud Storage to BYOC**</CustomContent> をクリックします。

2. **Select Backup** セクションで、以下の情報を入力します。

    <CustomContent plan="premium">

    - **Cloud Provider**: バックアップファイルが保存されているクラウドプロバイダーを選択します。
    - **Region**: バックアップファイルが Alibaba Cloud OSS に保存されている場合は、バケットのリージョンを選択または入力します。
    - **Backup Files URI**: バックアップファイルを含む最上位フォルダーの URI を入力します。
    - **Access Key ID**: アクセスキー ID を入力します。
    - **Access Key Secret**: アクセスキーシークレットを入力します。

    </CustomContent>

    <CustomContent plan="byoc">

    - **Cloud Provider**: このフィールドは **Amazon S3** に固定されています。現在、BYOC は Amazon S3 からのバックアップ復元のみをサポートしています。
    - **Backup Files URI**: バックアップファイルを含む最上位フォルダーの URI を入力します。
    - **Access Key ID**: アクセスキー ID を入力します。
    - **Access Key Secret**: アクセスキーシークレットを入力します。

    </CustomContent>

    > **Tip:**
    >
    > ストレージバケットのアクセスキーを作成するには、[AWSアクセスキーを使用してAmazon S3へのアクセスを設定する](#configure-amazon-s3-access-using-an-aws-access-key)<CustomContent plan="premium">および[Alibaba Cloud OSSへのアクセスを設定する](#configure-alibaba-cloud-oss-access)</CustomContent>を参照してください。

3. **Verify Backup** をクリックします。検証が成功したら、右側の概要でバックアップリージョン、バックアップ時刻、および TiDB バージョンを確認します。

4. 同じページの <CustomContent plan="premium">**Restore to a New Premium Instance**</CustomContent><CustomContent plan="byoc">**Restore to a New BYOC Instance**</CustomContent> セクションで、新しいインスタンスを設定します。必要に応じて復元先プロジェクトを選択し、インスタンス名を入力して、リージョンとキャパシティを設定します。クラウドプロバイダーはバックアップストレージのプロバイダーと一致している必要があります。設定の詳細については、<CustomContent plan="premium">[TiDB Cloud Premiumインスタンスを作成する](/tidb-cloud/premium/create-tidb-instance-premium.md)</CustomContent><CustomContent plan="byoc">[{{{ .byoc }}} インスタンスを作成する](/tidb-cloud/byoc/create-tidb-instance-byoc.md)</CustomContent>を参照してください。

    <CustomContent plan="byoc">

    {{{ .byoc }}} では、対象のクラウドプロバイダーとリージョンに一致するアクティブなリソースプールを選択してください。復元されたインスタンスは、選択したリソースプールの高可用性モードを継承します。同じバックアップをゾーンリソースプールまたはリージョンリソースプールに復元できます。適切なリソースプールがない場合は、`Organization Owner` がインスタンスを復元する前に作成できます。その他のロールではリソースプールを作成できません。詳細については、[リソースプールを作成する](/tidb-cloud/byoc/create-resource-pool-byoc.md)を参照してください。

    選択したリソースプールに Pool vCPU Limit が設定されており、現在プロビジョニングされている vCPU がその制限以上である場合、TiDB Cloud は警告を表示し、そのリソースプールにはインスタンスを復元できません。続行するには、リソースプールの詳細ページに移動して Pool vCPU Limit を増やすか無効にするか、別のリソースプールを選択してください。

    > **Note:**
    >
    > 現在プロビジョニングされている vCPU が Pool vCPU Limit を下回っている場合でも、インスタンスを復元すると、プロビジョニングされる vCPU の合計がその制限を超える可能性があります。これにより、リソースのスケーリングが制限され、リソースプール内のすべてのインスタンスのパフォーマンスに影響する可能性があります。インスタンスを復元する前に、リソースプールに十分な vCPU キャパシティがあることを確認してください。必要に応じて、Pool vCPU Limit を増やすか無効にするか、別のリソースプールを選択してください。

    </CustomContent>

    バックアップ情報が正しくない場合は、**Select Backup** のフィールドを更新し、復元する前に **Verify Backup** をもう一度クリックしてください。

5. バックアップを復元するには、**Restore**をクリックします。

## リファレンス {#references}

このセクションでは、Amazon S3<CustomContent plan="premium">とAlibaba Cloud OSS</CustomContent>へのアクセス設定方法について説明します。

### AWSアクセスキーを使用してAmazon S3へのアクセスを設定する {#configure-amazon-s3-access-using-an-aws-access-key}

アクセスキーを作成する際は、AWSアカウントのルートユーザーではなく、 IAMユーザーを使用することをお勧めします。

アクセスキーを設定するには、以下の手順に従ってください。

1. IAMユーザーとアクセスキーを作成します。

    1. IAMユーザーを作成します。詳細については、 [AWSアカウントにIAMユーザーを作成する](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html#id_users_create_console)を参照してください。
    2. AWSアカウントIDまたはアカウントエイリアス、およびIAMユーザー名とパスワードを使用して[IAMコンソール](https://console.aws.amazon.com/iam)にサインインしてください。
    3. アクセスキーを作成します。詳細については、 [IAMユーザーのアクセスキーを管理する](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_CreateAccessKey)を参照してください。

2. IAMユーザーに権限を付与します。

    タスクに必要な権限のみを含むポリシーを作成し、それを IAM ユーザーにアタッチします。{{{ .premium }}} または {{{ .byoc }}} インスタンスにデータを復元するには、`s3:GetObject`、`s3:GetBucketLocation`、および `s3:ListBucket` 権限を付与します。

    以下は、 TiDB CloudがAmazon S3バケット内の特定のフォルダーからデータを復元できるようにするポリシーの例です。

    ```json
    {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "AllowGetBucketLocation",
                "Effect": "Allow",
                "Action": "s3:GetBucketLocation",
                "Resource": "arn:aws:s3:::<Your S3 bucket name>"
            },
            {
                "Sid": "AllowListPrefix",
                "Effect": "Allow",
                "Action": "s3:ListBucket",
                "Resource": "arn:aws:s3:::<Your S3 bucket name>",
                "Condition": {
                    "StringLike": {
                        "s3:prefix": "<Your backup folder>/*"
                    }
                }
            },
            {
                "Sid": "AllowReadObjectsInPrefix",
                "Effect": "Allow",
                "Action": "s3:GetObject",
                "Resource": "arn:aws:s3:::<Your S3 bucket name>/<Your backup folder>/*"
            }
        ]
    }
    ```

    上記のポリシーにおいて、 `<Your S3 bucket name>`と`<Your backup folder>`を実際のバケット名とバックアップディレクトリに置き換えてください。この構成は、必要なバックアップファイルのみにアクセスを制限することで、最小権限の原則に従っています。

> **Note:**
>
> TiDB Cloudはアクセスキーを保存しません。セキュリティを維持するため、インポートまたはエクスポートのタスクが完了した後に[アクセスキーを削除](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_CreateAccessKey)してください。

<CustomContent plan="premium">

### Alibaba Cloud OSSへのアクセスを設定する {#configure-alibaba-cloud-oss-access}

TiDB CloudにAlibaba Cloud OSSバケットへのアクセス権を付与するには、そのバケット用のAccessKeyペアを作成する必要があります。

AccessKeyペアを設定するには、以下の手順に従ってください。

1. RAMユーザーを作成し、AccessKeyペアを取得します。詳細については、[Create a RAM user](https://www.alibabacloud.com/help/en/ram/user-guide/create-a-ram-user)を参照してください。

    **Access Mode** セクションで、**Using permanent AccessKey to access** を選択します。

2. 必要な権限を持つカスタムポリシーを作成します。詳細については、[Create custom policies](https://www.alibabacloud.com/help/en/ram/user-guide/create-a-custom-policy)を参照してください。

    - **Effect** セクションで、**Allow** を選択します。
    - **Service** セクションで、**Object Storage Service** を選択します。
    - **Action** セクションで、必要な権限を選択します。バックアップを {{{ .premium }}} インスタンスに復元するには、`oss:ListObjects` と `oss:GetObject` 権限を付与します。

        > **Tip:**
        >
        > 復元操作のセキュリティを強化するために、バケット全体へのアクセスを許可するのではなく、バックアップファイルが保存されている特定のフォルダー（`oss:Prefix`）へのアクセスに制限できます。

        以下の JSON の例は、復元タスク用のポリシーを示しています。このポリシーは、特定のバケットとバックアップフォルダーへのアクセスを制限します。

        ```json
        {
        "Version": "1",
        "Statement": [
            {
            "Effect": "Allow",
            "Action": "oss:ListObjects",
            "Resource": "acs:oss:*:*:<Your bucket name>",
            "Condition": {
                "StringLike": {
                "oss:Prefix": "<Your backup folder>/*"
                }
            }
            },
            {
            "Effect": "Allow",
            "Action": "oss:GetObject",
            "Resource": "acs:oss:*:*:<Your bucket name>/<Your backup folder>/*"
            }
        ]
        }
        ```

    - **Resource** セクションで、バケットと、そのバケット内の特定のオブジェクトを選択します。

3. カスタムポリシーをRAMユーザーにアタッチします。

    詳細については、[Grant permissions to a RAM user](https://www.alibabacloud.com/help/en/ram/user-guide/grant-permissions-to-the-ram-user)を参照してください。

</CustomContent>
