# Client guide verification record

Reviewed **December 5, 2026**. This record separates official-documentation checks, local command/configuration checks, and authenticated execution.

| Client | Checks completed | Execution still unverified |
| --- | --- | --- |
| Codex | Official MCP instructions; CLI `0.171.0-alpha.13.2` help for `mcp add --url` and `mcp login`; TOML parsing; existing successful three-profile Agent export | OAuth login and App UI. The completed CLI run used environment-based Bearer authentication. |
| Claude Code | Official MCP instructions; CLI `2.1.148` help for `--transport http` and `--scope project`; JSON parsing; project `.mcp.json` location and required `type` | Authenticated connection, OAuth, Actor call and export in Claude Code |
| Cursor / Grok Build | Official project `.cursor/mcp.json` format, environment interpolation, OAuth and surface-specific MCP controls; JSON parsing | Local editor/Agents Window authentication and execution |
| VS Code / Copilot | Official native `mcpServers` format and Copilot configuration locations; OAuth; JSON parsing; current-version requirement | Compatible current VS Code/Copilot session, authentication and execution |
| Claude Desktop | Official connector availability, one-connector Free-plan limit, organization roles, account-level remote setup and OAuth | Desktop UI sign-in, tool execution and file export |
| ChatGPT web | Official Plugins creation flow, workspace permissions, remote MCP/OAuth and absence of a separate Developer Mode prerequisite | Web UI creation, tool permissions, authenticated execution and file export |

## Review findings and corrections

- The four configuration templates parse: three JSON files and one TOML file. They intentionally use each client's own format.
- Claude Code's HTTP entry retains `"type": "http"`; Cursor's URL-only entry is not a Claude Code template.
- The VS Code guide applies to a current Copilot harness. An older installed VS Code was not used to claim runtime validation. Microsoft's [1.102 release notes](https://code.visualstudio.com/updates/v1_102) identify MCP general availability in July 2025; that historical milestone alone does not specify the version needed for today's native Copilot format.
- The Cursor/Grok Build guide now distinguishes editor settings from the current Agents Window's Customize entry.
- The client index explicitly labels the real Codex run as Bearer-authenticated. It does not establish that the separately documented OAuth login was tested.

No additional Actor runs, client installations, OAuth authorizations, or global configuration changes were made for this review.

## Official sources

- [Codex/local MCP configuration](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)
- [Claude Code MCP](https://code.claude.com/docs/en/mcp)
- [Cursor/Grok Build MCP](https://docs.grok.com/build/agents-window/mcp)
- [VS Code native Copilot MCP reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
- [Claude remote connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)
- [ChatGPT custom MCP requirements](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
- [ChatGPT current creation flow](https://developers.openai.com/api/docs/guides/custom-mcp-server)

[Client guide index](README.md) · [Actual Codex run and files](../../examples/agent-people-search/README.md)
