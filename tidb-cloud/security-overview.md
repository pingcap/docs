---
title: Security Overview
summary: Learn about the comprehensive security framework of TiDB Cloud, including identity management, network isolation, data protection, access control, and auditing.
---

# Security Overview

TiDB Cloud provides a comprehensive and flexible security framework, covering all stages of the data lifecycle. The platform offers full protection across identity and access management, network security and isolation, data access control, database access control, and audit logging.

<CustomContent plan="byoc">

For TiDB Cloud BYOC, security is a shared responsibility between PingCAP and customers. For more information about how responsibilities are shared across infrastructure management, access control, data protection, and operations, see [Shared Responsibilities](/tidb-cloud/byoc/byoc-shared-responsibilities.md).

</CustomContent>

## Identity and access management

TiDB Cloud supports multiple authentication methods, including [email and password login](/tidb-cloud/tidb-cloud-password-authentication.md), [standard SSO](/tidb-cloud/tidb-cloud-sso-authentication.md), and [organization-level SSO](/tidb-cloud/tidb-cloud-org-sso-authentication.md).

TiDB Cloud provides layered role and permission management. Users who sign in with a password can enable personal multi-factor authentication (MFA). Organization owners can also [enforce MFA for password sign-ins to their organization](/tidb-cloud/tidb-cloud-password-authentication.md#enforce-multi-factor-authentication-for-an-organization) to strengthen account security. Flexible [identity and access controls](/tidb-cloud/manage-user-access.md) let you manage project and resource access with fine-grained permissions, ensuring that you can maintain the principle of least privilege.

## Network security and isolation

TiDB Cloud provides private endpoints, VPC Peering, and IP access lists for network isolation and access control.

You can encrypt all communications using TLS to ensure the confidentiality and integrity of data in transit. Network access controls ensure that only authorized sources can access cluster or instance resources, enhancing overall security.

## Data access control

<CustomContent plan="starter,essential,dedicated">

TiDB Cloud Dedicated supports using AWS KMS, Azure Key Vault, and Google Cloud KMS to provide CMEK.

For {{{ .dedicated }}} clusters with Customer-Managed Encryption Keys (CMEK) enabled, TiDB Cloud provides encryption for both data at rest and backups.

Combined with robust key management mechanisms, you can control the lifecycle and usage of encryption keys, further enhancing data security and compliance.

For more information, see the following documentation:

- [Encryption at Rest Using Customer-Managed Encryption Keys on AWS](/tidb-cloud/tidb-cloud-encrypt-cmek-aws.md)
- [Encryption at Rest Using Customer-Managed Encryption Keys on Azure](/tidb-cloud/tidb-cloud-encrypt-cmek-azure.md)
- [Encryption at Rest Using Customer-Managed Encryption Keys on Google Cloud](/tidb-cloud/tidb-cloud-encrypt-cmek-gcp.md)

</CustomContent>

<CustomContent plan="premium">

For {{{ .premium }}} instances, Enhanced Data Encryption adds database-layer encryption on top of the default storage-layer encryption to protect database data and backup data at rest. You can register a Customer-Managed Encryption Key (CMEK) from AWS KMS or Alibaba Cloud KMS once in your organization and reuse it across instances in the same cloud provider and region. You control master key authorization, rotation, and lifecycle in your cloud account, while TiDB Cloud tracks key status and usage.

For more information, see [Enhanced Data Encryption](/tidb-cloud/premium/enhanced-data-encryption-premium.md).

</CustomContent>

<CustomContent plan="byoc">

With {{{ .byoc }}}, the TiDB data plane runs in your cloud account. You can use your cloud provider's IAM policies, network controls, encryption settings, and key management capabilities to control access to data-plane resources and meet your security and compliance requirements.

</CustomContent>

## Database access control

TiDB Cloud provides a user- and role-based access control mechanism, combining static and dynamic privileges. You can assign roles to users to manage and distribute permissions in a more fine-grained way.

For [TiDB Cloud Dedicated](/tidb-cloud/select-cluster-tier.md#tidb-cloud-dedicated) clusters, you can [configure and manage the root account password](/tidb-cloud/configure-security-settings.md) and restrict access through [IP access lists](/tidb-cloud/configure-ip-access-list.md) to protect sensitive accounts.

## Audit logging

TiDB Cloud provides audit logs for both console and database operations to support activity tracking, compliance monitoring, and security incident investigation.

Audit logs record your actions, operation times, and sources, providing reliable evidence for enterprise security management.
