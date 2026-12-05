# Export X followers to CSV

[Open the Actor on Apify](https://apify.com/arjun_code/x-twitter-followers-followings-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/pricing) · [Copy-ready prompt](prompt.md)

## Start from a public Task

[Open Export X Followers to CSV](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/examples/get-x-followers). Its verified preset requests up to 10 followers of `OpenAI`, matching the input below. Review or change the input in Apify before running it under your account.

## Input

Paste [input.json](input.json) into the Actor's Apify input editor, or ask your connected agent to use it:

```json
{
  "screenNames": [
    "OpenAI"
  ],
  "relationshipType": "followers",
  "maxItemsPerUser": 10
}
```

## Run through MCP

Call `call-actor` with [mcp-call.json](mcp-call.json). Its `actor` is `arjun_code/x-twitter-followers-followings-scraper`. Actor input belongs under `input`; the selected runtime and pay-per-event limits belong under `callOptions`.

The small collection limit bounds the requested results. The $0.05 limit in the MCP example is a selected maximum billed charge, not the expected price. Review the current Actor pricing before running.

If the run is still active, call `get-actor-run` with its returned `runId`. On completion, get the dataset ID from that run and call `get-dataset-items`. The [recorded response](run-summary.json) documents the dataset and fields used for this example.

## Actual result

Actual run: `SUCCEEDED`, 10 rows, 5.771s Actor-reported runtime. Collected 2026-12-05T07:55:02.318Z.

| Username | Followers | Profile |
| --- | ---: | --- |
| maciejgos | 77 | [X profile](https://x.com/maciejgos) |
| shadesignal | 0 | [X profile](https://x.com/shadesignal) |
| cunshuchunyi | 0 | [X profile](https://x.com/cunshuchunyi) |

Preview only. The JSON and CSV files include the selected fields for every saved row.

[Selected-field JSON sample](result.sample.json) · [CSV sample](result.sample.csv) · [Recorded run](run-summary.json) · [All recorded runs](../../docs/example-runs.md)

The sample preserves actual returned values and may include empty strings or missing fields. It is a dated snapshot, not a current result or a completeness guarantee. The Actor can return additional fields; request its current output schema when needed.

## Use the data

Return a table, export CSV/JSON, or summarize the selected records. Agent-written analysis should be identified separately from source fields. Retweeter and quote-author rows can have different fields and describe different interactions.
