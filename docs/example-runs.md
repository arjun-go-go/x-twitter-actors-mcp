# Recorded example runs

These examples were executed on 2026-12-05 through the official Apify remote MCP service using a JSON-RPC client. They used the same Actor JSON inputs published alongside each example.

| Example | Status | Saved rows | Actor runtime | Run ID |
| --- | --- | ---: | ---: | --- |
| [Followers](../examples/export-followers/README.md) | SUCCEEDED | 10 | 5.771s | `oQvoQZiBMh6YzQe7p` |
| [People Search](../examples/find-creators/README.md) | SUCCEEDED | 5 | 7.893s | `mR1aHmpG5f5WzmPRR` |
| [Retweeters & Quotes](../examples/collect-post-engagement/README.md) | SUCCEEDED | 10 | 8.239s | `1SzukgXcycnCCaSvF` |

The engagement example requested up to 5 retweeter profiles and 5 quote-post authors. See its run summary for the observed interaction-type counts.

All 25 saved rows had `status: success`. The samples preserve actual selected field values. Actor runtime is reported by Apify and does not include client startup, OAuth, or all MCP/network latency; these small runs are not a performance benchmark.

Only the three example Actor calls were started for this release. Catalog preparation read public metadata. The runtime limit was 180 seconds and the selected pay-per-event cap was $0.05 for each example; these limits are not quoted fees.

The MCP tool list exposed `fetch-actor-details`, `call-actor`, `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, and `abort-actor-run`. The Followers example also explicitly queried its completed run through `get-actor-run`.

Claude Code and Codex setup guides are based on official documentation. An interactive conversation in those specific clients was not exercised for this release.

Run and Console links follow Apify access permissions. The sample JSON, CSV, selected field names, timestamps, and run summaries are readable directly in this repository.
