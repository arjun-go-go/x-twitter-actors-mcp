# Prompt used for the recorded Codex run

```text
Use the installed x-twitter-research Skill to find up to 3 public X accounts for the query "AI researcher". Choose the suitable Actor from the Skill's collection yourself. Use the connected Apify MCP tools to inspect its current input/output schema and pricing, start at most one small Actor run (at most 3 saved profiles, timeout 180 seconds, maxTotalChargeUsd 0.05), and read that run's dataset. Save a UTF-8 CSV file at output/creators.csv with user_id, screen_name, followers_count, and profile_url, and save the same selected source rows as output/creators.json. Save output/run.json containing the selected Actor, run ID, dataset ID, status, and row count. Give a short final summary with those IDs and the output file paths. Do not substitute the repository's earlier samples for a new Actor run. This task authorizes that one small paid Actor call. Credentials are already handled by the MCP connection; never print or save their values.
```
