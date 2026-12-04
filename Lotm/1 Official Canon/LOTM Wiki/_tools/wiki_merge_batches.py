"""Merge small batches and write one file list per final batch (batch_NN.txt)."""
import json, sys
from pathlib import Path

D = Path(sys.argv[1])
b = {x['id']: x for x in json.loads((D / 'batches.json').read_text(encoding='utf-8'))}
MERGE = [(1, 2), (7, 8), (9, 16), (6, 18)]
for keep, drop in MERGE:
    b[keep]['titles'] += b[drop]['titles']
    b[keep]['files'] += b[drop]['files']
    b[keep]['bytes'] += b[drop]['bytes']
    if b[keep]['group'] != b[drop]['group']:
        b[keep]['group'] += ' + ' + b[drop]['group']
    del b[drop]
final = []
for n, x in enumerate(sorted(b.values(), key=lambda x: x['id']), 1):
    x['id'] = n
    (D / f'batch_{n:02d}.txt').write_text('\n'.join(x['files']), encoding='utf-8')
    final.append(x)
    print(f"batch {n:2d} {x['group']:<34} pages={len(x['titles']):3d} kb={x['bytes'] // 1024}")
(D / 'batches.json').write_text(json.dumps(final, indent=1, ensure_ascii=False), encoding='utf-8')
