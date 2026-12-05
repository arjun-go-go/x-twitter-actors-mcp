# Understand an email lookup result

Use your own email address or an input you are authorized to process to check for an available X account association. This public example uses a demonstration address on `example.com` and shows the actual **no-match** response.

[Open the Actor](https://apify.com/arjun_code/x-twitter-email-lookup) · [Current pricing](https://apify.com/arjun_code/x-twitter-email-lookup/pricing) · [Copy-ready agent prompt](prompt.md)

## Input

Paste [input.json](input.json) into the Actor's JSON input editor:

```json
{
  "emails": ["mcp-demo-20261205@example.com"]
}
```

For a real lookup, replace the demonstration input with your own address or one you have permission to process. The Actor also accepts `usernames` for the other direction; fetch its current schema and use an authorized username. Inputs are sent to the publisher's matching service.

## Use it with an agent

After [connecting your agent](../../docs/getting-started.md), use the [prompt](prompt.md) or pass [mcp-call.json](mcp-call.json) to `call-actor`. The recorded call used a 180-second timeout and a $0.02 charge cap. The cap is not the expected fee.

Read the returned run's Dataset using `get-dataset-items`. If it is still running, poll that same run with `get-actor-run` first. Report `status` and `message` before trying to read profile fields.

## Actual no-match response

```json
{
  "status": "not_found",
  "input_type": "email",
  "requested_value": "mcp-demo-20261205@example.com",
  "message": "No associated X account was found for this email address."
}
```

[JSON sample](result.sample.json) · [CSV sample](result.sample.csv) · [Run record](run-summary.json)

Actual run on **December 5, 2026**: `5gHnyUv7wIGHDLebg`, **SUCCEEDED**, 1 status row, **3.040 seconds** of Actor-reported runtime. The lookup completed without an association; no matched profile was returned. The sample is a real MCP result, not a fabricated success example.

## What to expect from other outcomes

When a match exists and the X account is available, a success row can include `screen_name`, `profile_url`, `emails`, and current public profile fields. One email may match multiple profiles. No such match is claimed by this demonstration.

`not_found` means no association was found in the available data. It does not prove that an email address or X account does not exist. An association also does not establish current mailbox ownership, deliverability, or that the address was publicly disclosed.

Both matched results and completed no-match lookups can incur their corresponding event fees, plus the start fee. Check the current Pricing tab. For `lookup_failed`, `account_unavailable`, or `invalid_input`, preserve the Actor's explanation instead of inventing a profile.
