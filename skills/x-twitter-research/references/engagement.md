# Engagement & checks

Read this reference only for a matching task. Input names are hints; the current Actor schema is authoritative.

## X (Twitter) Replies Scraper — Comments & Threads

Actor: `arjun_code/x-twitter-replies-scraper`

Collect visible replies and thread context for a post.

Input names: `tweets`, `maxRepliesPerTweet`, `includeSourcePost`, `includeRawReply`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-replies-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-replies-scraper/pricing)

The [worked reply example](https://github.com/arjun-go-go/x-twitter-actors-mcp/tree/main/examples/collect-replies) includes input for 20 replies, five selected source rows, and the actual run record. Reply authors are under `author`; reply counters are under `metrics`; parent relationships are under `in_reply_to`. With `includeSourcePost`, original-post context is under `source_post`. For nested Dataset output, request top-level objects and set `flatten: false`.

## X (Twitter) Retweeters & Quote Tweets Scraper

Actor: `arjun_code/x-twitter-retweeters-scraper`

Export available retweeter profiles, quote-post authors, and visible quote content.

Input names: `tweets`, `resultType`, `maxRetweetersPerTweet`, `maxQuoteUsersPerTweet`, `includeRawUser`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-retweeters-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-retweeters-scraper/pricing)

Small starting input:

```json
{
  "tweets": [
    "https://x.com/SpaceX/status/2099220930589327483"
  ],
  "resultType": "both",
  "maxRetweetersPerTweet": 5,
  "maxQuoteUsersPerTweet": 5
}
```

## X (Twitter) Tweet Engagers & Audience Overlap

Actor: `arjun_code/x-twitter-tweet-engagers`

Collect post-engagement accounts and available audience-overlap information.

Input names: `tweets`, `collectRetweets`, `collectQuoteTweets`, `collectReplies`, `maxUsersPerTypePerTweet`, `minimumTweetsEngaged`, `minimumFollowers`, `verification`, `engagerMatch`, `includeThreadReplies`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-tweet-engagers) · [Current pricing](https://apify.com/arjun_code/x-twitter-tweet-engagers/pricing)

## X (Twitter) Retweet Checker — Bulk Account Check

Actor: `arjun_code/x-twitter-retweet-checker`

Check whether specified accounts retweeted a specified post.

Input names: `tweet`, `accounts`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-retweet-checker) · [Current pricing](https://apify.com/arjun_code/x-twitter-retweet-checker/pricing)

## X (Twitter) Reply Checker — Comment Verifier

Actor: `arjun_code/x-twitter-reply-checker`

Check whether specified accounts replied to a specified post.

Input names: `tweet`, `accounts`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-reply-checker) · [Current pricing](https://apify.com/arjun_code/x-twitter-reply-checker/pricing)

## Choosing and interpreting results

Retweeters exports a list of available participants. Retweet Checker checks specified accounts. Replies and Reply Checker have the corresponding distinction. Quote-post metrics describe the quote itself, not the source post.

For a deduplicated CSV and source-linked report, follow the [post propagation workflow](https://github.com/arjun-go-go/x-twitter-actors-mcp/tree/main/workflows/campaign-propagation). Its account and overlap counts describe the retrieved export; follower totals are not a reach estimate. Reuse a completed Dataset for the report.
