---
title: Organization SSO Authentication
summary: カスタマイズされた組織認証を使用してTiDB Cloudコンソールにログインする方法を学習します。
---

# Cloud Organization SSO認証 {#organization-sso-authentication}

シングルサインオン (SSO) は、 TiDB Cloud [組織](/tidb-cloud/tidb-cloud-glossary.md#organization)のメンバーが電子メールアドレスとパスワードの代わりに ID プロバイダー (IdP) の ID を使用してTiDB Cloudにログインできるようにする認証スキームです。

TiDB Cloud は、次の2種類の SSO 認証をサポートしています。

- [標準SSO](/tidb-cloud/tidb-cloud-sso-authentication.md) : メンバーはGitHub、Google、またはMicrosoftの認証方法を使用して[TiDB Cloudコンソール](https://tidbcloud.com/)にログインできます。TiDB Cloudのすべての組織では、標準SSOがデフォルトで有効になっています。

- Cloud Organization SSO: メンバーは、組織で指定された認証方法を使用して、 TiDB Cloudのカスタムログインページにログインできます。Cloud Organization SSO はデフォルトで無効になっています。

標準SSOと比較して、Cloud Organization SSOはより柔軟でカスタマイズ性に優れているため、組織のセキュリティとコンプライアンス要件をより適切に満たせます。例えば、ログインページに表示される認証方法を指定したり、ログインに使用できるメールアドレスドメインを制限したり、メンバーが[OpenID Connect（OIDC）](https://openid.net/connect/)または[Security Assertion Markup Language（SAML）](https://en.wikipedia.org/wiki/Security_Assertion_Markup_Language)アイデンティティプロトコルを使用するIDプロバイダー（IdP）を使用してTiDB Cloudにログインできるようにしたりできます。

このドキュメントでは、組織の認証スキームを標準SSOから Cloud Organization SSO に移行する方法について説明します。

> **Note:**
>
> Cloud Organization SSO 機能は有料で利用している組織でのみ使用できます。

## 始める前に {#before-you-begin}

Cloud Organization SSO に移行する前に、組織についてこのセクションの項目を確認してください。

> **Note:**
>
> - Cloud Organization SSO を有効にすると、無効にできません。
> - Cloud Organization SSOを有効にするには、 TiDB Cloud組織の`Organization Owner`ロールに属している必要があります。ロールの詳細については、 [ユーザーロール](/tidb-cloud/manage-user-access.md#user-roles)をご覧ください。

### 組織のTiDB Cloudログインページのカスタム URL を決定する {#decide-a-custom-url-for-the-tidb-cloud-login-page-of-your-organization}

Cloud Organization SSO が有効になっている場合、メンバーはTiDB Cloudにログインするために、パブリックログイン URL ( `https://tidbcloud.com` ) ではなくカスタム URL を使用する必要があります。

カスタム URL は有効化後に変更できないため、事前に使用する URL を決定する必要があります。

カスタム URL の形式は`https://tidbcloud.com/enterprise/signin/your-company-name`で、会社名をカスタマイズできます。

### 組織メンバーの認証方法を決定する {#decide-authentication-methods-for-your-organization-members}

TiDB Cloud は、Cloud Organization SSO に次の認証方法を提供します。

- ユーザー名とパスワード
- Google
- GitHub
- Microsoft
- OIDC
- SAML

Cloud Organization SSO を有効にすると、最初の 4つの認証方法がデフォルトで有効になります。組織で SSO の使用を強制したい場合は、ユーザー名とパスワードによる認証方法を無効にできます。

ユーザー名とパスワードによる認証を有効のままにしておく場合は、[組織レベルの MFA を強制](/tidb-cloud/tidb-cloud-password-authentication.md#enforce-multi-factor-authentication-for-an-organization)して、カスタムログインページでのパスワードサインインに MFA を必須にすることもできます。Google、GitHub、Microsoft、OIDC、SAML によるサインインでは、TiDB Cloud から追加の MFA プロンプトは表示されません。これらの ID プロバイダー側で MFA を設定してください。

有効になっているすべての認証方法はカスタムTiDB Cloudログインページに表示されるため、事前に有効または無効にする認証方法を決定する必要があります。

### 自動プロビジョニングを有効にするかどうかを決定する {#decide-whether-to-enable-auto-provision}

自動プロビジョニングは、 `Organization Owner`または`Project Owner`からの招待を必要とせずにメンバーが組織に自動的に参加できるようにする機能です。TiDB Cloudでは、サポートされているすべての認証方法でデフォルトで無効になっています。

- 認証方法の自動プロビジョニングが無効になっている場合、 `Organization Owner`または`Project Owner`によって招待されたユーザーのみがカスタム URL にログインできます。
- 認証方法の自動プロビジョニングを有効にすると、その認証方法を使用するすべてのユーザーがカスタムURLにログインできるようになります。ログイン後、組織内のデフォルトのロール`Organization Viewer`が自動的に割り当てられます。

OIDC および SAML 認証方式では、 [認証方法の詳細を設定する](#step-2-configure-authentication-methods)ときに **Auto-provision Accounts** を有効にする場合、 **Allowed Email Domains** を設定する必要があります。SAML では、 **SCIM Provisioning Accounts** を有効にする場合にもこの要件が適用されます。 **Allowed Email Domains** でドメインを使用する前に、 **Domains** でそのドメインを追加して検証してください。

その他の認証方法では、自動プロビジョニングを有効にする場合は、認証に許可される電子メールドメインを制限することをお勧めします。

### Cloud Organization SSO 移行計画についてメンバーに通知する {#notify-your-members-about-the-cloud-organization-sso-migration-plan}

Cloud Organization SSO を有効にする前に、次の点についてメンバーに必ず通知してください。

- TiDB CloudのカスタムログインURL
- ログインに`https://tidbcloud.com`の代わりにカスタムログインURLを使い始める時間
- 利用可能な認証方法
- カスタム URL にログインするためにメンバーに招待が必要かどうか

## ステップ1. Cloud Organization SSOを有効にする {#step-1-enable-cloud-organization-sso}

Cloud Organization SSO を有効にするには、次の手順を実行します。

1. `Organization Owner`ロールを持つユーザーとして[TiDB Cloudコンソール](https://tidbcloud.com)にログインし、左上隅のコンボボックスを使用して対象の組織に切り替えます。

2. 左側のナビゲーションペインで、 **Organization Settings** > **Authentication**をクリックします。

3. **Authentication**ページの **Organization SSO** セクションで、 **Enable**をクリックします。

4. ダイアログで、組織のカスタム URL を入力します。この URL はTiDB Cloud内で一意である必要があります。

    > **Note:**
    >
    > Cloud Organization SSO を有効にすると、URL を変更できなくなります。組織のメンバーは、カスタム URL を使用してのみTiDB Cloudにログインできるようになります。後で設定済みの URL を変更する必要がある場合は、 [TiDB Cloudサポート](/tidb-cloud/tidb-cloud-support.md)にお問い合わせください。

5. **I understand and confirm**チェックボックスをクリックし、 **Enable**をクリックします。

    > **Note:**
    >
    > ダイアログに、Cloud Organization SSO に再招待して再参加する必要があるユーザーのリストが含まれている場合、Cloud Organization SSO を有効にすると、 TiDB Cloud はこれらのユーザーに招待メールを自動的に送信します。招待メールを受け取った各ユーザーは、メール内のリンクをクリックして本人確認を行う必要があります。その後、カスタムログインページが表示されます。

## ステップ2. 認証方法を構成する {#step-2-configure-authentication-methods}

TiDB Cloudで認証方法を有効にすると、その方法を使用するメンバーはカスタム URL を使用してTiDB Cloudにログインできるようになります。

### ユーザー名とパスワード、Google、GitHub、またはMicrosoftの認証方法を設定する {#configure-username-and-password-google-github-or-microsoft-authentication-methods}

Cloud Organization SSO を有効にした後、次のようにユーザー名とパスワード、Google、GitHub、または Microsoft の認証方法を構成できます。

1. **Organization Settings**ページで、必要に応じて Google、GitHub、または Microsoft の認証方法を有効または無効にします。

2. 有効な認証方法の場合は、 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 20H21M3.00003 20H4.67457C5.16376 20 5.40835 20 5.63852 19.9447C5.84259 19.8957 6.03768 19.8149 6.21663 19.7053C6.41846 19.5816 6.59141 19.4086 6.93732 19.0627L19.5001 6.49998C20.3285 5.67156 20.3285 4.32841 19.5001 3.49998C18.6716 2.67156 17.3285 2.67156 16.5001 3.49998L3.93729 16.0627C3.59139 16.4086 3.41843 16.5816 3.29475 16.7834C3.18509 16.9624 3.10428 17.1574 3.05529 17.3615C3.00003 17.5917 3.00003 17.8363 3.00003 18.3255V20Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg> をクリックしてメソッドの詳細を設定できます。

3. メソッドの詳細では、以下を設定できます。

    - [**Auto-provision Accounts**](#decide-whether-to-enable-auto-provision)

        デフォルトでは無効になっています。必要に応じて有効にできます。セキュリティ上の理由から、自動プロビジョニングを有効にする場合は、認証に許可するメールドメインを制限することをお勧めします。

    - **Allowed Email Domains**

        このフィールドを設定すると、この認証方法で指定されたメールドメインのユーザーのみが、カスタムURLを使用してTiDB Cloudにログインできるようになります。ドメイン名を入力する際は、 `@`記号を除外し、カンマで区切る必要があります。例： `company1.com,company2.com`

        > **Note:**
        >
        > 電子メールドメインを構成している場合は、設定を保存する前に、 TiDB Cloudによってロックアウトされないように、現在ログインに使用している電子メールドメインを必ず追加してください。

4. **Save**をクリックします。

### OIDC と SAML のドメインを追加して検証する {#add-and-verify-domains-for-oidc-and-saml}

OIDC または SAML で **Auto-provision Accounts** を有効にする場合、または SAML で **SCIM Provisioning Accounts** を有効にする場合は、組織メンバーがサインインに使用するメールドメインを追加して検証してください。これらの場合、 **Allowed Email Domains** は必須であり、 **Verified** ステータスのドメインのみ使用できます。

**Auto-provision Accounts** と **SCIM Provisioning Accounts** が無効な場合、 **Allowed Email Domains** は任意です。このフィールドにドメインを入力する場合でも、 **Domains** で検証されている必要があります。

ドメインを追加して検証するには、次の手順を実行します。

1. 左側のナビゲーションペインで、 **Organization Settings** > **Authentication** をクリックします。
2. **Authentication** ページの **Domains** で、 **Add Domain** をクリックします。
3. 許可するドメイン (たとえば `example.com`) を入力し、 **Add domain and next** をクリックします。
4. 検証ダイアログで、TXT レコードの **Host** と **Value** をコピーします。
5. DNS プロバイダーで、コピーした **Host** と **Value** を使用して TXT レコードを追加します。
6. DNS の伝播を待ってから TiDB Cloud に戻り、 **Verify** をクリックします。

    DNS の変更が有効になるまで数分かかる場合があります。検証に失敗した場合は、数分待ってから再試行してください。

7. ドメインのステータスが **Verified** になることを確認します。

### OIDC認証方法を設定する {#configure-the-oidc-authentication-method}

OIDC ID プロトコルを使用する ID プロバイダーがある場合は、 TiDB Cloudログインに OIDC 認証方法を有効にできます。

TiDB Cloudでは、OIDC認証方式はデフォルトで無効になっています。Cloud Organization SSOを有効にした後、以下の手順でOIDC認証方式を有効にして設定できます。

1. TiDB Cloud Organization SSO の ID プロバイダーから次の情報を取得します。

    - 発行者URL
    - クライアントID
    - クライアントシークレット

2. TiDB Cloud コンソールの **Authentication** ページで、**Authentication Methods**領域でOIDCの行を見つけ、 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 20H21M3.00003 20H4.67457C5.16376 20 5.40835 20 5.63852 19.9447C5.84259 19.8957 6.03768 19.8149 6.21663 19.7053C6.41846 19.5816 6.59141 19.4086 6.93732 19.0627L19.5001 6.49998C20.3285 5.67156 20.3285 4.32841 19.5001 3.49998C18.6716 2.67156 17.3285 2.67156 16.5001 3.49998L3.93729 16.0627C3.59139 16.4086 3.41843 16.5816 3.29475 16.7834C3.18509 16.9624 3.10428 17.1574 3.05529 17.3615C3.00003 17.5917 3.00003 17.8363 3.00003 18.3255V20Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg> をクリックしてOIDC メソッドの詳細を表示します。

3. メソッドの詳細では、以下を設定できます。

    - **Name**

        カスタムログインページに表示される OIDC 認証方法の名前を指定します。

    - **Issuer URL** 、**Client ID** 、**Client Secret**

        IdP から取得した対応する値を貼り付けます。

    - [**Auto-provision Accounts**](#decide-whether-to-enable-auto-provision)

        デフォルトでは無効になっています。必要に応じて有効にできます。

    - **Allowed Email Domains**

        OIDC で **Auto-provision Accounts** を有効にする場合、このフィールドは必須です。 **Domains** で検証済みのドメインのみを入力してください。これらのメールドメインを持つユーザーのみが、カスタムURLを使用してTiDB Cloudにログインし、組織に自動プロビジョニングされます。 `@`記号を除外し、複数のドメインはカンマで区切ります。例： `company1.com,company2.com`

        **Auto-provision Accounts** が無効な場合、このフィールドは任意です。ドメインを入力する場合でも、 **Domains** で検証されている必要があります。

        > **Note:**
        >
        > 設定を保存する前に、TiDB Cloud からロックアウトされないように、現在ログインに使用している検証済みのメールドメインを必ず含めてください。

4. **Save**をクリックします。

### SAML認証方法を設定する {#configure-the-saml-authentication-method}

SAML ID プロトコルを使用する ID プロバイダーがある場合は、 TiDB Cloudログインに SAML 認証方法を有効にできます。

> **Note:**
>
> TiDB Cloudは、メールアドレスをユーザーごとの一意の識別子として使用します。そのため、組織メンバーの`email`属性がIDプロバイダーに設定されていることを確認してください。

TiDB Cloudでは、SAML認証方式はデフォルトで無効になっています。Cloud Organization SSOを有効にした後、以下の手順でSAML認証方式を有効にして設定できます。

1. TiDB Cloud コンソールの **Authentication** ページで、**Authentication Methods**領域でSAMLの行を見つけ、 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 20H21M3.00003 20H4.67457C5.16376 20 5.40835 20 5.63852 19.9447C5.84259 19.8957 6.03768 19.8149 6.21663 19.7053C6.41846 19.5816 6.59141 19.4086 6.93732 19.0627L19.5001 6.49998C20.3285 5.67156 20.3285 4.32841 19.5001 3.49998C18.6716 2.67156 17.3285 2.67156 16.5001 3.49998L3.93729 16.0627C3.59139 16.4086 3.41843 16.5816 3.29475 16.7834C3.18509 16.9624 3.10428 17.1574 3.05529 17.3615C3.00003 17.5917 3.00003 17.8363 3.00003 18.3255V20Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg> をクリックしてSAML メソッドの詳細を表示します。
2. **Authentication Method Details** ペインから、**Sign on URL** と **Signing Certificate** を入力する前に TiDB Cloud によって事前入力される次の値をコピーします。

    - **Entity ID**: TiDB Cloud のサービスプロバイダー (SP) エンティティ ID です。
    - **Postback URL**: ID プロバイダーが SAML レスポンスを送信する SAML エンドポイント（Assertion Consumer Service (ACS) URL または Reply URL とも呼ばれます）です。

3. ID プロバイダーで、前の手順の **Entity ID** と **Postback URL** を使用して、TiDB Cloud 用の SAML アプリケーションを作成または設定します。SSO チームが ID プロバイダーを管理している場合は、これらの値をそのチームに提供します。

    次に、ID プロバイダーから次の情報を取得します。

    - サインオンURL
    - 署名証明書

4. TiDB Cloud コンソールの **Authentication Method Details** ペインに戻り、以下を設定します。

    - **Name**

        カスタムログインページに表示される SAML 認証方法の名前を指定します。

    - **Sign on URL**

        IdP から取得した URL を貼り付けます。

    - **Signing Certificate**

        開始行`---begin certificate---`と終了行`---end certificate---`を含む、IdP からの署名証明書全体を貼り付けます。

    - [**Auto-provision Accounts**](#decide-whether-to-enable-auto-provision)

        デフォルトでは無効になっています。必要に応じて有効にできます。

    - **Allowed Email Domains**

        SAML で **Auto-provision Accounts** または **SCIM Provisioning Accounts** を有効にする場合、このフィールドは必須です。 **Domains** で検証済みのドメインのみを入力してください。これらのメールドメインを持つユーザーのみが、カスタムURLを使用してTiDB Cloudにログインし、組織にプロビジョニングされます。 `@`記号を除外し、複数のドメインはカンマで区切ります。例： `company1.com,company2.com` 。

        **Auto-provision Accounts** と **SCIM Provisioning Accounts** の両方が無効な場合、このフィールドは任意です。ドメインを入力する場合でも、 **Domains** で検証されている必要があります。

        > **Note:**
        >
        > 設定を保存する前に、TiDB Cloud からロックアウトされないように、現在ログインに使用している検証済みのメールドメインを必ず含めてください。

    - **SCIM Provisioning Accounts**

        デフォルトでは無効になっています。TiDB Cloud組織のユーザーとグループのプロビジョニング、デプロビジョニング、およびID管理をIDプロバイダーから一元化・自動化したい場合は、有効にできます。詳細な設定手順については、 [SCIMプロビジョニングを構成する](#configure-scim-provisioning)をご覧ください。

        **SCIM Provisioning Accounts** を有効にする前に、プロビジョニングするユーザーのメールドメインを追加して検証し、 **Allowed Email Domains** フィールドで設定してください。

5. **Activate**をクリックします。

#### SCIMプロビジョニングを構成する {#configure-scim-provisioning}

[クロスドメイン ID 管理システム (SCIM)](https://www.rfc-editor.org/rfc/rfc7644)は、アイデンティティドメインとITシステム間のユーザーID情報の交換を自動化するオープンスタンダードです。SCIMプロビジョニングを設定することで、ID プロバイダーのユーザーグループをTiDB Cloudに自動的に同期し、 TiDB Cloudでこれらのグループのロールを一元管理できるようになります。

> **Note:**
>
> SCIM プロビジョニングは[SAML認証方法](#configure-the-saml-authentication-method)でのみ有効にできます。

1. TiDB Cloudで、 [SAML認証方法](#configure-the-saml-authentication-method)の**SCIM Provisioning Accounts**オプションを有効にし、後で使用するために次の情報を記録します。

    - SCIMコネクターのベースURL
    - ユーザーの一意の識別子フィールド
    - 認証モード

2. ID プロバイダーで、 TiDB Cloudの SCIM プロビジョニングを構成します。

    1. ID プロバイダーで、 TiDB Cloud組織の SCIM プロビジョニングを SAML アプリ統合に追加します。

        たとえば、ID プロバイダーが Okta の場合は、 [アプリ統合に SCIM プロビジョニングを追加する](https://help.okta.com/en-us/content/topics/apps/apps_app_integration_wizard_scim.htm)を参照してください。

    2. SAML アプリ統合を ID プロバイダー内の目的のグループに割り当て、グループのメンバーがアプリ統合にアクセスして使用できるようにします。

        たとえば、ID プロバイダーが Okta の場合は、 [アプリ統合をグループに割り当てる](https://help.okta.com/en-us/content/topics/provisioning/lcm/lcm-assign-app-groups.htm)を参照してください。

    3. ID プロバイダーからTiDB Cloudにユーザーグループをプッシュします。

        たとえば、ID プロバイダーが Okta の場合は、 [グループプッシュを管理する](https://help.okta.com/en-us/content/topics/users-groups-profiles/usgp-group-push-main.htm)を参照してください。

3. TiDB Cloudで、ID プロバイダーからプッシュされたグループを表示します。

    1. [TiDB Cloudコンソール](https://tidbcloud.com)で、左上隅のコンボボックスを使用して対象の組織に切り替えます。
    2. 左側のナビゲーションペインで、 **Organization Settings** > **Authentication**をクリックします。
    3. **Groups**タブをクリックします。IDプロバイダーから同期されたグループが表示されます。
    4. グループ内のユーザーを表示するには、 **View**をクリックします。

4. TiDB Cloudで、ID プロバイダーからプッシュされたグループにロールを付与します。

    > **Note:**
    >
    > グループにロールを付与すると、グループ内のすべてのメンバーにそのロールが付与されます。グループにTiDB Cloud組織に既に所属しているメンバーが含まれている場合、これらのメンバーにもグループの新しいロールが付与されます。

    1. グループに組織ロールを付与するには、 **By organization**をクリックし、 **Organization Role**列でロールを設定します。組織ロールの権限については、 [組織の役割](/tidb-cloud/manage-user-access.md#organization-roles)を参照してください。
    2. グループにプロジェクトロールを付与するには、 **By project**をクリックし、 **Project Role**列でロールを設定します。プロジェクトロールの権限については、 [プロジェクトの役割](/tidb-cloud/manage-user-access.md#project-roles)を参照してください。

5. ID プロバイダーでプッシュされたグループのメンバーを変更すると、これらの変更はTiDB Cloud内の対応するグループに動的に同期されます。

    - ID プロバイダー内のグループに新しいメンバーが追加されると、これらのメンバーは対応するグループのロールを取得します。
    - ID プロバイダー内のグループから一部のメンバーが削除されると、これらのメンバーはTiDB Cloud内の対応するグループからも削除されます。
