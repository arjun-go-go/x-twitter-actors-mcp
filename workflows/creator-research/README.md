# Build a creator and research-account shortlist

**Goal:** find public accounts in a field, review their bios, and deliver a CSV plus a short research memo.

[View the completed report](report.md) · [Open the shortlist CSV](shortlist.csv) · [Source record](sources.json)

## Included result

The workflow reuses five real People Search results for `AI researcher`, collected on December 5, 2026. It preserves account IDs, bios, follower counts, Blue verification, and profile URLs. The sample contains research organizations and brands; review the accounts before treating them as individual creators.

## Run it

1. For the included demonstration, run `python workflows/build_sample_reports.py` from the repository root. This reads existing JSON and generates the deliverables without an Apify call.
2. For fresh data, [connect your agent](../../docs/clients/README.md), inspect [People Search pricing](https://apify.com/arjun_code/x-twitter-people-search-scraper/pricing), and use [prompt.md](prompt.md) with [input.json](input.json).
3. Read that run's Dataset, keep source values, and sort the candidate rows by their observed follower counts.
4. Export a shortlist CSV and a report explaining each field, the collection time, and which accounts still need human review. Preserve the actual Run and Dataset IDs.

## Deliverables

- `shortlist.csv`: selected source fields, sorted by follower count.
- `report.md`: source-linked account table and review guidance.
- `sources.json`: original Actor, Run, Dataset, collection time, and source paths.

The dated FREE-tier calculation for five saved profiles and one start event is **$0.00255**; see the [assumptions and current-price links](../../docs/pricing.md). The local sample rebuild itself starts no paid run.

This workflow adds no inferred contact data or engagement scores. Extend the research with another Actor only when you need additional data for a specific decision.
