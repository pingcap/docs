---
title: Shared Responsibilities for TiDB Cloud BYOC
summary: Learn how PingCAP and customers share responsibilities for managing and securing a TiDB Cloud BYOC environment.
---

# Shared Responsibilities for TiDB Cloud BYOC

TiDB Cloud Bring Your Own Cloud (BYOC) follows a shared responsibility model. PingCAP and customers work together to manage and secure the BYOC environment.

The following tables provide a general overview of how responsibilities are shared between PingCAP and customers.

## Cloud infrastructure management

| Task | PingCAP | Customer |
|:---|:---:|:---:|
| Prepare the cloud account | | ✔ |
| Manage cloud resource quotas | | ✔ |
| Configure network connectivity | ✔ | ✔ |
| Provision and manage infrastructure | ✔ | ✔ |
| Manage Kubernetes clusters | ✔ | |
| Provision TiDB instances | ✔ | ✔ |

## Maintenance and security

| Task | PingCAP | Customer |
|:---|:---:|:---:|
| Upgrade database software | ✔ | |
| Patch database software vulnerabilities | ✔ | |
| Manage infrastructure security | ✔ | ✔ |
| Manage resource capacity | ✔ | ✔ |

## Access control

| Task | PingCAP | Customer |
|:---|:---:|:---:|
| Manage cloud IAM roles and permissions | ✔ | ✔ |
| Manage database users and privileges | | ✔ |
| Implement access control and auditing | ✔ | ✔ |

## Data protection and availability

| Task | PingCAP | Customer |
|:---|:---:|:---:|
| Manage data encryption | ✔ | ✔ |
| Manage backups and recovery | ✔ | ✔ |
| Maintain high availability | ✔ | ✔ |
| Manage disaster recovery | ✔ | ✔ |

## Monitoring and technical support

| Task | PingCAP | Customer |
|:---|:---:|:---:|
| Monitor database health | ✔ | ✔ |
| Manage logging and auditing | ✔ | ✔ |
| Investigate and troubleshoot issues | ✔ | ✔ |
| Manage emergency access | ✔ | ✔ |
