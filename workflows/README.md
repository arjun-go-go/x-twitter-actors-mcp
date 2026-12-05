# Complete workflows: from collected data to a deliverable

These workflows turn the repository's existing real results into a CSV and a readable report. You can inspect the completed artifacts immediately, reproduce them locally, or use an MCP prompt to collect fresh data in your own account.

| Goal | Deliverables | Source |
| --- | --- | --- |
| [Creator/account research shortlist](creator-research/README.md) | Five-account CSV and a profile-review report | People Search |
| [Post propagation report](campaign-propagation/README.md) | Deduplicated participant CSV and retweet/quote report | Retweeters & Quotes |

## Rebuild the included samples

From the repository root, with Python 3.8 or newer:

```bash
python workflows/build_sample_reports.py
```

The script uses only Python's standard library and the checked-in sample JSON. It writes the two workflows' CSV, report, input copy, and source records. **It makes no network requests and starts no Actor runs.**

## Use fresh data

Connect a [supported client](../docs/clients/README.md), review the Actor's pricing, and use the selected workflow's prompt and input. That path starts a new paid collection. Ask the agent to keep the new Run/Dataset IDs and collection time with its outputs, then reuse the same Dataset for further analysis.

The reports keep collected values separate from derived counts and review guidance. A sample shortlist is not a verified list of individual creators; a capped participant export is not an estimate of total reach.

[Cost examples](../docs/pricing.md) · [FAQ](../docs/faq.md)
