# Recorded example runs

The first three examples were executed on 2026-12-05 through the official Apify remote MCP service using a JSON-RPC client. They used the same Actor JSON inputs published alongside each example. A separate real Codex CLI session then exercised the complete agent workflow.

| Example | Status | Saved rows | Actor runtime | Run ID |
| --- | --- | ---: | ---: | --- |
| [Followers](../examples/export-followers/README.md) | SUCCEEDED | 10 | 5.771s | `oQvoQZiBMh6YzQe7p` |
| [People Search](../examples/find-creators/README.md) | SUCCEEDED | 5 | 7.893s | `mR1aHmpG5f5WzmPRR` |
| [Retweeters & Quotes](../examples/collect-post-engagement/README.md) | SUCCEEDED | 10 | 8.239s | `1SzukgXcycnCCaSvF` |
| [Codex chooses an Actor and exports CSV](../examples/agent-people-search/README.md) | SUCCEEDED | 3 | 7.914s | `dpqMH3wd2yJTPTOtI` |
| [Account Origin](../examples/check-account-origin/README.md), collected Nov 27 | SUCCEEDED | 1 | 6.269s | `gkeBJYSk3VRsXgsdx` |
| [Email Lookup no-match](../examples/email-lookup/README.md), collected Dec 5 | SUCCEEDED | 1 status row | 3.040s | `5gHnyUv7wIGHDLebg` |
| [Replies](../examples/collect-replies/README.md), collected Nov 28 | SUCCEEDED | 20; 5 in the sample | 4.662s | `nwqEVY1UlWsZvds86` |

The engagement example requested up to 5 retweeter profiles and 5 quote-post authors. See its run summary for the observed interaction-type counts.

The first four rows of the table contain 28 records, all with `status: success`. Account Origin and Replies add successful source records from existing runs. Email Lookup returned one `not_found` row: the Run succeeded, and the lookup found no association for the demonstration address. The samples preserve actual returned values. Actor runtime is reported by Apify and does not include client startup, authorization, or all MCP/network latency; these small runs are not a performance benchmark.

The original three direct MCP examples and the Codex example each started one Actor run. The Email Lookup example added one small run. Account Origin and Replies reused their existing November runs and re-read their datasets through MCP on December 5; no new collection was started for those two examples. Catalog preparation and public Task verification only read metadata. Original examples selected a 180-second timeout and a $0.05 charge cap. The three added example call files select 180 seconds and $0.02; caps are not quoted fees or substitutes for Actor collection limits.

Current input schemas and pricing were checked for the three added Actors on December 5. The historical collection dates and source build IDs are recorded with the samples. In particular, the reused Account Origin run belongs to an earlier build; its sample is not a new test of the current default build.

The MCP tool list exposed `fetch-actor-details`, `call-actor`, `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, and `abort-actor-run`. The Followers example also explicitly queried its completed run through `get-actor-run`.

## Real Codex agent workflow

The [Codex example](../examples/agent-people-search/README.md) used CLI version `0.171.0-alpha.13.2` with the installed `x-twitter-research` Skill. The prompt did not name an Actor. Codex read the Skill and account-search reference, chose People Search, fetched its schemas/pricing, called it once, read the dataset, and wrote CSV/JSON files. The exported values match the observed dataset response. The complete agent session took 62.453 seconds; the Actor itself reported 7.914 seconds.

The run used Bearer authorization from a process environment variable. This verifies the noninteractive Codex CLI path. Codex App UI, the OAuth sign-in flow, and Claude Code were not exercised. Their setup guides follow official documentation.

## Existing public Tasks

Five existing Tasks were verified as public on 2026-12-05, including their preset inputs and public pages. No new Task run was started for that check:

| Public Task | Preset |
| --- | --- |
| [Export X Followers to CSV](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/examples/get-x-followers) | Up to 10 followers of `OpenAI` |
| [Find Influencers and Creators on X](https://apify.com/arjun_code/x-twitter-people-search-scraper/examples/find-influencers-and-creators-on-x) | `AI creator` and `fintech influencer`, up to 10 profiles per query |
| [Export X Retweeters and Quote Authors Together](https://apify.com/arjun_code/x-twitter-retweeters-scraper/examples/export-x-retweeters-and-quote-authors-together) | One Elon Musk post, up to 5 retweeters and 5 quote authors |
| [Check X Account Origin from a Profile Link](https://apify.com/arjun_code/x-twitter-account-origin-scraper/examples/find-x-account-origin-from-profile-url) | One account, `https://x.com/apify` |
| [Collect X Post Replies for Customer Feedback](https://apify.com/arjun_code/x-twitter-replies-scraper/examples/export-x-reply-thread-context) | One Alexandr Wang post, up to 20 replies, original-post context enabled |

These preset inputs can differ from the recorded examples. Review the input and current Actor pricing before starting a Task under your account.

Run and Console links follow Apify access permissions. The sample JSON, CSV, selected field names, timestamps, and run summaries are readable directly in this repository.

## Derived workflow reports

The [creator/account research report](../workflows/creator-research/README.md) derives its five-account shortlist from People Search run `mR1aHmpG5f5WzmPRR`. The [post propagation report](../workflows/campaign-propagation/README.md) derives its ten-account participant list from retweeter/quote run `1SzukgXcycnCCaSvF`.

Both reports were generated locally with `python workflows/build_sample_reports.py`. Their CSV, Markdown report, input, and `sources.json` are checked in. This processing started **zero new Actor runs**. These are local processing records, separate from the real Codex agent session above.

Additional client guides were checked against official documentation on December 5. They are marked as documentation checks, not additional client execution tests. The [client index](clients/README.md) summarizes the evidence.
