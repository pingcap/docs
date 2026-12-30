---
title: TiDB MCP Server
summary: Manage your TiDB databases using natural language instructions with the TiDB MCP Server.
---

# TiDB MCP Server

TiDB MCP Server is an open-source tool that lets you interact with TiDB databases using natural language instructions.

## Understanding MCP and TiDB MCP Server

The [Model Context Protocol (MCP)](https://modelcontextprotocol.io/introduction) is a protocol that standardizes communication between LLMs and external tools.

MCP adopts a client-server architecture, allowing a host application to connect to multiple external servers:

- **Hosts**: AI-powered applications, such as Claude Desktop or IDEs like Cursor, that initiate connections to MCP servers.

- **Clients**: Components embedded within host applications that establish one-to-one connections with individual MCP servers.

- **Servers**: External services, such as the **TiDB MCP Server**, which provide tools, context, and prompts to clients for interacting with external systems.

The **TiDB MCP Server** is an MCP-compatible server that provides tools and context for MCP clients to interact with TiDB databases.

## Prerequisites

Before you begin, ensure you have the following:

- **An MCP-compatible client**: For example, [Cursor](/ai/integrations/tidb-mcp-cursor.md) or [Claude Desktop](/ai/integrations/tidb-mcp-claude-desktop.md).
- **Python (>=3.10) and uv**: Ensure Python (3.10 or later) and `uv` are installed. Follow the [installation guide](https://docs.astral.sh/uv/getting-started/installation/) to install `uv`.
- **A {{{ .starter }}} instance**: You can create a free {{{ .starter }}} instance on [TiDB Cloud](https://tidbcloud.com/free-trial).

## Supported MCP Clients

Refer to the following guides for detailed examples of using the TiDB MCP Server with specific MCP clients:

- [Cursor](/ai/integrations/tidb-mcp-cursor.md)
- [Claude Desktop](/ai/integrations/tidb-mcp-claude-desktop.md)

If the preceding list does not include your MCP client, follow the setup steps below.

## Setup steps

The TiDB MCP Server supports the following transports for MCP clients:

- Standard Input/Output (STDIO) transport (default)
- Server-Sent Events (SSE) transport
- Streamable HTTP transport, which is supported in `pytidb[mcp]` v0.0.15 and later

TiDB MCP Server uses STDIO by default, so you do not need to start a standalone server in advance.

For network transports, you can configure the listening interface and port with the following CLI options or environment variables:

- `--transport [stdio|sse|streamable-http]` or `TIDB_MCP_TRANSPORT`
- `--host` or `TIDB_MCP_HOST` to set the listening host. The default value is `127.0.0.1`.
- `--port` or `TIDB_MCP_PORT` to set the listening port. The default value is `8000`.

If you expose a network transport to remote clients, the current `tidb-mcp-server` CLI does not provide built-in authentication options. Use the default loopback binding when possible. For remote access, place the server behind an authenticating reverse proxy or other network access controls.

With the default loopback binding, the server validates the `Host` header and any `Origin` header. Configure your reverse proxy to send the loopback address and port in the upstream `Host` header (for example, `127.0.0.1:8000`). The server returns `421 Invalid Host header` if the `Host` omits the port or uses an external hostname. It returns `403 Invalid Origin header` if the `Origin` is outside the loopback allowlist.

For a non-loopback binding such as `0.0.0.0`, the CLI leaves these checks disabled. Any client that can connect directly to the listening port can run tools with the permissions of the configured TiDB user.

Choose the transport that matches your MCP client.

### STDIO mode

To set up the TiDB MCP Server in your MCP client using STDIO mode, take the following steps:

1. Refer to your MCP client documentation to learn how to configure your MCP server.

2. In the TiDB Cloud console, navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page, and then click the name of your target {{{ .starter }}} instance to go to its overview page.

3. Click **Connect** in the upper-right corner to get the connection parameters.

4. Configure the TiDB MCP Server with your connection parameters in the `mcpServers` section of your AI application’s configuration file.

      Example MCP configuration file:

      ```json
      {
        "mcpServers": {
          "TiDB": {
            "command": "uvx --from pytidb[mcp]==0.0.15 tidb-mcp-server",
            "env": {
              "TIDB_HOST": "localhost",
              "TIDB_PORT": "4000",
              "TIDB_USERNAME": "root",
              "TIDB_PASSWORD": "",
              "TIDB_DATABASE": "test"
            }
          }
        }
      }
      ```

### Server-Sent Events (SSE) mode

The MCP specification deprecates HTTP+SSE in favor of streamable HTTP. TiDB MCP Server still supports SSE, but for new remote deployments, use streamable HTTP when your MCP client supports it.

To set up the TiDB MCP Server in your MCP client using SSE mode, take the following steps:

1. Refer to your MCP client documentation to learn how to configure an MCP server.

2. In the TiDB Cloud console, navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page, and then click the name of your target {{{ .starter }}} instance to go to its overview page.

3. Click **Connect** in the upper-right corner to get the connection parameters.

4. In Bash or zsh, clear any existing `TIDB_DATABASE_URL` so the server uses the individual connection parameters. Replace `{host}` with the full hostname from the **Connect** dialog, `{prefix}` with your username prefix, and `test` with your database name. Enter your TiDB password when prompted.

    ```bash
    unset TIDB_DATABASE_URL
    export TIDB_HOST='{host}'
    export TIDB_PORT=4000
    export TIDB_USERNAME='{prefix}.root'
    export TIDB_DATABASE='test'
    printf 'TiDB password: '
    IFS= read -r -s TIDB_PASSWORD
    printf '\n'
    export TIDB_PASSWORD
    ```

5. In the same shell session, start the TiDB MCP Server with the `--transport sse` option:

    ```bash
    uvx --from "pytidb[mcp]==0.0.15" tidb-mcp-server --transport sse
    ```

6. Add the `TiDB` MCP server configuration to the `mcpServers` section of your AI application's configuration file.

    ```json
    {
      "mcpServers": {
        "TiDB": {
          "url": "http://localhost:8000/sse"
        }
      }
    }
    ```

### Streamable HTTP mode

To set up the TiDB MCP Server in your MCP client using streamable HTTP mode, take the following steps:

1. Ensure that you use `pytidb[mcp]` v0.0.15 or later.

2. In the TiDB Cloud console, navigate to the [**My TiDB**](https://tidbcloud.com/tidbs) page, and then click the name of your target {{{ .starter }}} instance to go to its overview page.

3. Click **Connect** in the upper-right corner to get the connection parameters.

4. In Bash or zsh, clear any existing `TIDB_DATABASE_URL` so the server uses the individual connection parameters. Replace `{host}` with the full hostname from the **Connect** dialog, `{prefix}` with your username prefix, and `test` with your database name. Enter your TiDB password when prompted.

    ```bash
    unset TIDB_DATABASE_URL
    export TIDB_HOST='{host}'
    export TIDB_PORT=4000
    export TIDB_USERNAME='{prefix}.root'
    export TIDB_DATABASE='test'
    printf 'TiDB password: '
    IFS= read -r -s TIDB_PASSWORD
    printf '\n'
    export TIDB_PASSWORD
    ```

5. In the same shell session, start the TiDB MCP Server with the `--transport streamable-http` option:

    ```bash
    uvx --from "pytidb[mcp]==0.0.15" tidb-mcp-server --transport streamable-http --host 127.0.0.1 --port 8000
    ```

    The default streamable HTTP endpoint is `http://127.0.0.1:8000/mcp`.

6. Add the `TiDB` MCP server configuration to the `mcpServers` section of your AI application's configuration file.

    ```json
    {
      "mcpServers": {
        "TiDB": {
          "url": "http://127.0.0.1:8000/mcp"
        }
      }
    }
    ```

## Supported actions (tools)

The TiDB MCP Server provides the following actions (tools) to MCP clients. You can use them to interact with your TiDB projects and databases in natural language instructions.

**Database Management**

- `show_databases` - Show all databases in the {{{ .starter }}} instance

    * `username`: Database username (string, optional)
    * `password`: Database password (string, optional)

- `switch_database` - Switch to a specific database

    * `db_name`: Database name to switch to (string, required)
    * `username`: Database username (string, optional)
    * `password`: Database password (string, optional)

    The CLI runs streamable HTTP in stateless mode. Each request uses a separate database connection, so a call to `switch_database` affects only that request. To access a table in another database, qualify the table name as `<db_name>.<table_name>` in your SQL statement. To change the default database for subsequent requests, set `TIDB_DATABASE` before starting the server as shown in the streamable HTTP setup.

- `show_tables` - Show all tables in the current database

**SQL query and execution**

- `db_query` - Execute read-only SQL queries

    * `sql_stmt`: SQL query statement (string, required)

- `db_execute` - Execute SQL statements (DML or DDL)

    * `sql_stmts`: A single SQL statement or an array of SQL statements (string or array, required)

**User Management**

- `db_create_user` - Create a new database user

    * `username`: Name for the new user (string, required)
    * `password`: Password for the new user (string, required)

- `db_remove_user` - Remove an existing database user

    * `username`: Name of the user to remove (string, required)
