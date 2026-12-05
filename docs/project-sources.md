# Project sources

Prepared 2026-12-05. This project uses Apify's official MCP service and original task-specific guidance for Arjun's Actor collection.

- [Apify MCP server](https://docs.apify.com/mcp): tool selection, authorization, run status, and result retrieval.
- [Apify API integration](https://docs.apify.com/integrations/api): token creation, one-time token display, and CLI device authentication.
- [Official agent plugins](https://docs.apify.com/agents/plugins): client-specific integration choices.
- [Claude Code MCP](https://code.claude.com/docs/en/mcp): client setup.
- [Codex MCP](https://developers.openai.com/codex/mcp/): client setup.
- [Codex noninteractive mode](https://developers.openai.com/codex/noninteractive/): the `codex exec` path used by the real agent example.
- [Skills CLI](https://github.com/vercel-labs/skills): installation from public repositories.
- [Cursor/Grok Build MCP](https://docs.grok.com/build/agents-window/mcp): the current destination of Cursor's MCP guide, including `.cursor/mcp.json` and OAuth support.
- [VS Code MCP setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers) and [native Copilot configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration): December 2 guidance for the Copilot harness and its `mcpServers` format.
- [Claude remote connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp): plan availability, account-level setup, and organization access.
- [ChatGPT custom MCP requirements](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) and [current creation flow](https://developers.openai.com/api/docs/guides/custom-mcp-server): web/workspace conditions and Plugins setup without a separate Developer Mode prerequisite.
- [Apify pay-per-event](https://docs.apify.com/actors/monetize/pay-per-event): event-pricing terminology. The [dated fee snapshot](pricing-snapshot.json) uses the actual Actor rates returned by MCP on December 5.

The catalog's public listing state was read from Apify's public Actor API. Input-name hints came from the preparation snapshot; agents fetch current schemas before a new call. Example run records distinguish newly started direct MCP calls, the real Codex CLI workflow, and reused historical Account Origin/Replies datasets. Five existing public Tasks were checked through Apify's Task API and their public pages. The Email Lookup example uses a demonstration address and publishes a real no-match response. Client setup documentation, public Task checks, and observed Agent/Actor runs are identified separately.

The two complete workflow reports reuse the existing People Search and Retweeters/Quotes samples. A standard-library Python script generated their deliverables with no new Actor calls. No extra client UI execution is claimed by the expanded documentation.
