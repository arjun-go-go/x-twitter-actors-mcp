# Use X data with Claude Desktop

This guide uses a **remote connector** configured through your Claude account. Checked **December 5, 2026**. The current official guide includes Free and paid plans; Free is limited to one custom connector. Team/Enterprise members need the connector added through their organization's authorized owner or role. [Availability and setup](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)

## Connect

1. In **Customize → Connectors**, choose **+ Add → Add custom connector** where available. For an organization, use the connector your owner has added.
2. Enter this server URL:

```text
https://mcp.apify.com/?tools=fetch-actor-details,call-actor
```

3. Continue with the detected OAuth sign-in and authorize your Apify account.
4. Enable the connector in the conversation and use the [small first request](README.md#first-request-after-connecting).

The remote connection is brokered through your Claude account. Local Desktop extensions and `claude_desktop_config.json` are a different setup. This guide requires no local Node bridge. [Apify remote connection](https://docs.apify.com/mcp#connect-and-authorize)

## Ask for the result

Use an explicit Actor name from the [catalog](../../catalog/README.md) or copy an example prompt. Ask Claude to read the Dataset and include the actual run ID. Installing this repository's Skill with a terminal command does not add a remote connector to your Claude account.

Ask for CSV if file creation is available in your conversation. Otherwise, return the selected rows as a table or CSV text and download the Dataset from Apify's Run Output.

**Verification:** official setup and access conditions checked; the Claude Desktop UI was not exercised here. See the [real Codex workflow](../../examples/agent-people-search/README.md) for recorded Actor execution and export evidence.
