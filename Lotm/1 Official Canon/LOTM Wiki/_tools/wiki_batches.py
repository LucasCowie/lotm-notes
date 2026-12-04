"""Split the core pages into agent batches (~TARGET bytes each); pathway pages stay together per pathway."""
import json, re, sys
from pathlib import Path

D = Path(sys.argv[1])
TARGET = 280_000
core = json.loads((D / 'core.json').read_text(encoding='utf-8'))


def slug(t):
    return re.sub(r'[^A-Za-z0-9._-]+', '_', t).strip('_')


units = {}  # (group, unit name) -> [titles]
for t, g in core.items():
    key = (g, t.split('/')[0]) if g == 'Pathways' else (g, t)
    units.setdefault(key, []).append(t)


def size(titles):
    return sum((D / 'raw' / f'{slug(t)}.wiki').stat().st_size for t in titles if (D / 'raw' / f'{slug(t)}.wiki').exists())


batches = []
for g in sorted({k[0] for k in units}):
    cur, cur_size = [], 0
    for (gg, name), titles in sorted(units.items(), key=lambda kv: -size(kv[1])):
        if gg != g:
            continue
        s = size(titles)
        if cur and cur_size + s > TARGET:
            batches.append({'group': g, 'titles': cur, 'bytes': cur_size})
            cur, cur_size = [], 0
        cur += sorted(titles)
        cur_size += s
    if cur:
        batches.append({'group': g, 'titles': cur, 'bytes': cur_size})

for i, b in enumerate(batches, 1):
    b['id'] = i
    b['files'] = [str(D / 'raw' / f'{slug(t)}.wiki') for t in b['titles']]
    print(f"batch {i:2d} {b['group']:<17} pages={len(b['titles']):3d} kb={b['bytes'] // 1024}")
(D / 'batches.json').write_text(json.dumps(batches, indent=1, ensure_ascii=False), encoding='utf-8')
# Plain title list the agents use to decide which wikilinks resolve
(D / 'core_titles.txt').write_text('\n'.join(sorted(core)), encoding='utf-8')
