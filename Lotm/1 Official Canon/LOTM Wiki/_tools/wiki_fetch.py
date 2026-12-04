"""Fetch the LOTM fandom wiki article index and the wikitext of the mod-relevant core pages.

Writes into OUT (passed as argv[1]):
  index.json  - {title: {"cats": [...], "url": ...}} for every non-redirect article
  core.json   - {title: group} for the pages that get fact-sheet notes
  raw/<slug>.wiki - wikitext of each core page (first two lines: TITLE / URL)
"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

API = 'https://lordofthemysteries.fandom.com/api.php'
WIKI = 'https://lordofthemysteries.fandom.com/wiki/'
UA = 'LOTMCraft-reference-map/1.0 (personal mod-dev reference)'
OUT = Path(sys.argv[1])
(OUT / 'raw').mkdir(parents=True, exist_ok=True)


def call(params):
    params = {**params, 'format': 'json', 'formatversion': '2'}
    req = urllib.request.Request(API + '?' + urllib.parse.urlencode(params), headers={'User-Agent': UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read().decode('utf-8')
            if body.lstrip().startswith('<'):
                raise RuntimeError('non-JSON response (likely a bot challenge) - stopping')
            time.sleep(0.5)
            return json.loads(body)
        except RuntimeError:
            raise
        except Exception as e:
            print(f'  retry {attempt + 1}: {e}')
            time.sleep(3 * (attempt + 1))
    raise RuntimeError('API unreachable')


def url(title):
    return WIKI + urllib.parse.quote(title.replace(' ', '_'), safe='/():,\'')


def slug(title):
    return re.sub(r'[^A-Za-z0-9._-]+', '_', title).strip('_')


# 1. Every article (ns 0, no redirects) with its visible categories
index, cont = {}, {}
while True:
    r = call({'action': 'query', 'generator': 'allpages', 'gapnamespace': 0, 'gapfilterredir': 'nonredirects',
              'gaplimit': 50, 'prop': 'categories', 'cllimit': 'max', 'clshow': '!hidden', **cont})
    for p in r.get('query', {}).get('pages', []):
        e = index.setdefault(p['title'], {'cats': [], 'url': url(p['title'])})
        e['cats'] += [c['title'].removeprefix('Category:') for c in p.get('categories', [])]
    if 'continue' not in r:
        break
    cont = r['continue']
print(f'index: {len(index)} articles')
(OUT / 'index.json').write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding='utf-8')

# 2. Core set
GROUP_CATS = {
    'Sealed Artifacts': 'Sealed Artifacts', 'Mystical Items': 'Mystical Items', 'Beyonder Weapon': 'Beyonder Weapons',
    'Terminology': 'Terminology', 'Gods': 'Deities', 'Above the Sequence': 'Deities', 'Angel Families': 'Angel Families',
    'Secret Organizations': 'Organizations', 'Uniqueness': 'Terminology', 'Ritual': 'Terminology', 'Pathways': 'Pathways',
}
core = {}
for t, e in index.items():
    cats = set(e['cats'])
    if cats & {'Pathway/Abilities', 'Pathway/Advancement', 'Pathway/Misc'}:
        core[t] = 'Pathways'
        base = t.rsplit('/', 1)[0]
        if base in index:
            core[base] = 'Pathways'
for t, e in index.items():
    if t in core:
        continue
    for c in e['cats']:
        if c in GROUP_CATS:
            core[t] = GROUP_CATS[c]
            break
print(f'core: {len(core)} pages')
(OUT / 'core.json').write_text(json.dumps(core, indent=1, ensure_ascii=False), encoding='utf-8')

# 3. Wikitext for the core pages, 50 titles per request
titles = sorted(core)
for i in range(0, len(titles), 50):
    batch = titles[i:i + 50]
    r = call({'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main', 'titles': '|'.join(batch)})
    for p in r['query']['pages']:
        if 'revisions' not in p:
            continue
        text = p['revisions'][0]['slots']['main']['content']
        (OUT / 'raw' / f"{slug(p['title'])}.wiki").write_text(f"TITLE: {p['title']}\nURL: {url(p['title'])}\n\n{text}", encoding='utf-8')
    print(f'  wikitext {min(i + 50, len(titles))}/{len(titles)}')
print('done')
