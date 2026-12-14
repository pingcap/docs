---
title: Changelog
summary: Changes to the TiDB Cloud Lake API for Agents, newest first.
---

# Changelog

This page lists the changes to the endpoints in this section. The newest changes are at the top. Read this page when you update an agent, a skill, or a script that calls these endpoints.

Each entry has a date. An entry can have these parts:

| Part | Meaning |
|---|---|
| Added | New endpoints or new optional fields. Existing calls continue to work. |
| Changed | Changes to behavior, fields, or limits. |
| Deprecated | The endpoint or field continues to work, but it will be removed. The entry tells you what to use instead. |
| Removed | The endpoint or field is not available. |

A change that can cause existing calls to fail has the mark **Breaking**. The entry gives the steps to migrate.

## 2026-12-xx <!--- update the date when you release a new version --->

First release. An API token can call 67 endpoints in 12 categories:

| Category | Endpoints |
|---|---|
| [Query API](/tidb-cloud-lake/guides/lake-api-query.md) | 5 |
| [Query results](/tidb-cloud-lake/guides/lake-api-query-results.md) | 3 |
| [Query history](/tidb-cloud-lake/guides/lake-api-query-history.md) | 5 |
| [Warehouses](/tidb-cloud-lake/guides/lake-api-warehouses.md) | 5 |
| [Organization and metrics](/tidb-cloud-lake/guides/lake-api-organization-and-metrics.md) | 2 |
| [Catalog](/tidb-cloud-lake/guides/lake-api-catalog.md) | 7 |
| [SQL tasks](/tidb-cloud-lake/guides/lake-api-sql-tasks.md) | 2 |
| [Account](/tidb-cloud-lake/guides/lake-api-account.md) | 2 |
| [Organization](/tidb-cloud-lake/guides/lake-api-organization.md) | 2 |
| [Task flows](/tidb-cloud-lake/guides/lake-api-task-flows.md) | 9 |
| [Data sources](/tidb-cloud-lake/guides/lake-api-data-sources.md) | 12 |
| [Data integration tasks](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md) | 13 |

The [Endpoint Index](/tidb-cloud-lake/guides/lake-api-overview.md#endpoint-index) lists each endpoint with its method, path, type, and access level.

These conventions apply to all endpoints. This page will record each change to them:

- The API origin is `https://lake.tidbcloud.com`.
- Send the token in the `X-LAKE-TOKEN` header. The server rejects a request that also has an `Authorization` header or cookies. Refer to [Authentication](/tidb-cloud-lake/guides/lake-api-overview.md#authentication).
- Response headers use the `X-Lake-` prefix. For the Query API, send the value of `X-Lake-Route-Hint` back in `X-LAKE-ROUTE-HINT`.
- There are two request styles. v1 endpoints have the organization ID in the path. v2 endpoints use `POST` and have `orgSlug` in the JSON body. For more information, see [Request Conventions](/tidb-cloud-lake/guides/lake-api-overview.md#request-conventions).
- The token IP allowlist applies to all endpoints.
- Endpoints that are not in this section return HTTP 403.

These console functions are not open to API tokens in this release: audit log search and task flow changes. Billing and support tickets are managed in TiDB Cloud. For more information, see [Endpoints That API Tokens Cannot Call](/tidb-cloud-lake/guides/lake-api-overview.md#endpoints-that-api-tokens-cannot-call).
