# Use X data with Claude Code

This guide adds the official Apify remote MCP service under the name `x-twitter-data`. The Actors execute on Apify.

## Before connecting

Create or sign in to your Apify account using the [account and authorization guide](../apify-account-and-auth.md). This guide uses remote OAuth: complete the browser authorization when prompted, without manually creating or copying a token. Review the selected Actor's current pricing before the first run.

## Add the connection

Run in the project where you want to use the examples:

```bash
claude mcp add --transport http --scope project x-twitter-data "https://mcp.apify.com/?tools=fetch-actor-details,call-actor"
```

The command creates or updates the project's `.mcp.json`. The equivalent [JSON configuration](../../configs/claude-code.json) is provided for inspection. Keep `"type": "http"` when copying a remote-server entry into Claude Code. Use the MCP screen (`/mcp`) to complete Apify OAuth authentication and view the connection state. Follow any client prompts for project configuration.

If you already use the [official Apify plugin](https://github.com/apify/apify-claude-code-plugin), its existing connection can be used for the same example calls.

## Optional Skill

```bash
npx skills add arjun-go-go/x-twitter-actors-mcp --skill x-twitter-research
```

Choose Claude Code in the installer. Ask it to use `x-twitter-research` and a [worked example](../../examples/export-followers/README.md). If you prefer not to install a Skill, copy that example's prompt and input directly.

## First request

```text
Use arjun_code/x-twitter-followers-followings-scraper.
Read its current schema and pricing, then use this input:
{"screenNames":["OpenAI"],"relationshipType":"followers","maxItemsPerUser":10}
Read the completed run's dataset. Return username, bio, follower count,
Blue verification, and profile URL, together with the run ID.
```

Actor usage is paid according to its current page. See [pricing and result handling](../getting-started.md).

## Evidence and current client behavior

Rechecked **December 5, 2026** against [Claude Code's official MCP guide](https://code.claude.com/docs/en/mcp) and the installed Claude Code `2.1.148` CLI help. The CLI exposes the documented `--transport http` and `--scope project` options; the JSON template parses correctly. No connection was added during this review.

The small Actor examples were executed through the remote MCP JSON-RPC interface. An authenticated Claude Code MCP session and its OAuth flow were not exercised. Consult the official guide for client-version-specific UI changes.
