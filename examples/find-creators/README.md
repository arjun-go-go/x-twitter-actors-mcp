# Find X accounts by keyword

[Open the Actor on Apify](https://apify.com/arjun_code/x-twitter-people-search-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-people-search-scraper/pricing) · [Copy-ready prompt](prompt.md)

## Start from a public Task

[Open Find Influencers and Creators on X](https://apify.com/arjun_code/x-twitter-people-search-scraper/examples/find-influencers-and-creators-on-x). Its verified preset searches `AI creator` and `fintech influencer`, with up to 10 profiles per query. To reproduce the smaller example below, change the query to `AI researcher` and the limit to 5 before running.

## Input

Paste [input.json](input.json) into the Actor's Apify input editor, or ask your connected agent to use it:

```json
{
  "searchQueries": [
    "AI researcher"
  ],
  "maxUsersPerQuery": 5
}
```

## Run through MCP

Call `call-actor` with [mcp-call.json](mcp-call.json). Its `actor` is `arjun_code/x-twitter-people-search-scraper`. Actor input belongs under `input`; the selected runtime and pay-per-event limits belong under `callOptions`.

The small collection limit bounds the requested results. The $0.05 limit in the MCP example is a selected maximum billed charge, not the expected price. Review the current Actor pricing before running.

If the run is still active, call `get-actor-run` with its returned `runId`. On completion, get the dataset ID from that run and call `get-dataset-items`. The [recorded response](run-summary.json) documents the dataset and fields used for this example.

## Actual result

Actual run: `SUCCEEDED`, 5 rows, 7.893s Actor-reported runtime. Collected 2026-12-05T07:57:29.066Z.

| Username | Followers | Profile |
| --- | ---: | --- |
| berkeley_ai | 304921 | [X profile](https://x.com/berkeley_ai) |
| SwissCognitive | 143615 | [X profile](https://x.com/SwissCognitive) |
| AAAPadSF | 137381 | [X profile](https://x.com/AAAPadSF) |

Preview only. The JSON and CSV files include the selected fields for every saved row.

[Selected-field JSON sample](result.sample.json) · [CSV sample](result.sample.csv) · [Recorded run](run-summary.json) · [All recorded runs](../../docs/example-runs.md)

The sample preserves actual returned values and may include empty strings or missing fields. It is a dated snapshot, not a current result or a completeness guarantee. The Actor can return additional fields; request its current output schema when needed.

## Use the data

Return a table, export CSV/JSON, or summarize the selected records. Agent-written analysis should be identified separately from source fields. Retweeter and quote-author rows can have different fields and describe different interactions.
