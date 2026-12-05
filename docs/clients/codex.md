# Use X data with Codex

Use the official Apify MCP service with Codex App or CLI. Reuse the [official Apify plugin](https://github.com/apify/apify-codex-plugin) if it already provides the example's tools.

## Before connecting

Create or sign in to your Apify account using the [account and authorization guide](../apify-account-and-auth.md). The connection below uses OAuth and browser authorization. Manual Token creation is an alternative for integrations that require it. Review the chosen Actor's current pricing before running.

## Codex CLI connection

```bash
codex mcp add x-twitter-data --url "https://mcp.apify.com/?tools=fetch-actor-details,call-actor"
codex mcp login x-twitter-data
```

Complete the Apify OAuth login in the browser. The equivalent [TOML entry](../../configs/codex.toml) can be merged into your own Codex MCP configuration; keep other entries intact. Connection configuration is local to your client, not part of the Actor input.

## Codex App

Follow the App's current MCP connection settings or the [official Apify plugin installation instructions](https://github.com/apify/apify-codex-plugin). Use the same server URL above and complete the Apify sign-in. CLI and App setup can differ by version; refer to [OpenAI's current MCP guide](https://developers.openai.com/codex/mcp/).

## Optional Skill

```bash
npx skills add arjun-go-go/x-twitter-actors-mcp --skill x-twitter-research
```

Choose Codex in the installer, then explicitly ask for `x-twitter-research` for the first example. Installed Skills and an MCP connection are separate pieces: the Skill chooses a task and the connection runs the tools.

## First request

```text
Use the x-twitter-research skill to find up to 5 accounts for "AI researcher"
with arjun_code/x-twitter-people-search-scraper.
Read the Actor's schema and pricing, run the small query, read its dataset,
and return usernames, bios, follower counts, and profile URLs.
Include the actual run ID and preserve any status messages.
```

The [exact JSON input](../../examples/find-creators/input.json) and [recorded example](../../examples/find-creators/README.md) are available. Actor usage is paid according to the current Actor page.

## Evidence

Rechecked **December 5, 2026**: the installed CLI accepts the documented `mcp add --url` and `mcp login` commands, and the linked TOML configuration parses correctly. This verifies command/configuration shape, separately from OAuth sign-in.

The [real Codex example](../../examples/agent-people-search/README.md) was completed on December 5, 2026 using Codex CLI `0.171.0-alpha.13.2` and `codex exec`. The agent read the installed Skill, selected People Search, inspected its schema and pricing, started one Actor run, read its dataset, and wrote CSV/JSON files. All 3 exported rows match the observed dataset response.

That run used a Bearer token supplied through an environment variable and a per-run MCP configuration. It verifies the noninteractive CLI path. Codex App UI and the OAuth sign-in flow above were not exercised by this run; those setup instructions follow the official documentation. The earlier three examples used a direct JSON-RPC client and are recorded separately.
