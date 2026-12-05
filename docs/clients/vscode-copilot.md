# Use X data with VS Code and GitHub Copilot

Checked **December 5, 2026** against Microsoft's December 2 documentation. This guide uses the **Copilot harness** and its native `mcpServers` configuration. You need a Copilot session with MCP enabled by your account and organization. [Official setup guide](https://code.visualstudio.com/docs/agent-customization/mcp-servers)

Use an up-to-date VS Code release that provides the Copilot harness described by that guide. Versions predating VS Code's MCP support cannot use this setup. If **Copilot Global** is unavailable, check the official guide's harness requirements before applying the file configuration below.

## Connect using the UI

1. With Copilot selected, run **Chat: Open Customizations**, open **MCP Servers**, and add an HTTP server.
2. Enter `https://mcp.apify.com/?tools=fetch-actor-details,call-actor` and name it `x-twitter-data`.
3. Choose **Global → Copilot Global**. Complete Apify OAuth when authentication is requested.
4. Use the [small first request](README.md#first-request-after-connecting) and inspect the returned tool results.

## Configuration file alternative

Merge [configs/vscode-copilot.json](../../configs/vscode-copilot.json) into the native Copilot user file, `~/.copilot/mcp-config.json`, or `$COPILOT_HOME/mcp-config.json` when configured:

```json
{
  "mcpServers": {
    "x-twitter-data": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=fetch-actor-details,call-actor",
      "tools": ["*"]
    }
  }
}
```

The current native format differs from the older editor-managed `.vscode/mcp.json` `servers` format. For workspace-root `.mcp.json`, remote sessions, and migration conditions, follow Microsoft's [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).

Use **Authenticate** in the session's server actions when offered. Native Copilot environment references use `${NAME}`, while the editor-managed format uses `${env:NAME}`; OAuth is the connection shown above.

An existing [official Apify plugin](https://docs.apify.com/agents/plugins) connection can be reused. The research Skill is optional; a copy-ready Actor prompt also works.

**Verification:** documentation and configuration format checked; no VS Code/Copilot session was run here. CSV creation requires the agent's file tools, or use Dataset export in Apify.
