"""Expand the module calls on the X Pathway/Advancement pages into plain wikitext.

argv[1] = lotmwiki dir; argv[2] = 'probe' (print one page) or 'all' (write raw_adv/<slug>.wiki).
"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

API = 'https://lordofthemysteries.fandom.com/api.php'
UA = 'LOTMCraft-reference-map/1.0 (personal mod-dev reference)'
D = Path(sys.argv[1])
mode = sys.argv[2]


def call(params):
    data = urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': '2'}).encode()
    req = urllib.request.Request(API, data=data, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        body = r.read().decode('utf-8')
    if body.lstrip().startswith('<'):
        raise RuntimeError('non-JSON response (likely a bot challenge) - stopping')
    time.sleep(0.6)
    return json.loads(body)


def slug(t):
    return re.sub(r'[^A-Za-z0-9._-]+', '_', t).strip('_')


core = json.loads((D / 'core.json').read_text(encoding='utf-8'))
pages = sorted(t for t in core if t.endswith('/Advancement'))
if mode == 'probe':
    pages = pages[:1]
out = D / 'raw_adv'
out.mkdir(exist_ok=True)
for t in pages:
    src = (D / 'raw' / f'{slug(t)}.wiki').read_text(encoding='utf-8').split('\n', 3)[3]
    r = call({'action': 'expandtemplates', 'title': t, 'text': src, 'prop': 'wikitext'})
    text = r['expandtemplates']['wikitext']
    url = 'https://lordofthemysteries.fandom.com/wiki/' + urllib.parse.quote(t.replace(' ', '_'), safe='/():,\'')
    if mode == 'probe':
        print(t, len(text))
        print(text[:3000])
    else:
        (out / f'{slug(t)}.wiki').write_text(f'TITLE: {t}\nURL: {url}\n\n{text}', encoding='utf-8')
        print(f'{t}: {len(text)} chars')
