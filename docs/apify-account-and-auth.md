# Create an Apify account and authorize your agent

[中文说明](apify-account-and-auth.zh-CN.md) · [Choose an example](../README.md#choose-a-task)

Use your own Apify account to run these Actors. For this project's remote MCP quick start, sign in through the browser with OAuth; copying an API token is optional.

## Choose your connection method

| How you will use the Actors | What to do | Copy a token? |
| --- | --- | --- |
| Apify Console in a browser | Create an account and sign in | No |
| Remote MCP with OAuth | Connect the server in your agent, then finish the Apify browser sign-in | No |
| Apify CLI | Run `apify login` and complete the browser sign-in | No; the CLI manages its device token |
| REST API, SDK, local stdio MCP, or a client using Bearer authentication | Create a token and configure it in that integration | Yes |

## 1. Create your account

1. Open [Apify registration](https://console.apify.com/sign-up) and follow the available sign-up method.
2. Sign in to [Apify Console](https://console.apify.com/). Existing users can use their current account.
3. Open the chosen [Actor or worked example](../README.md#choose-a-task) and review its current pricing.

The guide and Skill are open source. Actor usage is billed under the selected Actor's rules and your Apify account. Start with a small input, such as the 10-profile Followers example.

## 2. Authorize remote MCP with OAuth

This is the recommended route for the project's agent examples.

1. Choose your [client's connection guide](clients/README.md). Guides cover Codex, Claude Code, Cursor/Grok Build, VS Code/Copilot, Claude Desktop, and ChatGPT web, with access conditions. For another client, use [Apify's client configurator](https://mcp.apify.com/).
2. Connect this server:

   ```text
   https://mcp.apify.com/?tools=fetch-actor-details,call-actor
   ```

3. When the client opens an Apify browser page, sign in to your account and complete the authorization prompt.
4. Return to your agent and check its MCP connection status. Continue with a [small example](../examples/export-followers/README.md).

OAuth handles authorization without requiring you to copy a token into this project's configuration files. If you already connected the official Apify plugin, reuse its connection when the required tools are available.

## 3. Create a token when your integration needs one

Use this route for REST/SDK calls, local stdio MCP, or a client that uses a Bearer header instead of OAuth.

1. Open [Apify API & Integrations](https://console.apify.com/settings/integrations).
2. In **Personal API tokens**, choose **Create a new token**.
3. Add a recognizable description, such as `x-twitter-research`. Optionally choose permissions and an expiration date for your integration.
4. Create the token, then copy the value shown and save it in your password manager or the integration's credential settings.

Apify displays the full value only when a token is created or rotated. If you no longer have it, create a replacement or use the token's rotation option.

Configure the token in your client's credential setting or, for software that supports it, the `APIFY_TOKEN` environment variable. HTTP integrations can use:

```http
Authorization: Bearer YOUR_APIFY_TOKEN
```

`YOUR_APIFY_TOKEN` is a placeholder. Use your token only in your own integration settings. Client configuration formats differ; get the appropriate Bearer configuration from [Apify's configurator](https://mcp.apify.com/) instead of assuming one JSON format works everywhere.

## Optional: sign in with Apify CLI

If you choose a CLI workflow and have installed Apify CLI, run:

```bash
apify login
```

Finish the browser sign-in. The CLI creates and stores its device token. The remote MCP quick start does not require installing this CLI.

## Run your first small example

Choose [export 10 followers](../examples/export-followers/README.md), [find 5 accounts](../examples/find-creators/README.md), or [collect retweeters and quote authors](../examples/collect-post-engagement/README.md).

For Console, paste that example's `input.json`. For an agent, copy its prompt after connecting MCP. Read the returned dataset and retain the run ID. Each example links to the Actor's current pricing and dated sample results.

## Official references

Checked against the official documentation on 2026-12-05. Client interfaces can vary by version.

- [Apify MCP authorization](https://docs.apify.com/mcp#connect-and-authorize)
- [Token creation and API authentication](https://docs.apify.com/integrations/api#api-token)
- [Apify CLI installation and login](https://docs.apify.com/cli/docs/installation)
