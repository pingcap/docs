---
title: Password Authentication
summary: TiDB Cloudでパスワードを管理し、個人の多要素認証 (MFA) を設定し、組織レベルの MFA を適用する方法を学習します。
---

# パスワード認証 {#password-authentication}

このドキュメントでは、TiDB Cloudコンソールでパスワードを管理し、個人の多要素認証 (MFA) を有効にし、パスワードサインインに対して組織レベルの MFA を適用する方法について説明します。パスワードと個人 MFA の管理は、メールアドレスとパスワードを使用してTiDB Cloudに[サインアップ](https://tidbcloud.com/free-trial)しているユーザーにのみ適用されます。

## サインアップ {#sign-up}

電子メールとパスワードを使用してTiDB Cloudに[サインアップ](https://tidbcloud.com/free-trial)するか、 TiDB Cloudへのシングルサインオン (SSO) 用に Google、GitHub、または Microsoft アカウントを選択できます。

- メールアドレスとパスワードを使用してTiDB Cloudにサインアップすると、このドキュメントに従ってパスワードを管理できます。
- TiDB Cloudへの Google、GitHub、または Microsoft SSO を選択した場合、パスワードは選択したプラットフォームによって管理され、 TiDB Cloudコンソールを使用して変更できません。

電子メールとパスワードを使用してTiDB Cloudアカウントにサインアップするには、次の手順を実行します。

1. TiDB Cloud [サインアップ](https://tidbcloud.com/free-trial)ページに移動し、登録情報を入力します。

2. プライバシーポリシーとサービス契約を読み、 **I agree to the Privacy Policy and Services Agreement**を選択します。

3. **Sign up**をクリックします。

TiDB Cloudの確認メールが届きます。登録プロセス全体を完了するには、メールボックスを確認し、登録を確定してください。

## サインインまたはサインアウト {#sign-in-or-sign-out}

### サインイン {#sign-in}

電子メールとパスワードを使用してTiDB Cloudにログインするには、次の手順を実行します。

1. TiDB Cloud [ログイン](https://tidbcloud.com/)ページに移動します。

2. メールアドレスとパスワードを入力してください。

3. **Sign In**をクリックします。

ログインが成功すると、 TiDB Cloudコンソールに移動します。

### サインアウト {#sign-out}

TiDB Cloudコンソールの左下隅で<MDSvgIcon name="icon-top-account-settings" />をクリックし、**Logout**を選択します。

## パスワードポリシー {#password-policy}

TiDB Cloudは、登録ユーザーに対してデフォルトのパスワードポリシーを設定します。パスワードがポリシーを満たしていない場合は、パスワード設定時にプロンプトが表示されます。

デフォルトのパスワードポリシーは次のとおりです。

- 長さは 8 文字以上。
- 少なくとも 1つの大文字 (A から Z)。
- 少なくとも 1つの小文字 (a-z)。
- 少なくとも 1つの数字 (0 ～ 9)。
- 新しいパスワードは、以前の 4つのパスワードと同じであってはなりません。

## パスワードをリセットする {#reset-a-password}

> **Note:**
>
> このセクションは、メールアドレスとパスワードを使用したTiDB Cloudの登録にのみ適用されます。Google SSOまたはGitHub SSOを使用してTiDB Cloudにサインアップした場合、パスワードはGoogleまたはGitHubによって管理され、 TiDB Cloudコンソールを使用して変更できません。

パスワードを忘れた場合は、次の手順に従って電子メールでリセットできます。

1. TiDB Cloud [ログイン](https://tidbcloud.com/)ページに移動します。

2. **Forgot password**をクリックし、パスワードをリセットするためのリンクが記載されたメールを確認してください。

## パスワードを変更する {#change-a-password}

> **Note:**
>
> メールアドレスとパスワードでTiDB Cloudにサインアップする場合は、90日ごとにパスワードをリセットすることをお勧めします。リセットしない場合、 TiDB Cloudにログインする際に、パスワードの有効期限切れを知らせるリマインダーが表示されます。

1. TiDB Cloudコンソールの左下隅にある<MDSvgIcon name="icon-top-account-settings" />をクリックします。

2. **Account Settings**をクリックします。

3. **Password**セクションで、 **Change Password**をクリックし、 TiDB Cloudからの電子メールを確認してパスワードをリセットします。

## 個人の多要素認証を管理する {#manage-personal-multi-factor-authentication}

> **Note:**
>
> - このセクションは、メールアドレスとパスワードを使用してTiDB Cloudに[サインアップ](https://tidbcloud.com/free-trial)する場合にのみ適用されます。Google、GitHub、またはMicrosoft SSOを使用してTiDB Cloudにサインアップする場合は、選択したID管理プラットフォームでMFAを有効にできます。
> - SSO ログインシナリオでTiDB Cloud MFA を有効にしている場合は、アカウントのセキュリティを確保するために、 **2025年 9月 30日**までに MFA 管理を SSO ID 管理プラットフォームに移行してください。

多要素認証（MFA）は、認証アプリを使用してログイン時にワンタイム認証コードを生成することで、セキュリティを強化します。ログインすると、 TiDB Cloud はパスワードとMFA認証コードの両方を検証します。このパスワードを生成するには、iOS または Android App Store で提供されている Google Authenticator や Authy などの認証アプリを使用できます。

### MFAを有効にする {#enable-mfa}

1. TiDB Cloudコンソールの左下隅にある<MDSvgIcon name="icon-top-account-settings" />をクリックします。

2. **Account Settings**をクリックします。

3. **Multi-Factor Authentication**セクションで、 **Enable**をクリックします。

4. 本人確認のため、アカウントのパスワードを入力してください。

5. **Set Up Authenticator App**セクションで、認証アプリを使用して QR コードをスキャンし、MFA デバイスを関連付けます。

6. アプリによって生成された認証コードを入力して、MFA デバイスの関連付けを完了します。

7. ワンタイムリカバリコードを保存します。このコードは、MFA デバイスが利用できない場合に認証するのに役立ちます。

> **Note:**
>
> - アカウントのセキュリティを維持するために、回復コードを安全に保管する必要があります。
> - ログイン時に MFA 認証にリカバリコードを使用すると、認証が成功するとシステムによって新しいリカバリコードが自動的に生成されます。

### MFAを無効にする {#disable-mfa}

1. TiDB Cloudコンソールの左下隅にある<MDSvgIcon name="icon-top-account-settings" />をクリックします。

2. **Account Settings**をクリックします。

3. **Multi-Factor Authentication**セクションで、 **Disable**をクリックします。

4. 操作を確認するには、アカウントのパスワードと MFA 認証コードを入力します。

> **Note:**
>
> - MFAを無効にするとアカウントのセキュリティが低下します。慎重に進めてください。
> - [MFA を適用する](#enforce-multi-factor-authentication-for-an-organization)組織に所属している場合、個人 MFA を無効にすると、再度 MFA を有効にするまで、その組織へのパスワード認証によるアクセスがブロックされます。

## 組織に対して多要素認証を適用する {#enforce-multi-factor-authentication-for-an-organization}

組織レベルの多要素認証 (MFA) は、デフォルトでは無効になっています。

`Organization Owner` は、[Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md) が有効かどうかにかかわらず、組織に対して MFA の適用を有効にできます。組織レベルの MFA が有効になると、パスワードでサインインするすべてのメンバーは、TiDB Cloudコンソールで組織にアクセスする前に MFA を設定し、MFA 検証を完了する必要があります。

### 組織レベルの MFA の仕組み {#how-organization-level-mfa-works}

組織で [Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md) が有効になっているかどうかに応じて、ログイン URL は異なります。

- Cloud Organization SSO が有効な場合は、組織のカスタムログイン URL を使用します。
- それ以外の場合は、公開されている TiDB Cloud ログインページを使用します。

MFA の適用は、ログイン URL のみではなく、現在のセッションの認証方法によって決まります。

| ログインの入口 | 認証方法 | MFA の適用方法 |
| --- | --- | --- |
| 公開されている TiDB Cloud ログインページ | メールアドレスとパスワード | 組織レベルの MFA が有効な場合、TiDB Cloud は、メンバーが組織にアクセスする前に MFA を設定するか、MFA 検証を完了することを要求します。 |
| 組織のカスタムログインページ | ユーザー名とパスワード | 組織レベルの MFA が有効な場合、Cloud Organization SSO が有効であっても、TiDB Cloud は、メンバーが組織にアクセスする前に MFA を設定するか、MFA 検証を完了することを要求します。 |
| 公開または組織のカスタムログインページ | Google、GitHub、または Microsoft | TiDB Cloud は、これらのサインインに対して追加の MFA を適用しません。MFA を必須にするには、対応する ID プロバイダーで設定してください。 |
| 組織のカスタムログインページ | OIDC または SAML | TiDB Cloud は、これらのサインインに対して追加の MFA を適用しません。MFA を必須にするには、エンタープライズ ID プロバイダー (IdP) で MFA ポリシーを設定してください。 |

組織レベルの MFA が有効な場合、以下の追加事項が適用されます。

- **メンバーのサインインフロー**: メンバーがパスワードでサインインし、MFA を適用する組織にアクセスするか、その組織に切り替えると、TiDB Cloud はその MFA ステータスを確認します。
    - [個人 MFA](#enable-mfa) を有効にしていないメンバーには、組織にアクセスする前に認証アプリを設定するよう求められます。
    - 個人 MFA を有効にしているメンバーは、現在のセッションがまだ検証されていない場合、6 桁の認証アプリコードまたは保存済みのワンタイム リカバリコードで検証します。

    この要件は、次回のサインインを待たずに、既存のパスワード認証済みセッションにも、次回のコンソール操作またはページ更新時に適用されます。

- **複数組織のアカウント**: 個人 MFA の登録は TiDB Cloud アカウント全体で共有されますが、MFA の適用は組織ごとに行われます。保護された組織の MFA を完了する前でも、アクセス権のある別の組織に切り替えたり、サポートに連絡したり、サインアウトしたりできます。
- **コンソールの範囲**: この設定は TiDB Cloudコンソールへのアクセスにのみ適用されます。データベース接続や、TiDB Cloud API キーで認証される API リクエストには影響しません。

### 組織レベルの MFA を有効または無効にする {#enable-or-disable-organization-level-mfa}

組織レベルの MFA を有効にする前に、次の前提条件を満たしていることを確認してください。

- 対象組織で `Organization Owner` ロールを持っていること。その他のメンバーは、この設定を読み取り専用モードで表示できます。
- メールアドレスとパスワードでサインインする場合は、まず **Account Settings** で[個人 MFA](#enable-mfa) を有効にする必要があります。そうしないと、**Enable** オプションは使用できず、コンソールは **Account Settings** に誘導します。Google、GitHub、Microsoft、OIDC、または SAML でサインインする場合は、最初に個人 MFA を有効にしなくても、以下と同じ手順で組織レベルの MFA を有効にできます。

組織レベルの MFA を有効にするには、次の手順を実行します。

1. [TiDB Cloudコンソール](https://tidbcloud.com) にサインインし（[Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md) が有効な場合は組織のカスタムログイン URL を使用）、左上隅のコンボボックスを使用して対象の組織に切り替えます。

2. 左側のナビゲーションペインで、**Organization Settings** > **Authentication** をクリックします。

3. **Organization Enforcement MFA** セクションで、**Enable** をクリックし、ダイアログで変更を確認します。

後で組織レベルの MFA を無効にするには、**Organization Settings** > **Authentication** に移動し、**Organization Enforcement MFA** セクションで **Disable** をクリックして、ダイアログの指示に従って確認します。

> **Note:**
>
> 組織レベルの MFA 適用を無効にしても、個々のメンバーの個人 MFA はオフになりません。
