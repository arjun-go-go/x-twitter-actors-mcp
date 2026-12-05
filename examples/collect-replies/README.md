# Export X replies with authors and conversation context

Collect visible replies to a post so you can review product feedback or discussion themes. Export the source records first, then ask your agent to analyze them separately.

[Try the public Task](https://apify.com/arjun_code/x-twitter-replies-scraper/examples/export-x-reply-thread-context) · [Current pricing](https://apify.com/arjun_code/x-twitter-replies-scraper/pricing) · [Copy-ready agent prompt](prompt.md)

## Input

The public Task's preset matches [input.json](input.json):

```json
{
  "tweets": ["https://x.com/alexandr_wang/status/2100256876072210517"],
  "maxRepliesPerTweet": 20,
  "includeSourcePost": true,
  "includeRawReply": false
}
```

Replace the URL to review your own public post. `includeSourcePost` adds the original post's context; `includeRawReply` is unnecessary for this export.

## Use it with an agent

After [connecting your agent](../../docs/getting-started.md), use the [prompt](prompt.md) or pass [mcp-call.json](mcp-call.json) to `call-actor`. It requests up to 20 replies, a 180-second timeout, and a $0.02 charge cap. Review current pricing; a reply limit is not a fixed-price quote.

Poll the returned run ID if needed, then read its Dataset. For nested JSON, set `flatten: false` and request the top-level `author`, `in_reply_to`, `metrics`, and `source_post` objects. For CSV, select paths such as `author.username` and `metrics.like_count`.

## Real result preview

The recorded Run saved **20 replies**. The repository includes the **first 5 rows**, with selected fields from the actual result.

| Author | Reply excerpt | Relationship |
| --- | --- | --- |
| `alexandr_wang` | to find your invite code, just go to the top right corner of your Muse app… | Direct reply |
| `alexandr_wang` | PS here’s my invite code… | Direct reply |
| `optionscjp` | I’ve already had 18 people join using mine… | Direct reply |
| `alexandr_wang` | so close to… | Nested reply |

[JSON sample](result.sample.json) · [CSV sample](result.sample.csv) · [Run record](run-summary.json)

Collected on **November 28, 2026** in run `nwqEVY1UlWsZvds86`: **SUCCEEDED**, 20 saved rows, **4.662 seconds** of Actor-reported runtime. On December 5 we re-read the run and five selected records through MCP and checked the current schema/pricing. No new reply collection was started for this example.

## Read the conversation correctly

- `author` identifies the reply's author; `source_post.author` identifies the original post's author.
- `in_reply_to.tweet_id` identifies the parent post. `is_direct_reply` distinguishes replies to the input post from deeper conversation branches.
- `metrics` describes the reply. Original-post metrics, when requested and available, belong under `source_post`.
- Keep `status` and any messages for empty, partial, or unavailable results. X's displayed reply total is not a promise that all replies are accessible.

The JSON sample preserves selected nested source fields. CSV uses column paths such as `author.username`. Summaries, sentiment labels, and topic groupings are agent-written analysis, not fields collected by this Actor.
