# Build a post propagation report

**Goal:** review who retweeted or quoted a post and deliver a deduplicated participant CSV with a source-linked report.

[View the completed report](report.md) · [Open participants CSV](participants.csv) · [Source record](sources.json)

## Included result

The workflow reuses a real SpaceX-post export from December 5, 2026: **5 retweeter profiles, 5 quote authors, and 10 unique account IDs**. All rows refer to the same source post. The included report keeps these sample counts separate from the post's total engagement or reach.

## Run it

1. For the included demonstration, run `python workflows/build_sample_reports.py` from the repository root. No new Actor run is started.
2. For fresh data, [connect your agent](../../docs/clients/README.md), inspect [Retweeters & Quotes pricing](https://apify.com/arjun_code/x-twitter-retweeters-scraper/pricing), and use [prompt.md](prompt.md) with [input.json](input.json). Replace the post URL for your campaign.
3. Read that run's Dataset. Group by `user_id`, retaining all observed `engagement_type` values and quote-post links.
4. Deliver the CSV and a report containing collection time, sample counts, visible quote excerpts, and the actual Run/Dataset IDs.

## Deliverables

- `participants.csv`: one row per observed account, with interaction types and source quote URLs.
- `report.md`: unique-account counts, profiles to review, and quote excerpts.
- `sources.json`: original Actor, Run, Dataset, collection time, and source paths.

The dated FREE-tier calculation for five retweeters, five quote authors, and one start event is **$0.00755**; see [pricing assumptions](../../docs/pricing.md). Rebuilding this checked-in sample starts no paid run.

Follower counts are profile attributes, not campaign impressions. This particular source covers retweets and quotes. If you need discussion themes too, separately collect [replies](../../examples/collect-replies/README.md) for the **same** post, keeping their source and collection time with the report.
