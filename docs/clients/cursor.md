# Use X data with Cursor / Grok Build

Checked **December 5, 2026**. Cursor's MCP documentation now redirects to Grok Build; the documented project configuration remains `.cursor/mcp.json`. This guide covers the local editor. Hosted cloud agents have separate connection settings. [Official MCP guide](https://docs.grok.com/build/agents-window/mcp)

## Connect

1. [Sign in to Apify](../apify-account-and-auth.md).
2. Merge [configs/cursor.json](../../configs/cursor.json) into `.cursor/mcp.json` in your project:

```json
{
  "mcpServers": {
    "x-twitter-data": {
      "url": "https://mcp.apify.com/?tools=fetch-actor-details,call-actor"
    }
  }
}
```

3. Open the MCP controls for your surface: **Tools & MCPs** in the editor settings, or **Customize** in the current Agents Window. Connect the server and complete the Apify browser sign-in. Reuse an existing official Apify plugin connection if it already exposes the required tools. [Apify connection options](https://docs.apify.com/mcp#connect-and-authorize) · [Official plugin/editor instructions](https://docs.apify.com/agents/plugins)
4. In agent chat, use the [small first request](README.md#first-request-after-connecting). Inspect the actual tool calls and returned run/dataset IDs.

For token-based setups, the documented header interpolation is `Bearer ${env:APIFY_TOKEN}` with the variable available to the editor process. OAuth avoids copying a token into the configuration.

## Optional research Skill

```bash
npx skills add arjun-go-go/x-twitter-actors-mcp --skill x-twitter-research
```

Choose the matching client in the installer, or copy an [example prompt](../../examples/find-creators/prompt.md) without installing the Skill. Ask the agent to read the completed Dataset and write the requested CSV in your workspace.

**Verification:** configuration and instructions were checked against official documentation. No Cursor/Grok Build session was run here. See the separate [real Codex CLI record](../../examples/agent-people-search/README.md).
