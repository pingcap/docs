---
title: TiDB Cloud Lake Query API
summary: Run SQL on TiDB Cloud Lake with an account API token — submit a query, read the result pages, and release or cancel the query.
---

# TiDB Cloud Lake Query API

Read the [TiDB Cloud Lake API overview](/tidb-cloud-lake/guides/lake-api-overview.md) first for authentication, request conventions, and errors.

These endpoints run SQL. They already accept API tokens. They use the `X-LAKE-ORG` and `X-LAKE-WAREHOUSE` headers.

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/v1/query` | Run SQL. |
| `GET` | `/v1/query/{queryId}` | Get the query status. |
| `GET` | `/v1/query/{queryId}/page/{pageNum}` | Get one result page. |
| `GET` | `/v1/query/{queryId}/final` | Release the result. |
| `POST` | `/v1/query/{queryId}/kill` | Cancel the query. |

A warehouse can have more than one cluster, and a query runs on one of them. Each Query API response has an `X-Lake-Route-Hint` header that names that cluster. Send its value from the latest response in the `X-LAKE-ROUTE-HINT` request header on every later request for the same query: status, pages, final, and kill. Without it, the request can reach another cluster and fail with `Query ID ... not found`.

```bash
# Start a query. The first request has no route hint.
curl -s -X POST "https://lake.tidbcloud.com/v1/query" \
  -H "X-LAKE-TOKEN: <api-token>" \
  -H "X-LAKE-ORG: <organization-id>" \
  -H "X-LAKE-WAREHOUSE: <warehouse-name>" \
  -H "Content-Type: application/json" \
  -d '{"sql":"SELECT 1"}'

# Fetch a later page with the route hint of the latest response.
curl -s "https://lake.tidbcloud.com/v1/query/<query-id>/page/1" \
  -H "X-LAKE-TOKEN: <api-token>" \
  -H "X-LAKE-ORG: <organization-id>" \
  -H "X-LAKE-WAREHOUSE: <warehouse-name>" \
  -H "X-LAKE-ROUTE-HINT: <route-hint>"
```

> **Note:**
>
> If shell quoting causes a semicolon or quotation mark to be lost from the SQL in your request, send the JSON through standard input instead. In Bash or Zsh, use `curl --data-binary @-` with a quoted here-document (`<<'EOF'`). The shell passes the body without expanding it.
>
> ```bash
> curl -s -X POST "https://lake.tidbcloud.com/v1/query" \
>   -H "X-LAKE-TOKEN: <api-token>" \
>   -H "X-LAKE-ORG: <organization-id>" \
>   -H "X-LAKE-WAREHOUSE: <warehouse-name>" \
>   -H "Content-Type: application/json" \
>   --data-binary @- <<'EOF'
> {"sql":"SELECT 'fff';"}
> EOF
> ```

## Request Body

`POST /v1/query` accepts the fields below. The server does not forward other fields, such as `stage_attachment` and `string_fields`. The response is a JSON object. The main fields are `id` (the query ID), `state` (for example `Running`, `Succeeded`, or `Failed`), `schema`, `data` (the rows of the current page), `error`, `next_uri` (the next page; empty when there are no more pages), `final_uri`, `kill_uri`, and `session`.

| Field | Type | Required | Description |
|---|---|---|---|
| `sql` | string | Yes | The SQL statement. |
| `session` | object | No | The session state that the query runs in. See the table below. |
| `pagination` | object | No | Result paging. See the table below. |
| `params` | JSON | No | Values for the placeholders in `sql`. The warehouse checks them. The server does not log them. |
| `query_id` | string | No | A query ID that you choose, at most 1,024 characters. You know the ID before the first response arrives. |

`session` fields:

| Field | Type | Description |
|---|---|---|
| `database` | string | Current database. Default: `default`. |
| `role` | string | Role that runs the query. Default: the default role of your account. |
| `settings` | object | Session settings. Each value is a string, for example `{"max_threads":"4"}`. |

Each response has a `session` object with the state after the query, for example after `USE` or `SET`. To run the next query in the same state, send that object back unchanged in the next request.

`pagination` fields:

| Field | Type | Description |
|---|---|---|
| `wait_time_secs` | integer | Seconds that a request waits for the next page. The server changes a value below 1 to 1, and a value above 30 to 30. |
| `max_rows_per_page` | integer | Rows per page, at least 1. A page is also limited to about 4 MiB. |
| `max_rows_in_buffer` | integer | Rows that the warehouse keeps ready for the client. |

Request example:

```json
{
  "sql": "SELECT count(*) FROM orders",
  "session": { "database": "sales", "role": "analyst", "settings": { "max_threads": "4" } },
  "pagination": { "wait_time_secs": 10, "max_rows_per_page": 1000 }
}
```
