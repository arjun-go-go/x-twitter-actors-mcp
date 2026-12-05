# Use X data with ChatGPT web

Checked **December 5, 2026**. OpenAI's current workspace guide documents custom MCP connections for **Business and Enterprise/Edu on the web**. Business creation requires an admin/owner; Enterprise/Edu can grant creation rights through roles. Other accounts must check their actual custom-MCP availability. [Official requirements](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)

## Add the connection

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins).
2. Select **+ → Add custom MCP server** and enter a name.
3. Under **Connection**, use:

```text
https://mcp.apify.com/?tools=fetch-actor-details,call-actor
```

4. Configure OAuth and complete Apify sign-in. Review the connection prompt, create the plugin, and inspect its discovered tools.
5. In a conversation, select the installed plugin with `@` and use the [small first request](README.md#first-request-after-connecting).

The current Plugins flow does **not** require enabling Developer Mode first. Workspace publishing is a separate admin action. If your account shows a different interface, use OpenAI's [current connection guide](https://developers.openai.com/api/docs/guides/custom-mcp-server).

## Read and export

Ask ChatGPT to use `call-actor`, read that same run's Dataset, and retain business-status messages. If the conversation has file-generation tools, request a CSV download; otherwise use CSV text or export from Apify's Run Output.

The `npx skills add` command installs files for supported coding agents. It does not create a ChatGPT plugin. Use the explicit Actor prompts in this repository after connecting MCP.

**Verification:** official instructions and workspace conditions checked; no ChatGPT web UI flow was exercised here. Do not infer support for every account or the desktop app from this web guide.
