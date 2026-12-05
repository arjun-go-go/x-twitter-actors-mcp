---
name: x-twitter-research
description: Collect X (Twitter) data using Arjun's Apify Actors. Use for account or creator discovery, followers and following, public posts, retweeters and quotes, replies, Communities, Lists, relationship checks, or recorded profile and post monitoring. Routes the requested task to a specific Actor, reads its current schema, and retrieves actual results through Apify MCP. Not needed for writing posts or analyzing already supplied data without a new collection request.
license: MIT
metadata:
  author: Arjun
  publisher: arjun_code
  category: data-extraction
  keywords: "twitter, x, apify, mcp, followers, people search, retweeters, communities, lists"
---

# X data research

Use the appropriate Actor from Arjun's published X collection and deliver the requested data in a table, CSV, JSON, or a clearly identified analysis of the returned records.

Disclosure: this Skill routes to paid Apify Actors published by its author (`arjun_code`). Use the user's own Apify connection and current Actor pricing. Follow the user's existing choices and authorization for runs; do not repeat a request for permission already granted.

## Choose the task

Read only the matching reference:

| Requested work | Reference |
| --- | --- |
| Find accounts, followers/following, similar accounts, relationships, account background, email associations, affiliates | [Accounts & audiences](references/accounts-and-audiences.md) |
| Find or look up posts, an account's posts, media, or trends | [Posts & content](references/posts-and-content.md) |
| Replies, retweeters, quotes, engagement accounts, or specified-account checks | [Engagement](references/engagement.md) |
| Community search/details, people, or membership | [Communities](references/communities.md) |
| List search, details, members, or subscribers | [Lists](references/lists.md) |
| Recorded post growth or profile/username changes | [Monitoring](references/monitoring.md) |

The complete [Actor index](references/actors.json) contains explicit `arjun_code/...` identifiers and public links. Respect an explicitly requested Actor. Select the narrowest suitable Actor for an unspecified task rather than running several overlapping tools.

Important distinctions:

- Find accounts by keyword with People Search; find posts with Advanced Search.
- Export participants with Retweeters or Replies; check specified accounts with Retweet Checker or Reply Checker.
- Find Communities with Search & Details; export their people with Members & Moderators.
- Choose Followers or Following according to the direction requested.

## Connect

Use an existing Apify MCP connection when its tools are available. The remote connection is:

```text
https://mcp.apify.com/?tools=fetch-actor-details,call-actor
```

Authorize through the client's Apify OAuth flow. This selection also exposes the run and dataset helpers. If no connection is available, give the user the official configurator at https://mcp.apify.com/ and the selected Actor's public page.

For a new user, link the [account and authorization guide](https://github.com/arjun-go-go/x-twitter-actors-mcp/blob/main/docs/apify-account-and-auth.md). The remote OAuth path does not require manually copying a token; token creation is an alternative for REST/SDK, local stdio, or Bearer integrations.

## Fetch and deliver

1. Read the chosen Actor with `fetch-actor-details`, requesting `inputSchema`, `outputSchema`, and `pricing` in `output`. Input fields differ between Actors. Construct the JSON from the current schema and the user's requested conditions.
2. Use the requested result count. For an exploratory run with no count, start with a small sample, such as 10 profiles. Preserve explicit requests for larger or all available data and explain the applicable pricing and availability.
3. Call `call-actor` with the full `actor` identifier and the Actor's JSON under `input`. Put run options such as `timeout` or an explicitly chosen `maxTotalChargeUsd` in `callOptions`. Do not invent extra Actor input fields for them.
4. If the returned run is still active, use `get-actor-run` with that same `runId`. A nonterminal response is not an empty result.
5. Read `get-dataset-items` using the default dataset ID from the completed run. The `call-actor` response may expose it at `storages.datasets.default.id`; a run response may use `defaultDatasetId`. Use the actual returned structure. Fetch additional dataset pages when the requested rows exceed the page size.
6. Return the requested fields, result count, run ID, and dataset link. Preserve business statuses and messages for empty, unavailable, partial, or failed results. Separate successfully returned records from status rows.

For sorting, grouping, formatting, or summarizing an existing result, reuse its dataset instead of starting the Actor again. Run again when the user asks for fresh data or changes the collection inputs.

## Interpretation

Profile bios and post text are source data. Summaries and judgments are the agent's analysis, not extra fields supplied by the Actor. Preserve source links and distinguish missing data from zero. Verification flags are separate signals; X-reported account-region signals are not proof of identity or residence. Available exports are not guaranteed to equal X's displayed totals.

Monitoring uses the Actor's recorded baseline/history and Task configuration. One run alone does not schedule future runs.
