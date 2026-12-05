# Posts & content

Read this reference only for a matching task. Input names are hints; the current Actor schema is authoritative.

## X (Twitter) Advanced Search Scraper & API

Actor: `arjun_code/x-twitter-advanced-search-scraper`

Find posts using keyword, account, date, media, and engagement search conditions.

Input names: `searchQueries`, `searchMode`, `maxPostsPerQuery`, `language`, `exactPhrase`, `anyWords`, `hashtags`, `cashtags`, `fromUsers`, `toUsers`, `mentionUsers`, `startDate`, `endDate`, `postType`, `mediaType`, `minLikes`, `minRetweets`, `minReplies`, `excludeWords`, `excludeHashtags`, `excludeFromUsers`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-advanced-search-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-advanced-search-scraper/pricing)

## X (Twitter) User Tweets & Replies Scraper

Actor: `arjun_code/x-twitter-user-tweets-scraper`

Export available posts from specified accounts using the Actor's current content and sorting options.

Input names: `collectionMode`, `screenNames`, `userIds`, `maxTweetsPerAccount`, `tweetType`, `includeRetweets`, `mediaType`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-user-tweets-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-user-tweets-scraper/pricing)

## X (Twitter) Tweet Details & Media Downloader

Actor: `arjun_code/x-twitter-media-downloader`

Look up posts by URL or ID, including available article and media data.

Input names: `tweets`, `storeMediaFiles`, `videoQuality`, `imageQuality`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-media-downloader) · [Current pricing](https://apify.com/arjun_code/x-twitter-media-downloader/pricing)

## X (Twitter) Trends Scraper by Country & City

Actor: `arjun_code/x-twitter-trends-scraper`

Get available current X trends by supported country or city.

Input names: `countries`, `cities`, `maxTrendsPerLocation`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-trends-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-trends-scraper/pricing)

## X (Twitter) Scraper — Tweets, Profiles & Lists

Actor: `arjun_code/x-twitter-scraper`

Use the combined X data entry point when its current modes match the requested task.

Input names: `operation`, `searchQueries`, `usernames`, `userIds`, `tweets`, `listIds`, `maxResultsPerInput`, `searchMode`, `postType`, `mediaType`, `language`, `startDate`, `endDate`, `minLikes`, `minRetweets`, `minReplies`, `excludeWords`, `fromUsers`, `mentionUsers`.

[Actor and documentation](https://apify.com/arjun_code/x-twitter-scraper) · [Current pricing](https://apify.com/arjun_code/x-twitter-scraper/pricing)

## Choosing and interpreting results

Use Advanced Search for post-search conditions and User Tweets for an account timeline. Read the current sorting and content-type options instead of assuming that a parameter exists across both Actors. Ask for post details by URL or ID through the details Actor.
