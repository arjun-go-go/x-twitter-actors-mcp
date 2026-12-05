# Connect your agent to X data

You need an Apify account and an MCP-compatible client. Node.js/npm is needed only if you use the optional `npx skills` installer; the remote MCP connection itself runs on Apify.

## Create an account and choose authorization

New to Apify? Follow the [account and authorization guide](apify-account-and-auth.md) ([中文](apify-account-and-auth.zh-CN.md)) to register, sign in, and choose OAuth, Token, or CLI authentication. The remote MCP path below uses browser OAuth; it does not require manually copying a Token.

## Choose your first task

Start with [10 follower profiles](../examples/export-followers/README.md), [5 people-search results](../examples/find-creators/README.md), or [a small engagement export](../examples/collect-post-engagement/README.md). The [catalog](../catalog/README.md) explains the other tasks.

Several examples link to existing public Tasks with editable inputs. You can also try [Account Origin](../examples/check-account-origin/README.md), [an email lookup outcome](../examples/email-lookup/README.md), or [replies with conversation context](../examples/collect-replies/README.md). For the complete agent path, see [Codex choosing an Actor and exporting 3 profiles](../examples/agent-people-search/README.md), with its actual prompt, MCP calls, and output files.

## Connect and authorize

Choose a [client guide](clients/README.md): Codex, Claude Code, Cursor/Grok Build, VS Code/Copilot, Claude Desktop, or ChatGPT web. Each guide states its setup and access conditions. For another MCP client, use [Apify's configurator](https://mcp.apify.com/).

```text
https://mcp.apify.com/?tools=fetch-actor-details,call-actor
```

The connection uses Streamable HTTP. Complete the Apify OAuth sign-in in your client. If you already installed the official Apify plugin, reuse its connection when it exposes `fetch-actor-details`, `call-actor`, and the run/result tools.

For integrations that use a token, follow [token creation and configuration](apify-account-and-auth.md#3-create-a-token-when-your-integration-needs-one). CLI users can use the [browser login](apify-account-and-auth.md#optional-sign-in-with-apify-cli).

## Optional: add the research Skill

```bash
npx skills add arjun-go-go/x-twitter-actors-mcp --skill x-twitter-research
```

Select the intended agent in the installer. Its [Skill entry point](../skills/x-twitter-research/SKILL.md) links to self-contained references for the whole collection.

## Understand the complete call

1. `fetch-actor-details`: read the current input schema, output schema, and pricing.
2. `call-actor`: pass the Actor name and its input. This starts a run under your Apify account.
3. `get-actor-run`: use the returned run ID if the run is still active.
4. `get-dataset-items`: use that run's default dataset ID to read the records.

The selected MCP tools were observed to include `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, and `abort-actor-run` automatically. Tool availability may change; the client's current tool list is authoritative.

For a completed `call-actor` response, the dataset ID can be under `storages.datasets.default.id`. An Actor run response can instead use `defaultDatasetId`. The worked examples show the structure returned during this release.

The examples' `maxTotalChargeUsd` is a selected pay-per-event run limit, not a quoted price and not a substitute for an Actor's own result limit. Pricing can include a start event. Set run options under `callOptions`, and collection limits in the Actor's `input`.

## Read the result correctly

A `SUCCEEDED` run can contain business-status rows. Check their `status` and `message` rather than assuming every row is a matching profile or post. Read partial and empty results as the Actor reports them. Reuse the same dataset for further formatting or analysis.

These guides describe batch runs. A Server Actor's HTTP interface can use different parameters, so use the documented batch path for these example JSON inputs.

## Turn the data into a deliverable

Follow the [creator/account research workflow](../workflows/creator-research/README.md) or [post propagation workflow](../workflows/campaign-propagation/README.md). Completed CSV/report files and a local sample builder are included; rebuilding the checked-in samples starts no Actor runs.

For connection questions, result statuses, and expected charges, see the [FAQ](faq.md) and [dated cost calculations](pricing.md).

## Sources

- [Apify MCP connection and tool selection](https://docs.apify.com/mcp)
- [Official agent plugins](https://docs.apify.com/agents/plugins)
- [Recorded example runs](example-runs.md)
