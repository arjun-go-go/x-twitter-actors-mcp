# FAQ: connecting, costs, and getting your data

## What is the difference between MCP and the Skill?

MCP provides the live tool connection to Apify. The `x-twitter-research` Skill is a set of task instructions and Actor references that helps a compatible coding agent choose and use those tools. You can use the explicit Actor prompts without the Skill. Installing the Skill does not authorize Apify or create a web-app connector.

## Which client should I use?

Choose from the [client guides](clients/README.md). A real Codex CLI workflow is recorded. The other guides identify their documentation checks and applicable account conditions separately. File creation depends on your client's available tools; Dataset export also works in Apify Console.

## Do I need an Apify account, Token, or X login?

These examples run under your Apify account. Remote OAuth lets you sign in through the browser; Token-based integrations use your own credential settings. See [registration and authorization](apify-account-and-auth.md). The examples do not require you to provide X login cookies, an X API key, or proxy credentials.

## Is it free?

The repository and research Skill are open source. Actor runs follow the selected Actor's current pricing, and your AI client has its own usage rules. An Apify **FREE** price tier is a subscription tier, not a promise that the Actor has no fees. See the [dated cost examples](pricing.md) and the Actor's Pricing tab.

## Does a $0.02 cap mean the run costs $0.02?

No. It is the selected maximum charge, not a quote. Actual event counts and current rates determine the Actor charge. Put `maxTotalChargeUsd` and `timeout` in MCP `callOptions`; put search inputs and result limits in the Actor's `input`.

## The run succeeded but returned no matching data. What should I show?

Report the actual row's `status` and `message`. A `SUCCEEDED` Run can contain a business outcome such as `not_found`. Do not fabricate a profile or describe a completed no-match lookup as a runtime failure. The [Email Lookup example](../examples/email-lookup/README.md) records this exact case.

Charges for status outcomes differ by Actor. Email Lookup has a no-match event; Account Origin can charge a completed not-found lookup; a Replies diagnostic row is not a saved-reply event. Read the relevant pricing instead of assuming all status rows are free.

## How do I get data after starting a run?

Keep the `runId` returned by `call-actor`. If still active, call `get-actor-run` for that same ID. Get its default Dataset ID, then call `get-dataset-items` with a suitable `limit` and `offset`. The MCP response can expose it as `storages.datasets.default.id`; the Run API uses `defaultDatasetId`.

## How do I export CSV or keep nested objects?

Ask your agent to write selected fields as CSV after reading the Dataset. For nested JSON, request top-level objects such as `author` and `metrics` with `flatten: false`. Dot-path columns are convenient for CSV. The [Replies example](../examples/collect-replies/README.md) includes both formats.

## Should I start another run to sort or summarize the results?

Reuse the same Dataset for formatting, deduplication, and analysis. Collect again when you need fresh data or different collection inputs. The [complete workflows](../workflows/README.md) demonstrate reuse without new collection calls.

## Why is the result smaller than X's displayed total?

The result limit, accessible data, privacy/deletion restrictions, and the Actor's returned status all matter. Preserve empty or partial messages. A displayed total is not a guarantee that every record is available for export.

## How can I get help?

Share the client, Actor name, input with personal values removed, and Run ID in [GitHub Issues](https://github.com/arjun-go-go/x-twitter-actors-mcp/issues). For a particular Actor's execution or billing, use its Apify Issues tab. Keep credentials in your client connection settings.

[Getting started](getting-started.md) · [Actor catalog](../catalog/README.md) · [Official MCP tools](https://docs.apify.com/mcp#available-tools)
