# Recorded example runs

The first three examples were executed on 2026-12-05 through the official Apify remote MCP service using a JSON-RPC client. They used the same Actor JSON inputs published alongside each example. A separate real Codex CLI session then exercised the complete agent workflow.

| Example | Status | Saved rows | Actor runtime | Run ID |
| --- | --- | ---: | ---: | --- |
| [Followers](../examples/export-followers/README.md) | SUCCEEDED | 10 | 5.771s | `oQvoQZiBMh6YzQe7p` |
| [People Search](../examples/find-creators/README.md) | SUCCEEDED | 5 | 7.893s | `mR1aHmpG5f5WzmPRR` |
| [Retweeters & Quotes](../examples/collect-post-engagement/README.md) | SUCCEEDED | 10 | 8.239s | `1SzukgXcycnCCaSvF` |
| [Codex chooses an Actor and exports CSV](../examples/agent-people-search/README.md) | SUCCEEDED | 3 | 7.914s | `dpqMH3wd2yJTPTOtI` |

The engagement example requested up to 5 retweeter profiles and 5 quote-post authors. See its run summary for the observed interaction-type counts.

All 28 saved rows had `status: success`. The samples preserve actual returned values. Actor runtime is reported by Apify and does not include client startup, authorization, or all MCP/network latency; these small runs are not a performance benchmark.

The three direct MCP examples and the Codex example each started one Actor run: four total. Catalog preparation and public Task verification only read metadata. The runtime limit was 180 seconds and the selected pay-per-event cap was $0.05 for each example; these limits are not quoted fees.

The MCP tool list exposed `fetch-actor-details`, `call-actor`, `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, and `abort-actor-run`. The Followers example also explicitly queried its completed run through `get-actor-run`.

## Real Codex agent workflow

The [Codex example](../examples/agent-people-search/README.md) used CLI version `0.171.0-alpha.13.2` with the installed `x-twitter-research` Skill. The prompt did not name an Actor. Codex read the Skill and account-search reference, chose People Search, fetched its schemas/pricing, called it once, read the dataset, and wrote CSV/JSON files. The exported values match the observed dataset response. The complete agent session took 62.453 seconds; the Actor itself reported 7.914 seconds.

The run used Bearer authorization from a process environment variable. This verifies the noninteractive Codex CLI path. Codex App UI, the OAuth sign-in flow, and Claude Code were not exercised. Their setup guides follow official documentation.

## Existing public Tasks

Three existing Tasks were verified as public on 2026-12-05, including their preset inputs and public pages. No new Task run was started for that check:

| Public Task | Preset |
| --- | --- |
| [Export X Followers to CSV](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/examples/get-x-followers) | Up to 10 followers of `OpenAI` |
| [Find Influencers and Creators on X](https://apify.com/arjun_code/x-twitter-people-search-scraper/examples/find-influencers-and-creators-on-x) | `AI creator` and `fintech influencer`, up to 10 profiles per query |
| [Export X Retweeters and Quote Authors Together](https://apify.com/arjun_code/x-twitter-retweeters-scraper/examples/export-x-retweeters-and-quote-authors-together) | One Elon Musk post, up to 5 retweeters and 5 quote authors |

These preset inputs can differ from the recorded examples. Review the input and current Actor pricing before starting a Task under your account.

Run and Console links follow Apify access permissions. The sample JSON, CSV, selected field names, timestamps, and run summaries are readable directly in this repository.
