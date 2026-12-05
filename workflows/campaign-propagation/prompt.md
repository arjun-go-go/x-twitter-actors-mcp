# Fresh-data workflow prompt

```text
Use x-twitter-research and arjun_code/x-twitter-retweeters-scraper to
create a participant report for this post:
https://x.com/SpaceX/status/2099220930589327483

Read the current schema and pricing. Start at most one run with
resultType "both", maxRetweetersPerTweet 5, maxQuoteUsersPerTweet 5,
timeout 180, and maxTotalChargeUsd 0.02. Read that run's Dataset.

Save participants.csv with one row per native user_id. Include username,
all observed engagement types, follower count, profile URL, and quote URLs.
Write report.md showing retweeter count, quote-author count, unique-account
count, and overlap within this export. Link quote excerpts to their posts.
Treat the limits as a sample and keep follower counts separate from reach.
Label any sentiment or theme interpretation as agent-written analysis.
Save the Actor, actual Run and Dataset IDs, collection time, and input in
sources.json. Preserve partial or empty statuses. Do not mix replies or
engagement from other post URLs into this report.
Reuse the same Dataset for follow-up exports; do not start another run.
If local file creation is unavailable, return CSV text and Markdown.
```
