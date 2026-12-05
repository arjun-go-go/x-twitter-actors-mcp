# Fresh-data workflow prompt

```text
Use x-twitter-research and arjun_code/x-twitter-people-search-scraper to
create a research shortlist for "AI researcher".
Read the current input/output schema and pricing. Start at most one run
with searchQueries ["AI researcher"], maxUsersPerQuery 5, timeout 180,
and maxTotalChargeUsd 0.02. Read the completed run's Dataset.

Save shortlist.csv with user_id, screen_name, name, description,
followers_count, is_blue_verified, and profile_url. Sort the selected
rows by the observed follower count.
Write report.md with a source-linked table and concise review guidance.
Distinguish organizations/brands from individual creators only when the
source supports it; otherwise leave the type for review. Do not invent
contact details, engagement rates, or suitability scores.
Save the actual Actor, Run ID, Dataset ID, collection time, and input in
sources.json. Preserve empty, partial, or failed statuses.
Reuse that Dataset for follow-up formatting instead of collecting again.
If local file creation is unavailable, return CSV text and Markdown.
```
