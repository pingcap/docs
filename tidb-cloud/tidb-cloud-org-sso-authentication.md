---
title: Organization SSO Authentication
summary: Learn how to log in to the TiDB Cloud console via your customized organization authentication.
---

# Organization SSO Authentication

Single Sign-On (SSO) is an authentication scheme that enables members in your TiDB Cloud [organization](/tidb-cloud/tidb-cloud-glossary.md#organization) to log in to TiDB Cloud using identities from an identity provider (IdP) instead of email addresses and passwords.

TiDB Cloud supports the following two types of SSO authentication:

- [Standard SSO](/tidb-cloud/tidb-cloud-sso-authentication.md): members can log in to the [TiDB Cloud console](https://tidbcloud.com/) using their GitHub, Google, or Microsoft authentication methods. The standard SSO is enabled by default for all organizations in TiDB Cloud.

- Cloud Organization SSO: members can log in to a custom login page of TiDB Cloud using the authentication methods specified by your organization. The Cloud Organization SSO is disabled by default.

Compared with standard SSO, Cloud Organization SSO provides more flexibility and customization so you can better meet your organization's security and compliance requirements. For example, you can specify which authentication methods are displayed on the login page, limit which email address domains are allowed for login, and let your members log in to TiDB Cloud with your identity provider (IdP) that uses the [OpenID Connect (OIDC)](https://openid.net/connect/) or [Security Assertion Markup Language (SAML)](https://en.wikipedia.org/wiki/Security_Assertion_Markup_Language) identity protocol.

In this document, you will learn how to migrate the authentication scheme of your organization from standard SSO to Cloud Organization SSO.

> **Note:**
>
> The Cloud Organization SSO feature is only available for paid organizations.

## Before you begin

Before migrating to Cloud Organization SSO, check and confirm the items in this section for your organization.

> **Note:**
>
> - Once Cloud Organization SSO is enabled, it cannot be disabled.
> - To enable Cloud Organization SSO, you need to be in the `Organization Owner` role of your TiDB Cloud organization. For more information about roles, see [User roles](/tidb-cloud/manage-user-access.md#user-roles).

### Decide a custom URL for the TiDB Cloud login page of your organization

When Cloud Organization SSO is enabled, your members must use your custom URL instead of the public login URL (`https://tidbcloud.com`) to log in to TiDB Cloud.

The custom URL cannot be changed after the enablement, so you need to decide which URL to be used in advance.

The format of the custom URL is `https://tidbcloud.com/enterprise/signin/your-company-name`, in which you can customize your company name.

### Decide authentication methods for your organization members

TiDB Cloud provides the following authentication methods for Organization SSO.

- Username and password
- Google
- GitHub
- Microsoft
- OIDC
- SAML

When you enable Cloud Organization SSO, the first four methods are enabled by default. If you want to enforce the use of SSO for your organization, you can disable the username and password authentication method. If you keep username and password authentication enabled, you can also enable **Organization Enforcement MFA** to require MFA for password sign-in on your custom login page. Google, GitHub, Microsoft, OIDC, and SAML sign-ins do not receive an additional TiDB Cloud MFA challenge; configure MFA with their identity providers. For more information, see [Enforce multi-factor authentication for an organization](/tidb-cloud/tidb-cloud-password-authentication.md#enforce-multi-factor-authentication-for-an-organization).

All the enabled authentication methods will be displayed on your custom TiDB Cloud login page, so you need to decide which authentication methods to be enabled or disabled in advance.

### Decide whether to enable auto-provision

Auto-provision is a feature that allows members to automatically join an organization without requiring an invitation from the `Organization Owner` or `Project Owner`. In TiDB Cloud, it is disabled by default for all the supported authentication methods.

- When auto-provision is disabled for an authentication method, only users who have been invited by an `Organization Owner` or `Project Owner` can log in to your custom URL.
- When auto-provision is enabled for an authentication method, any users using this authentication method can log in to your custom URL. After login, they are automatically assigned the default `Organization Viewer` role within the organization.

For OIDC and SAML authentication methods, if you enable **Auto-provision Accounts**, you must configure **Allowed Email Domains** when you [configure the authentication method details](#step-2-configure-authentication-methods). For SAML, this requirement also applies if you enable **SCIM Provisioning Accounts**. Before you can use a domain in **Allowed Email Domains**, add and verify it in the **Domains** area.

For other authentication methods, if you choose to enable auto-provision, it is recommended to limit the allowed email domains for authentication.

### Notify your members about the Cloud Organization SSO migration plan

Before enabling Cloud Organization SSO, make sure to inform your members about the following:

- The custom login URL of TiDB Cloud
- The time when to start using the custom login URL instead of `https://tidbcloud.com` for login
- The available authentication methods
- Whether members need invitations to log in to the custom URL

## Step 1. Enable Cloud Organization SSO

To enable Cloud Organization SSO, take the following steps:

1. Log in to the [TiDB Cloud console](https://tidbcloud.com) as a user with the `Organization Owner` role, and then switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Organization Settings** > **Authentication**.
3. On the **Authentication** page, click **Enable** in the **Organization SSO** section.
4. In the dialog, enter the custom URL for your organization, which must be unique in TiDB Cloud.

    > **Note:**
    >
    > The URL cannot be changed once Cloud Organization SSO is enabled. Members in your organization will only be able to log in to TiDB Cloud using your custom URL. If you need to change the configured URL later, contact [TiDB Cloud Support](/tidb-cloud/tidb-cloud-support.md) for assistance.

5. Click the **I understand and confirm** check box, and then click **Enable**.

    > **Note:**
    >
    > If the dialog includes a list of users to be re-invited and re-join for Cloud Organization SSO, TiDB Cloud will automatically send the invitation emails to those users after you enable Cloud Organization SSO. After receiving the invitation email, each user needs to click the link in the email to verify their identity, and the custom login page shows.

## Step 2. Configure authentication methods

Enabling an authentication method in TiDB Cloud allows members using that method to log in to TiDB Cloud using your custom URL.

### Configure username and password, Google, GitHub, or Microsoft authentication methods

After enabling Cloud Organization SSO, you can configure username and password, Google, GitHub, or Microsoft authentication methods as follows:

1. On the **Organization Settings** page, enable or disable the Google, GitHub, or Microsoft authentication methods according to your need.
2. For an enabled authentication method, you can click <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 20H21M3.00003 20H4.67457C5.16376 20 5.40835 20 5.63852 19.9447C5.84259 19.8957 6.03768 19.8149 6.21663 19.7053C6.41846 19.5816 6.59141 19.4086 6.93732 19.0627L19.5001 6.49998C20.3285 5.67156 20.3285 4.32841 19.5001 3.49998C18.6716 2.67156 17.3285 2.67156 16.5001 3.49998L3.93729 16.0627C3.59139 16.4086 3.41843 16.5816 3.29475 16.7834C3.18509 16.9624 3.10428 17.1574 3.05529 17.3615C3.00003 17.5917 3.00003 17.8363 3.00003 18.3255V20Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg> to configure the method details.
3. In the method details, you can configure the following:

    - [**Auto-provision Accounts**](#decide-whether-to-enable-auto-provision)

        It is disabled by default. You can enable it according to your need. For security considerations, if you choose to enable auto-provision, it is recommended to limit the allowed email domains for authentication.

    - **Allowed Email Domains**

        After this field is configured, only the specified email domains of this authentication method can log in to TiDB Cloud using the custom URL. When filling in domain names, you need to exclude the `@` symbol and separate them with commas. For example, `company1.com,company2.com`.

        > **Note:**
        >
        > If you have configured email domains, before saving the settings, make sure that you add the email domain that you currently use for login, to avoid that you are locked out by TiDB Cloud.

4. Click **Save**.

### Add and verify domains for OIDC and SAML

If you want to enable **Auto-provision Accounts** for OIDC or SAML, or enable **SCIM Provisioning Accounts** for SAML, add and verify the email domains that your organization members use to sign in. In these cases, **Allowed Email Domains** is required, and only domains with the **Verified** status can be used.

If **Auto-provision Accounts** and **SCIM Provisioning Accounts** are disabled, **Allowed Email Domains** is optional. If you enter any domains in this field, they must still be verified in the **Domains** area.

To add and verify a domain, take the following steps:

1. In the left navigation pane, click **Organization Settings** > **Authentication**.
2. On the **Authentication** page, click **Add Domain** in the **Domains** area.
3. Enter the domain that you want to allow, for example, `example.com`, and then click **Add domain and next**.
4. In the verification dialog, copy the TXT record **Host** and **Value**.
5. In your DNS provider, add a TXT record using the copied **Host** and **Value**.
6. Wait for DNS propagation, return to TiDB Cloud, and then click **Verify**.

    DNS changes can take several minutes to take effect. If verification fails, wait a few minutes, and then try again.

7. Confirm that the domain status becomes **Verified**.

### Configure the OIDC authentication method

If you have an identity provider that uses the OIDC identity protocol, you can enable the OIDC authentication method for TiDB Cloud login.

In TiDB Cloud, the OIDC authentication method is disabled by default. After enabling Cloud Organization SSO, you can enable and configure the OIDC authentication method as follows:

1. Get the following information from your identity provider for TiDB Cloud Organization SSO:

    - Issuer URL
    - Client ID
    - Client secret

2. On the **Authentication** page of your TiDB Cloud console, locate the row of OIDC in the **Authentication Methods** area, and then click <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 20H21M3.00003 20H4.67457C5.16376 20 5.40835 20 5.63852 19.9447C5.84259 19.8957 6.03768 19.8149 6.21663 19.7053C6.41846 19.5816 6.59141 19.4086 6.93732 19.0627L19.5001 6.49998C20.3285 5.67156 20.3285 4.32841 19.5001 3.49998C18.6716 2.67156 17.3285 2.67156 16.5001 3.49998L3.93729 16.0627C3.59139 16.4086 3.41843 16.5816 3.29475 16.7834C3.18509 16.9624 3.10428 17.1574 3.05529 17.3615C3.00003 17.5917 3.00003 17.8363 3.00003 18.3255V20Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg> to show the OIDC method details.
3. In the method details, you can configure the following:

    - **Name**

        Specify a name for the OIDC authentication method to be displayed on your custom login page.

    - **Issuer URL**, **Client ID**, and **Client Secret**

        Paste the corresponding values that you get from your IdP.

    - [**Auto-provision Accounts**](#decide-whether-to-enable-auto-provision)

        It is disabled by default. You can enable it as needed.

    - **Allowed Email Domains**

        This field is required if you enable **Auto-provision Accounts** for OIDC. Enter only domains that you have verified in the **Domains** area. Only users with these email domains can log in to TiDB Cloud using the custom URL and be auto-provisioned into your organization. Exclude the `@` symbol and separate multiple domains with commas. For example, `company1.com,company2.com`.

        If **Auto-provision Accounts** is disabled, this field is optional. If you enter any domains, they must still be verified in the **Domains** area.

        > **Note:**
        >
        > Before saving the settings, make sure that you include the verified email domain that you currently use for login, to avoid being locked out of TiDB Cloud.

4. Click **Save**.

### Configure the SAML authentication method

If you have an identity provider that uses the SAML identity protocol, you can enable the SAML authentication method for TiDB Cloud login.

> **Note:**
>
> TiDB Cloud uses email addresses as unique identifiers for different users. Therefore, ensure that the `email` attribute for your organization members is configured in your identity provider.

In TiDB Cloud, the SAML authentication method is disabled by default. After enabling Cloud Organization SSO, you can enable and configure the SAML authentication method as follows:

1. On the **Authentication** page of your TiDB Cloud console, locate the row of SAML in the **Authentication Methods** area, and then click <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 20H21M3.00003 20H4.67457C5.16376 20 5.40835 20 5.63852 19.9447C5.84259 19.8957 6.03768 19.8149 6.21663 19.7053C6.41846 19.5816 6.59141 19.4086 6.93732 19.0627L19.5001 6.49998C20.3285 5.67156 20.3285 4.32841 19.5001 3.49998C18.6716 2.67156 17.3285 2.67156 16.5001 3.49998L3.93729 16.0627C3.59139 16.4086 3.41843 16.5816 3.29475 16.7834C3.18509 16.9624 3.10428 17.1574 3.05529 17.3615C3.00003 17.5917 3.00003 17.8363 3.00003 18.3255V20Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg> to show the SAML method details.
2. From the **Authentication Method Details** pane, copy the following values, which TiDB Cloud prepopulates before you enter the **Sign on URL** and **Signing Certificate**:

    - **Entity ID**: it is the service provider (SP) entity ID for TiDB Cloud.
    - **Postback URL**: it is the SAML endpoint (also known as the Assertion Consumer Service (ACS) URL or Reply URL) to which your identity provider sends SAML responses.

3. In your identity provider, use the **Entity ID** and **Postback URL** from the previous step to create or configure a SAML application for TiDB Cloud. If an SSO team manages your identity provider, provide these values to that team.

    Then, get the following information from your identity provider:

    - Sign on URL
    - Signing Certificate

4. Return to the **Authentication Method Details** pane in the TiDB Cloud console, and then configure the following:

    - **Name**

        Specify a name for the SAML authentication method to be displayed on your custom login page.

    - **Sign on URL**

        Paste the URL that you get from your IdP.

    - **Signing Certificate**

        Paste the entire signing certificate from your IdP, including the starting line `---begin certificate---` and the end line `---end certificate---`.

    - [**Auto-provision Accounts**](#decide-whether-to-enable-auto-provision)

        It is disabled by default. You can enable it as needed.

    - **Allowed Email Domains**

        This field is required if you enable **Auto-provision Accounts** or **SCIM Provisioning Accounts** for SAML. Enter only domains that you have verified in the **Domains** area. Only users with these email domains can log in to TiDB Cloud using the custom URL and be provisioned into your organization. Exclude the `@` symbol and separate multiple domains with commas. For example, `company1.com,company2.com`.

        If both **Auto-provision Accounts** and **SCIM Provisioning Accounts** are disabled, this field is optional. If you enter any domains, they must still be verified in the **Domains** area.

        > **Note:**
        >
        > Before saving the settings, make sure that you include the verified email domain that you currently use for login, to avoid being locked out of TiDB Cloud.

    - **SCIM Provisioning Accounts**

        It is disabled by default. You can enable it if you want to centralize and automate provisioning, deprovisioning, and identity management for TiDB Cloud organization users and groups from your identity provider. For detailed configuration steps, see [Configure SCIM provisioning](#configure-scim-provisioning).

        Before enabling **SCIM Provisioning Accounts**, add and verify the email domains for users to be provisioned, and configure them in the **Allowed Email Domains** field.

5. Click **Activate**.

#### Configure SCIM provisioning

[System for Cross-domain Identity Management (SCIM)](https://www.rfc-editor.org/rfc/rfc7644) is an open standard that automates the exchange of user identity information between identity domains and IT systems. By configuring SCIM provisioning, user groups from your identity provider can be automatically synchronized to TiDB Cloud, and you can centrally manage roles for these groups in TiDB Cloud.

> **Note:**
>
> SCIM provisioning can be enabled only on the [SAML authentication method](#configure-the-saml-authentication-method).

1. In TiDB Cloud, enable the **SCIM Provisioning Accounts** option of the [SAML authentication method](#configure-the-saml-authentication-method), and then record the following information for later use.

    - SCIM connector base URL
    - Unique identifier field for users
    - Authentication Mode

2. In your identity provider, configure SCIM provisioning for TiDB Cloud.

    1. In your identity provider, add SCIM provisioning for your TiDB Cloud organization to your SAML app integration.

        For example, if your identity provider is Okta, see [Add SCIM provisioning to app integrations](https://help.okta.com/en-us/content/topics/apps/apps_app_integration_wizard_scim.htm).

    2. Assign your SAML app integration to the desired groups in your identity provider so members in the groups can access and use the app integration.

        For example, if your identity provider is Okta, see [Assign an app integration to a group](https://help.okta.com/en-us/content/topics/provisioning/lcm/lcm-assign-app-groups.htm).

   3. Push user groups from your identity provider to TiDB Cloud.

        For example, if your identity provider is Okta, see [Manage group push](https://help.okta.com/en-us/content/topics/users-groups-profiles/usgp-group-push-main.htm).

3. In TiDB Cloud, view groups pushed from your identity provider.

    1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
    2. In the left navigation pane, click **Organization Settings** > **Authentication**.
    3. Click the **Groups** tab. The groups synchronized from your identity provider are displayed.
    4. To view users in a group, click **View**.

4. In TiDB Cloud, grant roles to the groups pushed from your identity provider.

    > **Note:**
    >
    > Granting a role to a group means all members in the group gain that role. If a group includes members already in your TiDB Cloud organization, these members also gain the new role of the group.

    1. To grant organization roles to the groups, click **By organization**, and then configure the roles in the **Organization Role** column. To learn about permissions of organization roles, see [Organization roles](/tidb-cloud/manage-user-access.md#organization-roles).
    2. To grant project roles to the groups, click **By project**, and then configure the roles in the **Project Role** column. To learn about permissions of the project roles, see [Project roles](/tidb-cloud/manage-user-access.md#project-roles).

5. If you change the members of the pushed groups in your identity provider, these changes are dynamically synchronized to the corresponding groups in TiDB Cloud.

    - If new members are added to the groups in your identity provider, these members gain the roles of the corresponding groups.
    - If some members are removed from the groups in your identity provider, these members are also removed from the corresponding groups in TiDB Cloud.
