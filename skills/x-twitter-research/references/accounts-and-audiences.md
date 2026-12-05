# Accounts & audiences

Read this reference only for a matching task. Input names are hints; the current Actor schema is authoritative.

## X (Twitter) People Search Scraper – Find X Users

Actor: `arjun_code/x-twitter-people-search-scraper`

Find public X accounts by topic, profession, name, or keyword; optionally filter the saved profiles.

Input names: `searchQueries`, `maxUsersPerQuery`, `minFollowers`, `maxFollowers`, `minTweets`, `verification`, `visibility`, `requireWebsite`, `locationKeywords`, `createdAfter`, `createdBefore`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-people-search-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-people-search-scraper/pricing)

Small starting input:

```json
{
  "searchQueries": [
    "AI researcher"
  ],
  "maxUsersPerQuery": 5
}
```

For a CSV and source-linked review memo, follow the [creator/account research workflow](https://github.com/arjun-go-go/x-twitter-actors-mcp/tree/main/workflows/creator-research). It separates collected profile values from review guidance and preserves the Run/Dataset IDs.

## X (Twitter) Similar Accounts Finder — No Login

Actor: `arjun_code/x-twitter-similar-accounts-finder`

Find accounts X recommends as similar to an existing account.

Input names: `usernames`, `maxResultsPerUser`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-similar-accounts-finder) · [Current pricing](https://apify.com/arjun_code/x-twitter-similar-accounts-finder/pricing)

## X Followers & Following Scraper — At Scale

Actor: `arjun_code/x-twitter-followers-followings-scraper`

Export available followers or following profiles for specified accounts.

Input names: `screenNames`, `userIds`, `relationshipType`, `maxItemsPerUser`, `verification`, `visibility`, `minFollowers`, `maxFollowers`, `minTweets`, `maxProfilesScannedPerUser`, `includeRawUser`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-followers-followings-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/pricing)

Small starting input:

```json
{
  "screenNames": [
    "OpenAI"
  ],
  "relationshipType": "followers",
  "maxItemsPerUser": 10
}
```

## X (Twitter) Mutual Follow & Relationship Checker

Actor: `arjun_code/x-twitter-follow-relationship-checker`

Check mutual, one-way, or no-follow relationships between two accounts.

Input names: `firstAccount`, `secondAccount`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-follow-relationship-checker) · [Current pricing](https://apify.com/arjun_code/x-twitter-follow-relationship-checker/pricing)

## X / Twitter Account Origin Intelligence

Actor: `arjun_code/x-twitter-account-origin-scraper`

Read X-reported account-region, source, and username-change indicators.

Input names: `screenNames`, `userIds`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-account-origin-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-account-origin-scraper/pricing)

Small starting input: `{"screenNames":["https://x.com/apify"]}`. [Real account-origin example and run record](https://github.com/arjun-go-go/x-twitter-actors-mcp/tree/main/examples/check-account-origin).

## X (Twitter) Email Lookup & Profile Finder

Actor: `arjun_code/x-twitter-email-lookup`

Look up available username-email associations in either direction for record matching.

Input names: `usernames`, `emails`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-email-lookup) · [Current pricing](https://apify.com/arjun_code/x-twitter-email-lookup/pricing)

Use your own input or one you have permission to process. A demonstration input is `{"emails":["mcp-demo-20261205@example.com"]}`. The [real no-match example](https://github.com/arjun-go-go/x-twitter-actors-mcp/tree/main/examples/email-lookup) shows how to preserve `status` and `message` when no association is found; it does not claim a successful profile match.

## X (Twitter) Affiliates & Creator Subscriptions

Actor: `arjun_code/x-twitter-affiliates-subscriptions`

Collect available affiliated accounts and creator-subscription information.

Input names: `collectionType`, `accounts`, `maxResultsPerAccount`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-affiliates-subscriptions) · [Current pricing](https://apify.com/arjun_code/x-twitter-affiliates-subscriptions/pricing)

## Choosing and interpreting results

Choose People Search for account discovery; Followers / Following for a known account's audience; and Relationship Checker for a specific pair. Account-origin signals do not establish a person's actual residence or identity. Email associations are not an assertion that an address is current or verified.
