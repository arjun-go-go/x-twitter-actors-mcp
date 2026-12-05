Use `arjun_code/x-twitter-retweeters-scraper` through the Apify MCP connection.

Read the Actor's current input schema, output schema, and pricing. Use this input:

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

Read the completed run's default dataset, checking the same run ID if it is still active. Return these fields where supplied: `status`, `engagement_type`, `tweet_id`, `tweet_url`, `user_id`, `screen_name`, `name`, `followers_count`, `profile_url`, `quote_tweet_id`, `quote_tweet_url`, `quote_text`. Include the run ID and a table or CSV. Report business statuses and messages. Reuse this dataset for subsequent formatting requests.
