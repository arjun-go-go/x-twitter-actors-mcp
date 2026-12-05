# Monitoring

Read this reference only for a matching task. Input names are hints; the current Actor schema is authoritative.

## X (Twitter) Post Performance & Growth Monitor

Actor: `arjun_code/x-twitter-post-performance-monitor`

Save post-metric snapshots, compare growth over real elapsed time, and optionally send configured alerts.

Input names: `tweets`, `notificationWebhookUrl`, `minimumLikesChange`, `minimumRetweetsChange`, `minimumQuotesChange`, `minimumRepliesChange`, `minimumBookmarksChange`, `minimumViewsChange`, `viewMilestones`, `likeMilestones`, `retweetMilestones`, `quoteMilestones`, `replyMilestones`, `monitorId`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-post-performance-monitor) · [Current pricing](https://apify.com/arjun_code/x-twitter-post-performance-monitor/pricing)

## X (Twitter) Profile Change Monitor & Alerts

Actor: `arjun_code/x-twitter-profile-username-history-monitor`

Monitor profile or username changes and maintain the Actor's recorded history.

Input names: `screenNames`, `userIds`, `notificationWebhookUrl`, `notifyOn`, `maxHistoryVersions`, `includeHistory`, `monitorId`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-profile-username-history-monitor) · [Current pricing](https://apify.com/arjun_code/x-twitter-profile-username-history-monitor/pricing)

## Choosing and interpreting results

A first successful monitoring run establishes a baseline. Later comparisons depend on the same Task/history configuration. Describe the Actor's actual saved history; a one-off run does not create a recurring schedule. Growth calculations use the actual elapsed time between snapshots.

Recurring runs can be configured with Apify Console Tasks and Schedules. The minimal MCP connection in this project performs Actor calls and reads results; scheduling is a separate setup when the user requests it.
