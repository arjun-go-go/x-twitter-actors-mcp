# Copy-ready agent request

```text
Use x-twitter-research and arjun_code/x-twitter-replies-scraper to collect up to 20 visible replies to https://x.com/alexandr_wang/status/2100256876072210517. Set includeSourcePost to true and includeRawReply to false. Inspect the schema and pricing, start one run with timeout 180 and maxTotalChargeUsd 0.02, and read that run's dataset. Export reply text, author username, reply URL, creation time, parent post ID, direct-reply flag, and engagement metrics as CSV. Preserve the original-post context in JSON. Include the run ID and report any partial or empty status. Do not assume X's displayed reply count is fully exportable.
```
