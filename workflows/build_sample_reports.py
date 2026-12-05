"""Build the two documented reports from this repository's existing samples.

Standard library only. No network requests or Actor runs.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / 'workflows'


def load_example(name):
    folder = ROOT / 'examples' / name
    rows = json.loads((folder / 'result.sample.json').read_text(encoding='utf-8'))
    record = json.loads((folder / 'run-summary.json').read_text(encoding='utf-8'))
    return rows, record, folder


def save_csv(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def save_text(path, text):
    path.write_text(text.rstrip() + '\n', encoding='utf-8')


def source_record(folder, source_name, record, rows):
    data = {
        'actor': record['actor'], 'run_id': record['run_id'],
        'dataset_id': record['dataset_id'], 'collected_at': record['finished_at'],
        'source_json': '../../examples/' + source_name + '/result.sample.json',
        'run_record': '../../examples/' + source_name + '/run-summary.json',
        'source_rows': len(rows), 'new_actor_runs_for_report': 0,
        'processing': 'Derived locally from the source sample; source values are preserved.',
    }
    save_text(folder / 'sources.json', json.dumps(data, ensure_ascii=False, indent=2))


def creator_report():
    source_name = 'find-creators'
    rows, record, source = load_example(source_name)
    folder = WORKFLOWS / 'creator-research'
    folder.mkdir(exist_ok=True)
    selected = sorted((row for row in rows if row['status'] == 'success'), key=lambda row: row['followers_count'], reverse=True)
    fields = ['user_id', 'screen_name', 'name', 'description', 'followers_count', 'is_blue_verified', 'profile_url']
    save_csv(folder / 'shortlist.csv', fields, [{key: row[key] for key in fields} for row in selected])
    lines = [
        '# AI account research shortlist', '',
        f"Source query: `AI researcher`. Collected: `{record['finished_at']}`.",
        f"Run: `{record['run_id']}`. Selected accounts: **{len(selected)}**.", '',
        '## Review list', '',
        '| Account | Followers in source snapshot | Profile bio excerpt |',
        '| --- | ---: | --- |',
    ]
    for row in selected:
        bio = row['description'].replace('\n', ' ').replace('|', '\\|')
        excerpt = bio[:125] + ('…' if len(bio) > 125 else '')
        lines.append(f"| [{row['screen_name']}]({row['profile_url']}) | {row['followers_count']:,} | {excerpt} |")
    lines += [
        '', '## How to use the list', '',
        'The rows are sorted by the follower counts in the source snapshot. Review each bio and linked profile for subject fit before selecting collaboration or content-research candidates.', '',
        'This search returned research organizations and brands as well as account names. The list does not classify every row as an individual creator. Blue verification is retained as a source field in the CSV.', '',
        'The bios and counts are collected fields; the review guidance is editorial. This shortlist contains no inferred email addresses, engagement-rate estimates, or contact recommendations.', '',
        'Files: [shortlist.csv](shortlist.csv), [source record](sources.json).',
    ]
    save_text(folder / 'report.md', '\n'.join(lines))
    (folder / 'input.json').write_bytes((source / 'input.json').read_bytes())
    source_record(folder, source_name, record, rows)
    return {'workflow': 'creator-research', 'source_rows': len(rows), 'exported_accounts': len(selected)}


def campaign_report():
    source_name = 'collect-post-engagement'
    rows, record, source = load_example(source_name)
    folder = WORKFLOWS / 'campaign-propagation'
    folder.mkdir(exist_ok=True)
    selected = [row for row in rows if row['status'] == 'success']
    counts = Counter(row['engagement_type'] for row in selected)
    retweeters = {row['user_id'] for row in selected if row['engagement_type'] == 'retweet'}
    quote_authors = {row['user_id'] for row in selected if row['engagement_type'] == 'quote'}
    profiles = {}
    for row in selected:
        entry = profiles.setdefault(row['user_id'], {
            'user_id': row['user_id'], 'screen_name': row['screen_name'],
            'followers_count': row['followers_count'], 'profile_url': row['profile_url'],
            'types': set(), 'quote_urls': [],
        })
        entry['types'].add(row['engagement_type'])
        if row.get('quote_tweet_url'):
            entry['quote_urls'].append(row['quote_tweet_url'])
    ordered = sorted(profiles.values(), key=lambda row: row['followers_count'], reverse=True)
    fields = ['user_id', 'screen_name', 'engagement_types', 'followers_count', 'profile_url', 'quote_tweet_urls']
    exported = [{
        'user_id': row['user_id'], 'screen_name': row['screen_name'],
        'engagement_types': ';'.join(sorted(row['types'])), 'followers_count': row['followers_count'],
        'profile_url': row['profile_url'], 'quote_tweet_urls': ';'.join(row['quote_urls']),
    } for row in ordered]
    save_csv(folder / 'participants.csv', fields, exported)
    lines = [
        '# Post propagation: participant sample', '',
        f"Post: {selected[0]['tweet_url']}",
        f"Collected: `{record['finished_at']}`. Run: `{record['run_id']}`.", '',
        '## Export counts', '',
        f"- Retweeter rows: **{counts['retweet']}**.",
        f"- Quote-author rows: **{counts['quote']}**.",
        f"- Unique account IDs across both: **{len(profiles)}**.",
        f"- Account IDs appearing in both groups in this sample: **{len(retweeters & quote_authors)}**.", '',
        'The input requested at most five profiles of each type. These counts describe this export, not the post’s complete audience.', '',
        '## Accounts to review', '',
        '| Account | Observed interaction | Followers in source snapshot |',
        '| --- | --- | ---: |',
    ]
    for row in ordered[:5]:
        lines.append(f"| [{row['screen_name']}]({row['profile_url']}) | {', '.join(sorted(row['types']))} | {row['followers_count']:,} |")
    lines += ['', '## Quote excerpts', '']
    for row in selected:
        if row['engagement_type'] == 'quote':
            text = row.get('quote_text', '').replace('\n', ' ').replace('[', '\\[').replace(']', '\\]')
            words = text.split()
            excerpt = ' '.join(words[:14]) + ('…' if len(words) > 14 else '')
            lines.append(f"- [{row['screen_name']}]({row['quote_tweet_url']}): {excerpt}")
    lines += [
        '', '## Interpretation', '',
        'Use the account IDs to deduplicate participants, the interaction types to separate retweets from quotes, and the quote links to review the source context. The quoted words are source excerpts; no sentiment score is assigned.', '',
        'Follower counts describe the individual profiles. Adding them does not measure campaign reach: audiences can overlap, and follower totals do not show who saw this post. Replies and conversions are outside this source sample.', '',
        'Files: [participants.csv](participants.csv), [source record](sources.json).',
    ]
    save_text(folder / 'report.md', '\n'.join(lines))
    (folder / 'input.json').write_bytes((source / 'input.json').read_bytes())
    source_record(folder, source_name, record, rows)
    return {'workflow': 'campaign-propagation', 'source_rows': len(rows), 'unique_accounts': len(profiles), 'retweeters': len(retweeters), 'quote_authors': len(quote_authors)}


if __name__ == '__main__':
    print(json.dumps({'reports': [creator_report(), campaign_report()], 'new_actor_runs': 0}))
