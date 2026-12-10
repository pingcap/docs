---
title: Encryption at Rest Using Customer-Managed Encryption Keys on Google Cloud
summary: Google Cloud でホストされる TiDB Cloud クラスターのデータを、Customer-Managed Encryption Key (CMEK) を使用して暗号化する方法を学びます。
---

# Google Cloud での顧客管理の暗号化キーを使用した保存時の暗号化 {#encryption-at-rest-using-customer-managed-encryption-keys-on-google-cloud}

Customer-Managed Encryption Key (CMEK) を使用すると、完全にお客様の管理下にある対称暗号鍵を利用して、TiDB Cloud Dedicated クラスター内の静的データを保護できます。この鍵を CMEK キーと呼びます。

プロジェクトで CMEK を有効にすると、そのプロジェクト内で作成されるすべてのクラスターは、CMEK キーを使用して静的データを暗号化します。さらに、これらのクラスターによって生成されるバックアップデータも同じキーで暗号化されます。CMEK が有効になっていない場合、TiDB Cloud はエスクローキーを使用して、TiDB Cloud Dedicated クラスター内の保存データをすべて暗号化します。

> **Note:**
>
> CMEK は Bring Your Own Key (BYOK) に似ています。BYOK では通常、ローカルでキーを生成してアップロードします。ただし、TiDB Cloud は [Cloud KMS](https://cloud.google.com/kms/docs) 内で生成されたキーをサポートしています。

## 制限事項 {#restrictions}

- CMEK を使用するには、Dedicated プロジェクトの作成時に CMEK を有効にし、クラスターを作成する前に CMEK の設定を完了する必要があります。既存のプロジェクトに対して CMEK を有効にすることはできません。
- CMEK が有効なプロジェクトでは、[TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) クラスターのみ作成できます。
- CMEK が有効なプロジェクトでは、[デュアルリージョンバックアップ](/tidb-cloud/backup-and-restore-concepts.md#dual-region-backup) はサポートされません。
- 各クラウドプロバイダーについて、リージョンごとに一意の暗号鍵を 1 つ設定できます。作成後は、Dedicated プロジェクトの CMEK 設定を削除または変更できません。誤った Google Cloud プロジェクト、リージョン、またはキーを選択した場合は、新しい Dedicated プロジェクトを作成して CMEK を再設定する必要があります。サービスエージェントがキーへのアクセス権のみを失った場合（たとえば、アクセスを取り消した場合）は、[CMEK の取り消しと復元](#revoke-and-restore-cmek) に記載されているように、代わりにアクセス権を復元してください。
- クラスターは、暗号鍵を設定したリージョンでのみ作成できます。
- CMEK キーは、同じクラウドプロバイダー上かつキーと同じリージョンでホストされるクラスターでのみ使用できます。
- CMEK キーのキーリングは、クラスターと同じリージョンに存在する必要があります。`global` およびマルチリージョンのキーリングロケーションはサポートされません。

## 前提条件 {#prerequisites}

- 組織内で `Organization Owner` ロールを持っていること。
- CMEK が有効な Dedicated プロジェクトを持っていること。まだ持っていない場合は、[ステップ 1](#step-1-create-a-cmek-enabled-dedicated-project) を参照してください。
- キーを格納する Google Cloud プロジェクトで [Cloud KMS API](https://console.cloud.google.com/apis/library/cloudkms.googleapis.com) が有効になっていること。
- その Google Cloud プロジェクトで、キーリングとキーの作成、キーバージョンの作成、キーの IAM ポリシーおよびキーバージョン状態の更新を行う権限を持っていること。[Cloud KMS Admin](https://cloud.google.com/kms/docs/create-key#required-roles) (`roles/cloudkms.admin`) ロールにはこれらの権限が含まれます。代わりにカスタムロールを使用する場合は、キーバージョンの無効化と再有効化のために `cloudkms.cryptoKeyVersions.update`、自動ローテーションのオフとオンの切り替えのために `cloudkms.cryptoKeys.update` も含める必要があります。必要な権限の付与については、Google Cloud 管理者に依頼してください。

## CMEK を有効にする {#enable-cmek}

アカウントが所有するキーを使用してデータを暗号化するには、次の手順を実行します。

### ステップ 1. CMEK が有効な Dedicated プロジェクトを作成する {#step-1-create-a-cmek-enabled-dedicated-project}

組織内で `Organization Owner` ロールを持っている場合は、次の手順で CMEK が有効なプロジェクトを作成できます。

1. [TiDB Cloud コンソール](https://tidbcloud.com) で、組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページに移動し、**Create Project** をクリックします。
2. 表示されたダイアログで、プロジェクト名を入力します。
3. **Create for Dedicated Cluster** オプションを選択します。
4. プロジェクトの CMEK 機能を有効にすることを選択します。
5. **Confirm** をクリックして、プロジェクトの作成を完了します。

### ステップ 2. CMEK 設定を追加する {#step-2-add-the-cmek-configuration}

> **Note:**
>
> キーが正しく設定されており、権限不足やロケーション不一致などのエラーがないことを確認してください。これらのエラーにより、このキーを使用してクラスターが誤って作成される可能性があります。

1. 組織の [**My TiDB**](https://tidbcloud.com/tidbs) ページで、左側のナビゲーションペインから **Organization Settings** > **CMEK** をクリックします。

2. **Dedicated** タブをクリックし、右上隅の **Add CMEK** をクリックします。

    > **Note:**
    >
    > プロジェクト一覧には、CMEK が有効な Dedicated プロジェクトのみ表示されます。

3. **Add CMEK** ページで、対象の **Project** を選択し、**Cloud Provider** を **Google Cloud** に設定してから、クラスターを作成する **Region** を選択します。

4. **Key Name** 領域で、キー名のプレフィックスを入力し、生成されたサフィックスの横にあるコピーアイコンをクリックして、**full key name** をコピーします。

    > **Warning:**
    >
    > セキュリティを強化するため、TiDB Cloud はキー名に一意のサフィックスを追加します。Cloud KMS でキーを作成する際は、full key name（プレフィックス + サフィックス）を使用してください。full key name は機密情報です。組織外に共有または転送しないでください。

5. Google Cloud プロジェクトで、前の手順でコピーした full key name を使用してキーリングと対称キーを作成します。キーリングは、手順 3 で選択したリージョンに存在する必要があります。

    <SimpleTab groupId="method">
    <div label="Use Google Cloud console" value="console">

    キーリングとキーを作成するには、次の手順を実行します。

    1. [Google Cloud コンソール](https://console.cloud.google.com/) で、**Security** > **Key Management** に移動します。
    2. **Create key ring** をクリックし、キーリング名を入力して、手順 3 で選択したリージョンを選択し、**Create** をクリックします。
    3. 作成したキーリングで、**Create key** をクリックします。
    4. **Key name** に、TiDB Cloud コンソールからコピーした full key name を入力します。
    5. **Protection level** で、**Software** または **HSM** を選択します（どちらもサポートされています）。
    6. **Key material** は **Generated key** のままにします。
    7. **Purpose** で、**Symmetric encrypt/decrypt** を選択します。
    8. **Create** をクリックします。

    </div>
    <div label="Use gcloud CLI" value="cli">

    次のコマンドを実行します。`<PROJECT_ID>`、`<KEY_RING>`、`<FULL_KEY_NAME>`、`<REGION>` は実際の値に置き換えてください。`--project` フラグは、キーを作成する Google Cloud プロジェクトを指定します。後続の手順で TiDB Cloud コンソールにキーリソース名を入力する際も、同じ `<PROJECT_ID>` を使用してください。`--purpose=encryption` フラグは、暗号化および復号操作用の対称キーを作成します。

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

6. 両方の TiDB Cloud サービスエージェントに対して、キーに **Cloud KMS CryptoKey Encrypter/Decrypter** (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) ロールを付与します。両方への付与が必要です。クラスターのディスクとバックアップデータは、2 つの異なる Google サービスエージェントによって処理されるためです。

    2 つの ID は、TiDB Cloud コンソールの **Add CMEK** ページに表示されます。

    - **Compute Engine Service Agent (Cluster Disks)**: `service-<PROJECT_NUMBER>@compute-system.iam.gserviceaccount.com`
    - **Cloud Storage Service Agent (Backups)**: `service-<PROJECT_NUMBER>@gs-project-accounts.iam.gserviceaccount.com`

    `<PROJECT_NUMBER>` は、対応するサービスエージェントに関連付けられた Google Cloud プロジェクト番号であり、TiDB Cloud Dedicated プロジェクト ID ではありません。両方の完全なサービスエージェント ID を TiDB Cloud コンソールからコピーしてください。KMS キーを含む Google Cloud プロジェクトが、これらのサービスエージェントに関連付けられたプロジェクトでもあると想定しないでください。

    <SimpleTab groupId="method">
    <div label="Use Google Cloud console" value="console">

    ロールを付与するには、次の手順を実行します。

    1. [Google Cloud コンソール](https://console.cloud.google.com/) で、**Security** > **Key Management** に移動し、手順 5 で作成したキーを開きます。
    2. **Permissions** タブで、**Add principal** をクリックします。
    3. **New principals** に、TiDB Cloud コンソールからコピーした **Compute Engine Service Agent** ID を貼り付けます。
    4. **Role** で、**Cloud KMS CryptoKey Encrypter/Decrypter** を選択します。
    5. **Save** をクリックします。
    6. **Cloud Storage Service Agent** ID について、手順 2 から 5 を繰り返します。

    </div>
    <div label="Use gcloud CLI" value="cli">

    次のコマンドを実行します。`<PROJECT_ID>`、`<KEY_RING>`、`<FULL_KEY_NAME>`、`<REGION>` は実際の値に置き換えてください。1 つ目のコマンドでは、TiDB Cloud コンソールに表示される **Compute Engine Service Agent** ID の `<PROJECT_NUMBER>` を使用します。2 つ目のコマンドでは、**Cloud Storage Service Agent** ID の `<PROJECT_NUMBER>` を使用します。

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

7. TiDB Cloud コンソールの **Add CMEK** ページに戻り、**Cloud KMS Key Resource Name** フィールドにキーの完全なリソース名を入力します。リソース名の形式は次のとおりです。

    ```
    projects/<PROJECT_ID>/locations/<REGION>/keyRings/<KEY_RING>/cryptoKeys/<FULL_KEY_NAME>
    ```

    - `<PROJECT_ID>` は、キーリングを含む Google Cloud プロジェクトの ID です。
    - `<REGION>` はキーリングのリージョンです。手順 3 で選択したリージョンと同じである必要があります。
    - `<KEY_RING>` はキーリングの名前です。
    - `<FULL_KEY_NAME>` は手順 4 でコピーした full key name です。

8. **Verify and Add** をクリックします。TiDB Cloud がキーを検証し、設定を保存します。

### ステップ 3. クラスターを作成する {#step-3-create-a-cluster}

[ステップ 2](#step-2-add-the-cmek-configuration) で設定したプロジェクトの下で、Google Cloud でホストされる TiDB Cloud Dedicated クラスターを作成します。詳細については、[TiDB Cloud Dedicatedクラスターを作成する](/tidb-cloud/create-tidb-cluster.md) を参照してください。

クラウドプロバイダーとリージョンを選択すると、適切な暗号鍵が自動的に対応付けられます。プロバイダーとリージョンに利用可能なキーがない場合、コンソールに作成を支援するヒントが表示されます。

> **Note:**
>
> CMEK が有効な場合、TiDB Cloud はクラスターのノードで使用される永続ディスクと、クラスターのバックアップに使用される Cloud Storage バケットの両方を、CMEK キーで暗号化します。

## CMEK をローテーションする {#rotate-cmek}

Cloud KMS で[自動キーローテーション](https://cloud.google.com/kms/docs/key-rotation)を設定できます。このローテーションを有効にすると、TiDB Cloud で CMEK 設定を更新する必要はありません。

> **Warning:**
>
> Cloud KMS のローテーションでは新しいキーバージョンが作成されますが、既存データが自動的に再暗号化されるわけではありません。クラスターのデータまたは保持中のバックアップが以前のキーバージョンに依存している間は、それらのバージョンを有効なままにしておいてください。必要なバージョンを無効にすると、そのデータにアクセスできなくなり、破棄すると永続的なデータ損失を引き起こす可能性があります。

## CMEK の取り消しと復元 {#revoke-and-restore-cmek}

TiDB Cloud の CMEK キーへのアクセスを一時的に取り消す必要がある場合は、次の手順に従ってください。

> **Note:**
>
> 手順 2 では、影響を受けるクラスターが一時停止されます。[changefeeds](/tidb-cloud/changefeed-overview.md) または [Point-in-Time Restore (PITR)](/tidb-cloud/backup-and-restore.md#turn-on-point-in-time-restore) が有効になっているクラスターは一時停止できません。一時停止する前に、すべての changefeed を削除し、PITR が有効な場合は無効にしてください。PITR をいったん無効にして再度有効にすると、それ以前の復旧可能範囲にはアクセスできなくなります。changefeed を削除するとレプリケーションギャップが発生します。つまり、再作成前に行われた変更はレプリケートされず、増分データはデフォルトで 24 時間保持されます。changefeed を再作成した後、ソースからそれらの変更を突き合わせてください。一時停止の制限事項の詳細については、[制限事項](/tidb-cloud/pause-or-resume-tidb-cluster.md#limitations) を参照してください。

1. [Google Cloud console](https://console.cloud.google.com/) で、[Step 2](#step-2-add-the-cmek-configuration) で付与した `roles/cloudkms.cryptoKeyEncrypterDecrypter` ロールバインディングを削除します。

    > **Note:**
    >
    > キーレベルのロールバインディングを削除すると、どちらのサービスエージェントにもキーリング、プロジェクト、フォルダー、または組織レベルで付与された復号可能なロールがない限り、そのキーのすべてのバージョンへのアクセスが取り消されます。そのような継承された付与が存在する場合は、付与されたレベルで削除してください。これを削除すると、同じスコープ内の他のすべてのキーに対するサービスエージェントのアクセスも削除されるため、他のクラスターやバックアップに影響を与える可能性があります。先に、その付与に依存する他のキーがないことを確認してください。あるいは、現在のバージョンだけでなく、有効になっているキーのすべてのバージョンを無効にしてください。ローテーション前に書き込まれたデータとバックアップは以前のバージョンで引き続き保護されているため、最新バージョンだけを無効にしても、それらは復号可能なままです。キーで自動ローテーションが有効になっている場合は、アクセス取り消しの期間中は無効にしてください。そうしないと、Google Cloud がサービスエージェントによって再び使用可能な新しいバージョンを作成します。後で復元できるように、ローテーション期間を記録しておいてください。また、アクセスを復元するときに再度有効化できるよう、無効にしたバージョンも記録しておいてください。

2. TiDB Cloud コンソールで、このキーを使用している TiDB Cloud Dedicated クラスターのみを一時停止します。

> **Note:**
>
> キーバージョンを無効にしても、直ちにその使用が防止されるわけではありません。[Cloud KMS](https://docs.cloud.google.com/kms/docs/consistency) では通常 1 分以内に変更が適用されますが、例外的な場合には反映に数時間かかることがあります。[Compute Engine](https://docs.cloud.google.com/compute/docs/disks/customer-managed-encryption#disable_or_destroy_a_cmek) では、キーの無効化に最大 1 時間の遅延があることが記載されています。無効化されたキーバージョン、または一時停止されたクラスターだけでは、アクセス取り消しが有効になったことの確認にはなりません。
>
> TiDB Cloud の CMEK キーへのアクセスを取り消した後も、実行中の VM に接続されている Compute Engine ディスクは、VM がシャットダウンするまで引き続きアクセス可能です。このキーを使用するクラスターを一時停止すると、TiDB Cloud はそれらのデータを復号できなくなります。その結果、一時停止したクラスターの再開、バックアップの作成、バックアップの復元など、キーへのアクセスを必要とする操作は、アクセスを復元するまで失敗します。

TiDB Cloud の CMEK キーへのアクセスを取り消した後、アクセスを復元する必要がある場合は、次の手順に従ってください。

1. [Google Cloud console](https://console.cloud.google.com/) で、無効にしたキーバージョンを再度有効にし、両方のサービスエージェントについて削除したすべての IAM ロールバインディングを元の付与レベルで復元し、記録しておいた期間で自動ローテーションを再度有効にします。
2. TiDB Cloud コンソールで、一時停止したクラスターを再開します。
3. PITR を無効にした各クラスターについて、**Backup Setting** の **Point-in-time Restore** を再度有効にします。詳細については、[Point-in-Time Restore](/tidb-cloud/backup-and-restore.md#turn-on-point-in-time-restore) を参照してください。
4. 削除した changefeed を再作成します。詳細については、[Changefeed overview](/tidb-cloud/changefeed-overview.md) を参照してください。