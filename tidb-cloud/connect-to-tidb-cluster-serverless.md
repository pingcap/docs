---
title: Connect to Your {{{ .starter }}} or Essential Instance
summary: Learn how to connect to your {{{ .starter }}} or {{{ .essential }}} instance via different methods.
---

# Connect to Your {{{ .starter }}} or Essential Instance

This document describes how to connect to your {{{ .starter }}} or {{{ .essential }}} instance.

> **Tip:**
>
> - To learn how to connect to a TiDB Cloud Dedicated cluster, see [Connect to Your TiDB Cloud Dedicated Cluster](/tidb-cloud/connect-to-tidb-cluster.md).
> - This document focuses on the network connection methods for {{{ .starter }}} and {{{ .essential }}}. To connect to TiDB via a specific tool, driver, or ORM, see [Connect to TiDB](/develop/dev-guide-connect-to-tidb.md).

## Network connection methods

After your {{{ .starter }}} or {{{ .essential }}} instance is created on TiDB Cloud, you can connect to it via one of the following methods:

- Direct connections

  Direct connections mean the MySQL native connection system over TCP. You can connect to your {{{ .starter }}} or Essential instance using any tool that supports MySQL connection, such as [MySQL client](https://dev.mysql.com/doc/refman/8.0/en/mysql.html).

- [Data Service (PREVIEW)](/tidb-cloud/data-service-overview.md)

  TiDB Cloud provides a Data Service feature that enables you to connect to your {{{ .starter }}} instance hosted on AWS via an HTTPS request using a custom API endpoint. Unlike direct connections, Data Service accesses your {{{ .starter }}} or Essential instance data via a RESTful API rather than raw SQL.

  > **Note:**
  >
  > Starting from January 5, 2027, creating new data services is no longer supported. Data Service will be discontinued on March 31, 2027.

- [Serverless Driver (PREVIEW)](/develop/serverless-driver.md)

  TiDB Cloud provides a serverless driver for JavaScript, which allows you to connect to your {{{ .starter }}} or {{{ .essential }}} instance in edge environments with the same experience as direct connections.

In the preceding connection methods, you can choose your desired one based on your needs:

| Connection method  | User interface     | Scenario                                                                                                                                                       |
|--------------------|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Direct connections | SQL/ORM            | Long-running environment, such as Java, Node.js, and Python.                                                                                                   |
| Data Service       | RESTful API        | All browser and application interactions.                                                                                                                      |
| Serverless Driver  | SQL/ORM            | Serverless and edge environments such as [Vercel Edge Functions](https://vercel.com/docs/functions/edge-functions) and [Cloudflare Workers](https://workers.cloudflare.com/). |

## Network

There are two network connection types for {{{ .starter }}} and {{{ .essential }}}:

- [Private endpoint](/tidb-cloud/set-up-private-endpoint-connections-serverless.md) (recommended)

    Private endpoint connection provides a private endpoint to allow SQL clients in your VPC to securely access services over AWS PrivateLink, which provides highly secure and one-way access to database services with simplified network management.

- [Public endpoint](/tidb-cloud/connect-via-standard-connection-serverless.md)

  The standard connection exposes a public endpoint, so you can connect to your {{{ .starter }}} or Essential instance via a SQL client from your laptop.

  {{{ .starter }}} and {{{ .essential }}} require [TLS connections](/tidb-cloud/secure-connections-to-serverless-clusters.md), which ensures the security of data transmission from your applications to {{{ .starter }}} or Essential instances.

The following table shows the network you can use in different connection methods:

| Connection method          | Network                      | Description                                                                                                       |
|----------------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Direct connections         | Public or private endpoint   | Direct connections can be made via both public and private endpoints.                                             |
| Data Service (PREVIEW)        | /                            | You do not need to specify the network type when accessing {{{ .starter }}} hosted on AWS via Data Service (PREVIEW). |
| Serverless Driver (PREVIEW)   | Public endpoint              | Serverless Driver only supports connections via public endpoint.                                                  |

## What's next

After you have successfully connected to your {{{ .starter }}} or Essential instance, you can [explore SQL statements with TiDB](/basic-sql-operations.md).
