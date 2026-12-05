# Choose your agent client

Use one Apify connection and a small example first. Actor runs use your own Apify account. The optional research Skill helps coding agents choose among the 24 Actors; it is separate from the connection.

| Client | Connection covered | Evidence in this repository |
| --- | --- | --- |
| [Codex](codex.md) | Remote MCP; App/CLI setup | **Real CLI workflow completed with Bearer authentication**, including CSV export; OAuth/App UI not exercised |
| [Claude Code](claude-code.md) | Remote MCP with browser sign-in | Official instructions and installed CLI options checked; live MCP session not exercised |
| [Cursor / Grok Build](cursor.md) | Project MCP configuration and OAuth | Official instructions checked; client session not exercised |
| [VS Code / GitHub Copilot](vscode-copilot.md) | Current VS Code with native Copilot MCP configuration and OAuth | Official instructions checked; requires a compatible current version; session not exercised |
| [Claude Desktop](claude-desktop.md) | Account-level remote connector | Official instructions and plan conditions checked; UI not exercised |
| [ChatGPT web](chatgpt.md) | Custom MCP plugin, subject to account/workspace permissions | Official instructions and workspace conditions checked; UI not exercised |

Checked **December 5, 2026**. Cursor's former documentation now redirects to Grok Build. Microsoft's December 2 guidance uses native Copilot configuration. ChatGPT's current Plugins flow does not require enabling Developer Mode first. Each guide links to the applicable official source.

The [client verification record](verification.md) lists the checks performed, installed CLI versions, corrected setup conditions, and the parts that still require a signed-in client test. Documentation review and configuration parsing do not establish an authenticated end-to-end result for every client.

## First request after connecting

```text
Use arjun_code/x-twitter-people-search-scraper to find up to 3 accounts
for "AI researcher". First read its current input/output schema and pricing.
Start at most one run with timeout 180 and maxTotalChargeUsd 0.02.
Read that run's dataset and return usernames, bios, follower counts,
profile URLs, and the run ID. Preserve any status messages.
```

The [real Codex example](../../examples/agent-people-search/README.md) documents the observed end-to-end path. A client guide checked against documentation is not a claim that the client was run here.

[Account and authorization](../apify-account-and-auth.md) · [FAQ](../faq.md) · [Dated cost examples](../pricing.md) · [Complete workflows](../../workflows/README.md)
