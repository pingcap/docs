---
title: 密码认证
summary: 了解如何在 TiDB Cloud 中管理密码、配置个人多因素认证（MFA）以及在组织级别强制实施 MFA。
---

# 密码认证

本文档介绍如何在 TiDB Cloud 控制台中管理密码、启用个人多因素认证（MFA），以及针对密码登录在组织级别强制实施 MFA。密码和个人 MFA 管理仅适用于使用邮箱地址和密码[注册](https://tidbcloud.com/free-trial) TiDB Cloud 的用户。

## 注册

你可以使用邮箱和密码[注册](https://tidbcloud.com/free-trial) TiDB Cloud，或选择使用 Google、GitHub 或 Microsoft 账号进行单点登录（SSO）。

- 如果你使用邮箱和密码注册 TiDB Cloud，可以按照本文档管理密码。
- 如果你选择使用 Google、GitHub 或 Microsoft SSO 登录 TiDB Cloud，你的密码由所选平台管理，无法使用 TiDB Cloud 控制台更改。

要使用邮箱和密码注册 TiDB Cloud 账号，请执行以下步骤：

1. 访问 TiDB Cloud [注册](https://tidbcloud.com/free-trial)页面并填写注册信息。

2. 阅读隐私政策和服务协议，然后选择**我同意隐私政策和服务协议**。

3. 点击**注册**。

你将收到 TiDB Cloud 的验证邮件。要完成整个注册过程，请检查你的邮箱并确认注册。

## 登录或登出

### 登录

要使用邮箱和密码登录 TiDB Cloud，请执行以下步骤：

1. 访问 TiDB Cloud [登录](https://tidbcloud.com/)页面。

2. 填写你的邮箱和密码。

3. 点击**登录**。

如果登录成功，你将被引导至 TiDB Cloud 控制台。

### 登出

在 TiDB Cloud 控制台左下角，点击 <MDSvgIcon name="icon-top-account-settings" /> 并选择**退出登录**。

## 密码策略

TiDB Cloud 为注册用户设置了默认密码策略。如果你的密码不符合策略要求，在设置密码时会收到提示。

默认密码策略如下：

- 至少 8 个字符长度。
- 至少包含 1 个大写字母（A-Z）。
- 至少包含 1 个小写字母（a-z）。
- 至少包含 1 个数字（0-9）。
- 新密码不能与前四个密码相同。

## 重置密码

> **注意：**
>
> 本节仅适用于使用邮箱和密码注册的 TiDB Cloud 用户。如果你使用 Google SSO 或 GitHub SSO 注册 TiDB Cloud，你的密码由 Google 或 GitHub 管理，无法使用 TiDB Cloud 控制台更改。

如果你忘记了密码，可以通过邮箱重置密码，步骤如下：

1. 访问 TiDB Cloud [登录](https://tidbcloud.com/)页面。

2. 点击**忘记密码**，然后检查你的邮箱获取重置密码的链接。

## 更改密码

> **注意：**
>
> 如果你使用邮箱和密码注册 TiDB Cloud，建议每 90 天重置一次密码。否则，当你登录 TiDB Cloud 时，会收到密码过期提醒，提示你更改密码。

1. 点击 TiDB Cloud 控制台左下角的 <MDSvgIcon name="icon-top-account-settings" />。

2. 点击**账号设置**。

3. 在**密码**部分，点击**更改密码**，然后检查你的邮箱获取 TiDB Cloud 重置密码的链接。

## 管理个人多因素认证 {#manage-personal-multi-factor-authentication}

> **注意：**
>
> - 本节仅适用于使用邮箱和密码[注册](https://tidbcloud.com/free-trial) TiDB Cloud 的用户。如果你使用 Google、GitHub 或 Microsoft SSO 注册 TiDB Cloud，你可以在所选身份管理平台上启用 MFA。
> - 如果你在 SSO 登录场景下启用了 TiDB Cloud MFA，请在 **2025 年 9 月 30 日**之前将 MFA 管理迁移到你的 SSO 身份管理平台，以确保账号安全。

多因素认证（MFA）通过要求使用认证器应用程序生成一次性验证码来增加额外的安全性。登录时，TiDB Cloud 会同时验证你的密码和 MFA 验证码。你可以使用 iOS 或 Android 应用商店中的任何认证器应用程序生成此密码，例如 Google Authenticator 和 Authy。

### 启用 MFA {#enable-mfa}

1. 点击 TiDB Cloud 控制台左下角的 <MDSvgIcon name="icon-top-account-settings" />。

2. 点击**账号设置**。

3. 在**多因素认证**部分，点击**启用**。

4. 输入你的账号密码以确认身份。

5. 在**设置认证器应用程序**部分，使用认证器应用程序扫描二维码并关联你的 MFA 设备。

6. 输入应用程序生成的认证码以完成 MFA 设备关联。

7. 保存一次性恢复码，当你的 MFA 设备不可用时，可以使用该恢复码进行认证。

> **注意：**
>
> - 你需要安全地存储恢复码以维护账号安全。
> - 如果你在登录时使用恢复码进行 MFA 验证，系统会在验证成功后自动生成新的恢复码。

### 禁用 MFA

1. 点击 TiDB Cloud 控制台左下角的 <MDSvgIcon name="icon-top-account-settings" />。

2. 点击**账号设置**。

3. 在**多因素认证**部分，点击**禁用**。

4. 输入你的账号密码和 MFA 认证码以确认操作。

> **注意：**
>
> - 禁用 MFA 会降低你的账号安全性。请谨慎操作。
> - 如果你属于某个[强制实施 MFA](#enforce-multi-factor-authentication-for-an-organization) 的组织，禁用个人 MFA 将阻止你通过密码认证访问该组织，直到你重新启用 MFA。

## 在组织级别强制实施多因素认证 {#enforce-multi-factor-authentication-for-an-organization}

默认情况下，组织级别的多因素认证（MFA）处于禁用状态。

无论是否启用了 [Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md)，`Organization Owner` 都可以为组织强制启用 MFA。启用组织级别 MFA 后，所有使用密码登录的成员都必须先设置 MFA 并完成 MFA 验证，然后才能在 TiDB Cloud 控制台中访问该组织。

### 组织级别 MFA 的工作方式 {#how-organization-level-mfa-works}

根据你的组织是否启用了 [Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md)，登录 URL 会有所不同：

- 如果启用了 Cloud Organization SSO，请使用你组织的自定义登录 URL。
- 否则，请使用公开的 TiDB Cloud 登录页面。

是否强制要求 MFA 取决于当前会话的认证方式，而不只是登录 URL：

| 登录入口 | 认证方法 | MFA 强制实施方式 |
| --- | --- | --- |
| 公开的 TiDB Cloud 登录页面 | 邮箱和密码 | 启用组织级别 MFA 后，TiDB Cloud 要求成员在访问组织之前设置 MFA 或完成 MFA 验证。 |
| 组织的自定义登录页面 | 用户名和密码 | 启用组织级别 MFA 后，TiDB Cloud 要求成员在访问组织之前设置 MFA 或完成 MFA 验证，即使已启用 Cloud Organization SSO 也是如此。 |
| 公开登录页面或组织的自定义登录页面 | Google、GitHub 或 Microsoft | TiDB Cloud 不会对此类登录强制实施额外的 MFA。如需强制要求 MFA，请通过相应的身份提供商进行配置。 |
| 组织的自定义登录页面 | OIDC 或 SAML | TiDB Cloud 不会对此类登录强制实施额外的 MFA。如需强制要求 MFA，请在你的企业身份提供商（IdP）中配置 MFA 策略。 |

启用组织级别 MFA 后，还适用以下附加说明：

- **成员登录流程**：当成员使用密码登录并访问或切换到强制实施 MFA 的组织时，TiDB Cloud 会检查其 MFA 状态：
    - 尚未启用[个人 MFA](#enable-mfa) 的成员会在访问组织之前被提示设置认证器应用。
    - 已启用个人 MFA 的成员，如果其当前会话尚未完成验证，则需使用 6 位认证器验证码或其保存的一次性恢复码进行验证。

    此要求也适用于现有的密码认证会话：在其下一次控制台操作或页面刷新时即会生效，无需等到下一次登录。

- **多组织账户**：个人 MFA 设置在你的 TiDB Cloud 账户下的所有组织间共享，而 MFA 强制实施则按组织分别生效。在完成受保护组织的 MFA 之前，你仍然可以切换到你有权访问的其他组织、联系支持或退出登录。
- **控制台访问范围**：此设置仅适用于 TiDB Cloud 控制台访问。它不会影响数据库连接或使用 TiDB Cloud API 密钥认证的 API 请求。

### 启用或禁用组织级别 MFA {#enable-or-disable-organization-level-mfa}

在启用组织级别 MFA 之前，请确保满足以下前提条件：

- 你在目标组织中拥有 `Organization Owner` 角色。其他成员可以只读方式查看此设置。
- 如果你使用邮箱地址和密码登录，则必须先在**账号设置**中[启用个人 MFA](#enable-mfa)；否则，**Enable** 选项不可用，控制台会引导你前往**账号设置**。如果你使用 Google、GitHub、Microsoft、OIDC 或 SAML 登录，则无需先启用个人 MFA，也可以按照以下相同步骤启用组织级别 MFA。

如需启用组织级别 MFA，请执行以下步骤：

1. 登录 [TiDB Cloud 控制台](https://tidbcloud.com)（如果启用了 [Cloud Organization SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md)，则登录你组织的自定义登录 URL），然后使用左上角的下拉框切换到目标组织。

2. 在左侧导航栏中，点击 **Organization Settings** > **Authentication**。

3. 在 **Organization Enforcement MFA** 部分，点击 **Enable**，然后在对话框中确认更改。

如需稍后禁用组织级别 MFA，请前往 **Organization Settings** > **Authentication**，在 **Organization Enforcement MFA** 部分点击 **Disable**，然后按照对话框中的提示进行确认。

> **注意：**
>
> 禁用组织级别 MFA 强制实施不会关闭各个成员的个人 MFA。
