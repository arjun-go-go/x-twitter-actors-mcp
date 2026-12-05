Use `arjun_code/x-twitter-people-search-scraper` through the Apify MCP connection.

Read the Actor's current input schema, output schema, and pricing. Use this input:

```json
{
  "searchQueries": [
    "AI researcher"
  ],
  "maxUsersPerQuery": 5
}
```

Read the completed run's default dataset, checking the same run ID if it is still active. Return these fields where supplied: `status`, `search_query`, `user_id`, `screen_name`, `name`, `description`, `followers_count`, `verified`, `is_blue_verified`, `profile_url`. Include the run ID and a table or CSV. Report business statuses and messages. Reuse this dataset for subsequent formatting requests.
