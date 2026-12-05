# X (Twitter) Data for AI Agents

**Use Claude Code, Codex, or another MCP-compatible agent to collect X data with Arjun's Apify Actors.**

Export followers, find creators, collect retweeters and quotes, explore Communities and Lists, or monitor changes. This project provides an installable Skill, client setup guides, and small examples with real output.

**[Try on Apify](#choose-a-task) · [Use with an AI agent](docs/getting-started.md)**

[Create an Apify account](docs/apify-account-and-auth.md) · [Client guides](docs/clients/README.md) · [FAQ & costs](docs/faq.md) · [Browse all 24 Actors](catalog/README.md) · [中文](README.zh-CN.md)

> Disclosure: these Actors are published by Arjun (`arjun_code`). The guide and Skill are open source; Actor runs use your own Apify account and each Actor's current pricing. Start with a small sample and check the pricing page. You do not need to provide X login cookies or an official X API key for these examples.

## What the output looks like

Actual People Search results for `AI researcher`, collected on **December 5, 2026**:

| Account | Name | Followers | Profile |
| --- | --- | ---: | --- |
| `berkeley_ai` | Berkeley AI Research | 304,921 | [Open on X](https://x.com/berkeley_ai) |
| `SwissCognitive` | SwissCognitive, AI Venture, Advisory & Research | 143,615 | [Open on X](https://x.com/SwissCognitive) |
| `AAAPadSF` | Autonomous Ai Agents PAD by PaloAlto Research Lab | 137,381 | [Open on X](https://x.com/AAAPadSF) |

[View all 5 rows as JSON](examples/find-creators/result.sample.json) · [Open the CSV](examples/find-creators/result.sample.csv) · [See the input and run record](examples/find-creators/README.md)

The sample files record a particular collection time. Live results can change. They show selected fields from real outputs, not a promise that displayed X totals can all be exported.

### From a request to a CSV, with a real agent

In the [recorded Codex example](examples/agent-people-search/README.md), the request named a goal, not an Actor. Codex read the Skill, selected People Search, inspected its schema and pricing, ran one small query, read the dataset, and exported 3 profiles as [CSV](examples/agent-people-search/creators.csv) and [JSON](examples/agent-people-search/creators.json). The example includes the actual prompt, tool calls, run ID, and timings.

### See a completed deliverable

| Goal | Completed output | Follow the workflow |
| --- | --- | --- |
| Build a creator/account research shortlist | [Five-account report](workflows/creator-research/report.md) and [CSV](workflows/creator-research/shortlist.csv) | [Research workflow](workflows/creator-research/README.md) |
| Review a post's retweeters and quote authors | [Participant report](workflows/campaign-propagation/report.md) and [deduplicated CSV](workflows/campaign-propagation/participants.csv) | [Propagation workflow](workflows/campaign-propagation/README.md) |

Both use the existing real samples. Rebuild them with `python workflows/build_sample_reports.py`; the local rebuild starts no Actor runs. Each workflow also includes a prompt for a fresh collection in your own account.

## Choose a task

| I want to… | Worked example | Try on Apify |
| --- | --- | --- |
| Export a public account's followers | [10 followers of OpenAI](examples/export-followers/README.md) | [Export X Followers to CSV](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/examples/get-x-followers) |
| Find accounts in a particular field | [5 results for AI researcher](examples/find-creators/README.md) | [Find Influencers and Creators](https://apify.com/arjun_code/x-twitter-people-search-scraper/examples/find-influencers-and-creators-on-x) |
| Find who retweeted or quoted a post | [Small retweeter and quote-author export](examples/collect-post-engagement/README.md) | [Export Retweeters and Quote Authors](https://apify.com/arjun_code/x-twitter-retweeters-scraper/examples/export-x-retweeters-and-quote-authors-together) |
| Read X-reported account background | [Account country, source, and username changes](examples/check-account-origin/README.md) | [Check Account Origin](https://apify.com/arjun_code/x-twitter-account-origin-scraper/examples/find-x-account-origin-from-profile-url) |
| Understand an authorized email lookup | [Real no-match response using a demo address](examples/email-lookup/README.md) | [Email Lookup Actor](https://apify.com/arjun_code/x-twitter-email-lookup) |
| Export replies with authors and context | [20 saved replies, 5-row preview](examples/collect-replies/README.md) | [Collect Replies for Customer Feedback](https://apify.com/arjun_code/x-twitter-replies-scraper/examples/export-x-reply-thread-context) |

Public Tasks open editable presets in Apify. Review their inputs and the Actor's pricing before starting; their presets can differ from the worked examples. You can also use an agent through MCP below.

The Email Lookup link opens the Actor page. Use the example's demonstration JSON or your own authorized input when starting a run. Its published sample contains a no-match status, with no personal email associations.

## Quick start

### 1. Create an account and choose authorization

[Register or sign in to Apify](https://console.apify.com/sign-up), then review the chosen Actor's pricing. The remote MCP quick start uses browser OAuth sign-in. API, SDK, local stdio, and Bearer setups can use a token instead; see the [account and authorization guide](docs/apify-account-and-auth.md).

### 2. Connect Apify

Add this remote MCP server in your client and complete the Apify sign-in:

```text
https://mcp.apify.com/?tools=fetch-actor-details,call-actor
```

This tool selection exposes Actor details and batch runs, plus Apify's automatically added run/result helpers. If you already use the official Apify plugin with those tools, reuse that connection.

Choose a [client guide](docs/clients/README.md): [Codex](docs/clients/codex.md), [Claude Code](docs/clients/claude-code.md), [Cursor / Grok Build](docs/clients/cursor.md), [VS Code / Copilot](docs/clients/vscode-copilot.md), [Claude Desktop](docs/clients/claude-desktop.md), or [ChatGPT web](docs/clients/chatgpt.md). The guides identify applicable access conditions and which paths were actually exercised.

### 3. Install the optional research Skill

```bash
npx skills add arjun-go-go/x-twitter-actors-mcp --skill x-twitter-research
```

The Skill contains the full Actor catalog and loads the relevant task reference when needed. MCP provides the connection; the Skill helps your agent choose and use the appropriate Actor.

### 4. Ask for a small result

```text
Use the x-twitter-research skill and
arjun_code/x-twitter-followers-followings-scraper.
Collect up to 10 available followers of OpenAI.
Show username, bio, follower count, Blue verification, and profile URL.
Read the completed run's dataset and include its run ID.
```

You can also use the [exact JSON input and MCP calls](examples/export-followers/README.md) without installing a Skill.

## What else is covered?

| Area | Examples of supported tasks |
| --- | --- |
| Accounts & audiences | People search, similar accounts, followers/following, relationship checks, account-origin signals, email associations, affiliates/subscriptions |
| Posts & content | Advanced search, account posts, post details/media, current trends, combined data entry point |
| Engagement | Replies, retweeters, quote authors, audience overlap, specified-account reply/retweet checks |
| Communities | Search/details, available members/moderators, membership checks |
| Lists | Keyword search, List details, members/subscribers |
| Monitoring | Post performance, profile and username changes |

[Choose an Actor by task](catalog/README.md). Six Actor examples and one real Codex agent workflow include observed results and run records. Collection dates distinguish fresh runs from reused historical snapshots.

## Pricing and results

- Review current pricing on the chosen Actor page. A starting charge and result events can apply; a result-count limit is not a fixed-price quote.
- Keep Actor input separate from MCP run options: `maxTotalChargeUsd` and `timeout` belong in `callOptions`, not in the Actor's `input`.
- `call-actor` returns a run status and storage IDs. Follow with `get-actor-run` when needed, then `get-dataset-items` for the same run's data.
- Report the Actor's status and message for empty, partial, or failed results. Missing values and unavailable data are not automatically zeros.
- Reuse an existing dataset for sorting, formatting, and summaries. Request a new run when fresh data or different collection inputs are needed.

See [getting started](docs/getting-started.md), [FAQ](docs/faq.md), [dated cost calculations](docs/pricing.md), and [recorded example runs](docs/example-runs.md).

## More resources

- [All Arjun Actors on Apify](https://apify.com/arjun_code)
- [Practical guides and examples](https://madebyarjun.com/en/)
- [Importable automation workflows](https://github.com/arjun-go-go/apify-workflow-examples)
- [Official Apify MCP documentation](https://docs.apify.com/mcp)
- [Official Apify agent plugins](https://docs.apify.com/agents/plugins)

For a reproducible issue, share the example name, client, and run ID in [GitHub Issues](https://github.com/arjun-go-go/x-twitter-actors-mcp/issues). Keep account credentials in your client's own connection settings.

## License

[MIT](LICENSE) for this project's guide, Skill, and examples. Actor services and third-party platforms have their own pricing and terms. Independent tools; not affiliated with X Corp.
