---
title: API Example of Syncing a MySQL Table to TiDB Cloud Lake
summary: Step-by-step example — an agent syncs a MySQL table to TiDB Cloud Lake with one account API token, from testing the connection to checking the data.
---

# API Example of Syncing a MySQL Table to TiDB Cloud Lake

Read the [TiDB Cloud Lake API overview](/tidb-cloud-lake/guides/lake-api-overview.md) first for authentication, request conventions, and errors.

An agent can do these steps with one API token. Each step names the endpoint.

1. Check that the connection works. Call [Test a Data Source Connection](/tidb-cloud-lake/guides/lake-api-data-sources.md#test-a-data-source-connection) with `serviceId: 2` and `mysqlCredentials`.
2. Save the data source. Call [Create a Data Source](/tidb-cloud-lake/guides/lake-api-data-sources.md#create-a-data-source) with the same body. Keep the returned `id`.
3. Find the source tables. Call [List MySQL Tables](/tidb-cloud-lake/guides/lake-api-data-sources.md#list-mysql-tables). For several databases, call [Preview MySQL Table Rules](/tidb-cloud-lake/guides/lake-api-data-sources.md#preview-mysql-table-rules) instead.
4. Choose a warehouse. Call [List Warehouses](/tidb-cloud-lake/guides/lake-api-warehouses.md#list-warehouses).
5. Create the task. Call [Create a Task](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#create-a-task) with `mysqlTask.syncMode: 3`. Keep the returned `id`.
6. Start the task. Call [Operate Tasks](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#operate-tasks) with `operate: 1`.
7. Watch the progress. Call [Get a Task](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#get-a-task) and read [`taskStatus`](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#task-status) and [`lastRunData.mysqlLastRun`](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#last-run-data). For trends, call [Get Sync Metrics](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#get-sync-metrics) with `queryType: MySQLSync`.
8. If the run fails, call [List Task Runs](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#list-task-runs) and [Get Task Run Details](/tidb-cloud-lake/guides/lake-api-data-integration-tasks.md#get-task-run-details), and read `responseData.error`.
9. Check the data. Run `SELECT count(*) FROM raw_shop.orders` through the [Query API](/tidb-cloud-lake/guides/lake-api-query.md).

Steps 2, 5, and 6 change resources and can incur costs. Ask the user to confirm them before you call them.
