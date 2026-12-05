# Let Codex choose an X Actor and export CSV

Ask for the data you need; the installed Skill helps the agent choose an Actor. This example was completed by a real **Codex CLI 0.171.0-alpha.13.2** session on **December 5, 2026**, using Apify's remote MCP service.

[CSV exported by the agent](creators.csv) · [JSON exported by the agent](creators.json) · [Run IDs](run.json) · [Observed tool calls](tool-calls.json) · [Exact prompt](prompt.md)

## Request

The request asked for up to 3 public X accounts matching `AI researcher`, with CSV and JSON exports. It did not name an Actor: Codex selected `arjun_code/x-twitter-people-search-scraper` from the Skill's account-search reference.

To try this after [connecting Codex and installing the Skill](../../docs/clients/codex.md):

```text
Use x-twitter-research to find up to 3 public X accounts for "AI researcher".
Choose the appropriate Actor, inspect its schema and pricing, and start
at most one Actor run with timeout 180 and maxTotalChargeUsd 0.05.
Read the dataset and export user_id, screen_name, followers_count, and
profile_url as CSV. Save the source rows as JSON and include the run ID.
```

The $0.05 value is the selected run charge cap, not a quoted price. Check the [Actor's current pricing](https://apify.com/arjun_code/x-twitter-people-search-scraper/pricing) before starting. The [exact recorded prompt](prompt.md) also specified local file paths and the one-run limit.

## Observed workflow

1. Read `x-twitter-research/SKILL.md` and `references/accounts-and-audiences.md`.
2. Select People Search and call `fetch-actor-details` for its current input schema, output schema, and pricing.
3. Call `call-actor` once with `searchQueries: ["AI researcher"]`, `maxUsersPerQuery: 3`, and `visibility: "public"`.
4. Receive `SUCCEEDED` and call `get-dataset-items` using that run's dataset ID. The run had already finished, so polling was unnecessary.
5. Write `output/creators.csv`, `output/creators.json`, and `output/run.json` in the agent workspace. Copies of those files are linked above.

The [tool-call record](tool-calls.json) contains the actual MCP arguments and selected outcomes. It identifies the agent's Skill reads and execution times.

## Result

| Username | Followers | Profile |
| --- | ---: | --- |
| `berkeley_ai` | 304,949 | [Open on X](https://x.com/berkeley_ai) |
| `SwissCognitive` | 143,618 | [Open on X](https://x.com/SwissCognitive) |
| `AAAPadSF` | 137,376 | [Open on X](https://x.com/AAAPadSF) |

- Actor run: `dpqMH3wd2yJTPTOtI`, **SUCCEEDED**, 3 rows, all `status: success`.
- Dataset: `lMPVyxe24ML5a0L6I`.
- Actor-reported runtime: **7.914 seconds**. Complete agent session: **62.453 seconds**, including client startup, reading the Skill, MCP calls, and writing files.
- Collection completed: `2026-12-05T11:21:15.228Z`.

The CSV contains four selected fields. The JSON preserves the three source rows returned through MCP, including additional public profile fields. The exported values were checked against the observed dataset response and match. These are snapshots from this run; counts may differ from the earlier five-row example.

This verifies a real noninteractive Codex CLI workflow using an environment-based Bearer connection. Codex App UI, the OAuth sign-in flow, and Claude Code were not exercised by this run. Agent model usage is separate from Actor usage; the two timings are not a performance benchmark.

[Connect Codex](../../docs/clients/codex.md) · [Five-row People Search example](../find-creators/README.md) · [All recorded runs](../../docs/example-runs.md)
