---
title: Connect to TiDB Cloud Lake
summary: TiDB Cloud Lake supports multiple connection methods to suit different use cases.
---

# Connect to TiDB Cloud Lake

{{{ .lake }}} supports multiple connection methods to suit different use cases.

## Quick Selection

| I want to... | Recommended |
|-------------|-------------|
| Run SQL queries interactively | **LakeSQL** (CLI) |
| Build an application | Language-specific **Driver** |
| Create dashboards & reports | **BI/Visualization Tools** |

## Connection Strings

| Deployment | Format |
|------------|--------|
| **{{{ .lake }}}** | `lake://<user>:<pass>@<tenant>.gw.<region>.default.tidbcloud.com:443/<db>?warehouse=<name>` |

> **Tip:**
>
> **{{{ .lake }}}**: Log in → Click **Connect** → Copy the generated DSN

## SQL Clients

| Tool | Type | Best For |
|------|------|----------|
| [LakeSQL](/tidb-cloud-lake/guides/connect-using-lakesql.md) | CLI | Developers, Scripting, Automation |

## Drivers

| Language | Guide | Use Case |
|----------|-------|----------|
| Go | [Golang Driver](/tidb-cloud-lake/guides/connect-using-golang.md) | Backend services, microservices |
| Python | [Python Connector](/tidb-cloud-lake/guides/connect-using-python.md) | Data science, analytics, ML |
| Node.js | [Node.js Driver](/tidb-cloud-lake/guides/connect-using-node-js.md) | Web applications |
| Java | [JDBC Driver](/tidb-cloud-lake/guides/connect-using-java.md) | Enterprise applications |
| Rust | [Rust Driver](/tidb-cloud-lake/guides/connect-using-rust.md) | System programming |

## AI Tools

| Guide | Use Case |
|-------|----------|
| [External AI Functions](/tidb-cloud-lake/guides/external-ai-functions.md) | Call custom AI models from SQL |
| [MCP Client Integration](/tidb-cloud-lake/guides/mcp-client-integration.md) | Connect MCP-compatible AI tools to TiDB Cloud Lake |
| [MCP Server](/tidb-cloud-lake/guides/mcp-server.md) | Install and configure the TiDB Cloud Lake MCP server |

## Visualization Tools

| Tool | Type |
|------|------|
| [Tableau](/tidb-cloud-lake/guides/tableau.md) | Business Intelligence |
| [Deepnote](/tidb-cloud-lake/guides/deepnote.md) | Collaborative Notebooks |

## Network Access

| Guide | Use Case |
|-------|----------|
| [Connect with AWS PrivateLink](/tidb-cloud-lake/guides/connect-with-aws-privatelink.md) | Connect privately from an AWS VPC |
| [Connect with Alibaba Cloud PrivateLink](/tidb-cloud-lake/guides/connect-with-alibaba-cloud-privatelink.md) | Connect privately from an Alibaba Cloud VPC |

## API

| Guide | Use Case |
|-------|----------|
| [TiDB Cloud Lake API Overview](/tidb-cloud-lake/guides/lake-api-overview.md) | Authenticate with an account API token and make API requests |
| [Query API](/tidb-cloud-lake/guides/lake-api-query.md) | Run SQL, fetch result pages, and release or cancel queries |
| [Query Results](/tidb-cloud-lake/guides/lake-api-query-results.md) | Read cached results or download them as CSV or Excel |
| [Query History](/tidb-cloud-lake/guides/lake-api-query-history.md) | Search query history and inspect query details and profiles |
| [Warehouses](/tidb-cloud-lake/guides/lake-api-warehouses.md) | List warehouses and inspect their status and run history |
| [Organizations and Metrics](/tidb-cloud-lake/guides/lake-api-organization-and-metrics.md) | Read tenant information and monitoring metrics |
| [Catalog](/tidb-cloud-lake/guides/lake-api-catalog.md) | Read metadata for databases, tables, columns, and streams |
| [SQL Tasks](/tidb-cloud-lake/guides/lake-api-sql-tasks.md) | Inspect SQL tasks and their runs |
| [Account](/tidb-cloud-lake/guides/lake-api-account.md) | Identify the account that owns an API token and list its organizations |
| [Organization](/tidb-cloud-lake/guides/lake-api-organization.md) | Read an organization's profile and list its members |
| [Task Flows](/tidb-cloud-lake/guides/lake-api-task-flows.md) | Inspect task flow dependencies and run history |
| [Data Sources](/tidb-cloud-lake/guides/lake-api-data-sources.md) | Manage data sources and test connections |
| [Integration Tasks](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md) | Manage data integration tasks and monitor their runs |
| [Example: Sync MySQL](/tidb-cloud-lake/guides/lake-api-example-mysql-sync.md) | Sync a MySQL table to TiDB Cloud Lake |
| [Changelog](/tidb-cloud-lake/guides/lake-api-changelog.md) | Review API changes |
