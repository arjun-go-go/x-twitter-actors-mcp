# Dated small-run cost examples

Rates checked **December 5, 2026** against the Actors' pricing returned by official Apify MCP. The table calculates **FREE-tier Actor event subtotals in USD**, assuming **one start event at $0.00005**. Higher run memory can increase start-event counts. Your AI client's usage is separate.

These are calculations from the published event rates, not invoice amounts or fixed quotes. The [machine-readable snapshot](pricing-snapshot.json) records the rates, assumptions, and arithmetic. Current Pricing tabs and your account's eligible rate govern new runs.

| Small run | Result-event calculation | Start | Event subtotal |
| --- | --- | ---: | ---: |
| [Find 5 accounts](../examples/find-creators/README.md) | 5 × $0.00050 | $0.00005 | **$0.00255** |
| [5 retweeters + 5 quote authors](../examples/collect-post-engagement/README.md) | 5 × $0.00050 + 5 × $0.00100 | $0.00005 | **$0.00755** |
| [Read 1 account's origin](../examples/check-account-origin/README.md) | 1 × $0.00050 | $0.00005 | **$0.00055** |
| [Save 20 replies](../examples/collect-replies/README.md) | 20 × $0.00035 | $0.00005 | **$0.00705** |
| [1 email lookup with no match](../examples/email-lookup/README.md) | 1 × $0.00040 | $0.00005 | **$0.00045** |
| 1 successfully matched email/profile result | 1 × $0.00350 | $0.00005 | **$0.00355** |

The last row is a pricing illustration, not a claimed matched result in the demonstration dataset. One email can match multiple profiles, so one input is not necessarily one result fee. Discounts and status-event rules differ by Actor.

## Choose a small first run

1. Read the Actor's current schema and pricing with `fetch-actor-details`.
2. Select a small result limit in the Actor input.
3. Set the run charge cap and timeout separately under `callOptions`.
4. Inspect the completed run's events and results. Use the same Dataset for later sorting, export, or report generation.

The collection examples select a $0.02 or $0.05 cap. Those caps are intentionally above the small calculated samples; they do not promise a particular result count. An empty or unavailable result does not mean the start charge disappears, and some Actors bill completed no-match lookups.

## Current pricing pages

[People Search](https://apify.com/arjun_code/x-twitter-people-search-scraper/pricing) · [Retweeters & Quotes](https://apify.com/arjun_code/x-twitter-retweeters-scraper/pricing) · [Account Origin](https://apify.com/arjun_code/x-twitter-account-origin-scraper/pricing) · [Replies](https://apify.com/arjun_code/x-twitter-replies-scraper/pricing) · [Email Lookup](https://apify.com/arjun_code/x-twitter-email-lookup/pricing)

[Apify event pricing](https://docs.apify.com/actors/monetize/pay-per-event) · [FAQ](faq.md)
