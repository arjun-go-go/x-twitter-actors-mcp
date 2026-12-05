# Check an X account's reported country and username changes

Enter an X profile link and export the country or region, app/source label, and username-change information that X makes available.

[Try the public Task](https://apify.com/arjun_code/x-twitter-account-origin-scraper/examples/find-x-account-origin-from-profile-url) · [Current pricing](https://apify.com/arjun_code/x-twitter-account-origin-scraper/pricing) · [Copy-ready agent prompt](prompt.md)

## Input

The public Task's preset matches [input.json](input.json):

```json
{
  "screenNames": ["https://x.com/apify"]
}
```

The Actor also accepts `userIds`. Fetch its current schema before changing the input. This example uses a batch Run so the results can be exported from a Dataset.

## Use it with an agent

After [connecting your agent](../../docs/getting-started.md), use the [prompt](prompt.md) or pass [mcp-call.json](mcp-call.json) to `call-actor`. That starts a new run with the input above, a 180-second timeout, and a $0.02 charge cap. The cap is not a price quote.

If needed, poll the returned run ID with `get-actor-run`. Read its own Dataset through `get-dataset-items`; do not use the historical sample's dataset ID for a fresh lookup.

## Real result

| Account | X-reported country/region | App/source | Username changes |
| --- | --- | --- | ---: |
| [apify](https://x.com/apify) | Czechia | Web | 3 |

The sample also includes account creation time, the last reported username-change time, and the profile URL. These are selected fields; the Actor can return additional profile information.

[JSON sample](result.sample.json) · [CSV sample](result.sample.csv) · [Run record](run-summary.json)

This snapshot was collected on **November 27, 2026** in run `gkeBJYSk3VRsXgsdx`: `SUCCEEDED`, 1 result, **6.269 seconds** of Actor-reported runtime. On December 5 we re-read the existing run and Dataset through MCP and checked the current input schema and pricing. This reused the earlier build's run; it is not a new test of today's default build.

## Interpret the fields

- `account_based_in` is X's account-level country or region signal. It is not proof of a person's nationality or current residence.
- `location` is the account owner's self-written profile location and can differ.
- `username_changes_count` and `username_last_changed_at` describe the available change indicators, not a complete list of past usernames.
- Preserve missing values and business-status rows. A successful Run does not guarantee origin information exists for every account.

Use the native `user_id` or `profile_url` to join this account context to an audience export. Review current pricing before running the public Task under your account.
