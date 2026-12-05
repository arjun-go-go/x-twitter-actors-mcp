# Project sources

Prepared 2026-12-05. This project uses Apify's official MCP service and original task-specific guidance for Arjun's Actor collection.

- [Apify MCP server](https://docs.apify.com/mcp): tool selection, authorization, run status, and result retrieval.
- [Apify API integration](https://docs.apify.com/integrations/api): token creation, one-time token display, and CLI device authentication.
- [Official agent plugins](https://docs.apify.com/agents/plugins): client-specific integration choices.
- [Claude Code MCP](https://code.claude.com/docs/en/mcp): client setup.
- [Codex MCP](https://developers.openai.com/codex/mcp/): client setup.
- [Codex noninteractive mode](https://developers.openai.com/codex/noninteractive/): the `codex exec` path used by the real agent example.
- [Skills CLI](https://github.com/vercel-labs/skills): installation from public repositories.

The catalog's public listing state was read from Apify's public Actor API. Input-name hints came from the preparation snapshot; agents fetch current schemas before a new call. Example run records distinguish newly started direct MCP calls, the real Codex CLI workflow, and reused historical Account Origin/Replies datasets. Five existing public Tasks were checked through Apify's Task API and their public pages. The Email Lookup example uses a demonstration address and publishes a real no-match response. Client setup documentation, public Task checks, and observed Agent/Actor runs are identified separately.
