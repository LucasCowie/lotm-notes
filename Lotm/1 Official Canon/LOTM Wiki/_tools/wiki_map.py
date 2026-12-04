"""Build the LOTM Wiki map: index notes for every article and the hub note.

argv[1] = scratchpad lotmwiki dir (index.json, core.json), argv[2] = vault 'LOTM Wiki' dir.
Titles with a fact-sheet note become [[wikilinks]]; everything else links to the wiki page.
"""
import json, re, sys
from collections import defaultdict
from datetime import date
from pathlib import Path

D, W = Path(sys.argv[1]), Path(sys.argv[2])
index = json.loads((D / 'index.json').read_text(encoding='utf-8'))
core = json.loads((D / 'core.json').read_text(encoding='utf-8'))
FOLDERS = ['Pathways', 'Sealed Artifacts', 'Mystical Items', 'Beyonder Weapons', 'Terminology', 'Deities',
           'Angel Families', 'Organizations']


def note_name(title):
    base = title.split('/')[0] if core.get(title) == 'Pathways' else title
    return re.sub(r'[\\/:*?"<>|#^\[\]]', '-', base)


notes = {p.stem: p for f in FOLDERS for p in (W / f).glob('*.md')}


def entry(title):
    n = note_name(title)
    if n in notes:
        return f'[[{n}]]' if n == title else f'[[{n}|{title}]]'
    return f"[{title}]({index[title]['url']})"


SEQ_LEVEL = ['Angel', 'Saint', 'Mid Sequence', 'Low Sequence', 'Ordinary People']


def char_meta(cats):
    paths = sorted({c.removesuffix(' Pathway Beyonders') for c in cats if c.endswith(' Pathway Beyonders')})
    level = next((lv for lv in SEQ_LEVEL for c in cats if c.endswith(lv)), '')
    bits = []
    if paths:
        bits.append(', '.join(paths))
    if level:
        bits.append(level)
    return ' · '.join(bits)


LOC_HINTS = ('Cities', 'Countries', 'Continents', 'Locations', 'Regions', 'Islands', 'Buildings', 'Places', 'Seas')
buckets = defaultdict(list)
for t, e in index.items():
    cats = set(e['cats'])
    if t in core:
        g = core[t]
        if g == 'Pathways' and '/' in t:
            continue  # subpages are merged into the pathway note
        buckets[g].append((t, ''))
    elif cats & {'Human', 'Males', 'Females', 'Book One Characters', 'Book Two Characters', 'Character Lists'} \
            or any(c.endswith('Pathway Beyonders') for c in cats):
        buckets['Characters'].append((t, char_meta(cats)))
    elif any(c.endswith(LOC_HINTS) for c in cats):
        buckets['Locations'].append((t, ''))
    elif cats & {'Events'}:
        buckets['Events'].append((t, ''))
    elif cats & {'Episodes', 'Volumes', 'Chapters'} or any('Volume' in c or 'Chapter' in c for c in cats):
        buckets['Books & Chapters'].append((t, ''))
    else:
        buckets['Other'].append((t, ''))

(W / 'Index').mkdir(parents=True, exist_ok=True)
today = date.today().isoformat()
order = FOLDERS + ['Characters', 'Locations', 'Events', 'Books & Chapters', 'Other']
for b in order:
    items = sorted(buckets.get(b, []), key=lambda x: x[0].lower())
    lines = [f'---\ntags: [lotm-wiki, lotm/index]\nupdated: {today}\n---',
             f'# {b} (index)', '',
             f'{len(items)} articles. Linked notes are fact sheets in this vault; plain links go to the live wiki page.',
             'Back to [[LOTM Wiki Map]].', '']
    letter = None
    for t, meta in items:
        first = t[0].upper() if t[0].isalpha() else '#'
        if first != letter:
            letter = first
            lines += ['', f'## {letter}']
        lines.append(f'- {entry(t)}' + (f' — {meta}' if meta else ''))
    (W / 'Index' / f'{b}.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

# Pathway overview table from the agents' pathway notes (Sequences table rows "| 9 | Name |" / "| 0 | Name |")
rows = []
extra = [p.stem for p in sorted((W / 'Pathways').glob('*.md')) if not p.stem.endswith(' Pathway')]
for p in sorted((W / 'Pathways').glob('*.md')):
    if not p.stem.endswith(' Pathway'):
        continue
    text = p.read_text(encoding='utf-8')
    seq = {}
    for m in re.finditer(r'^\|\s*(?:Seq(?:uence)?\s*)?(\d)\s*\|\s*([^|]+?)\s*\|', text, re.M):
        seq.setdefault(m.group(1), m.group(2).replace('[[', '').replace(']]', ''))
    note = ' (non-canon joke pathway)' if p.stem == 'Teacher Pathway' else ''
    rows.append(f"| [[{p.stem}]]{note} | {seq.get('9', '?')} | {seq.get('0', '?')} |")

counts = {b: len(buckets.get(b, [])) for b in order}
written = {f: len(list((W / f).glob('*.md'))) for f in FOLDERS}
hub = f"""---
tags: [lotm-wiki, hub]
updated: {today}
source: "https://lordofthemysteries.fandom.com/wiki/Lord_of_Mysteries_Wiki"
---

# LOTM Wiki Map

A map of the official *Lord of the Mysteries* wiki ({len(index)} articles), built {today} for LOTMCraft canon lookups.
The fact sheets are written in my own words from the wiki (CC BY-SA), and each one links to its source page.
Pages without a fact sheet are listed in the indexes with a link to the live wiki.

**Lookup order:** pathway, Sequence, ability, potion or ritual → `Pathways/`. Artifact → `Sealed Artifacts/`,
`Mystical Items/` or `Beyonder Weapons/`. A concept (Acting, Spirituality, Uniqueness, …) → `Terminology/`.
A god or angel → `Deities/` or `Angel Families/`. A faction → `Organizations/`. Anything else → the indexes below,
then the live wiki.

## Fact-sheet groups
""" + '\n'.join(f'- [[Index/{f}|{f}]]: {written[f]} notes' for f in FOLDERS) + """

## Index only (links to the live wiki)
""" + '\n'.join(f'- [[Index/{b}|{b}]]: {counts[b]} articles' for b in order[len(FOLDERS):]) + """

## Pathways
Each pathway note has every Sequence (9 → 0) with its abilities, plus the potion formula, ritual, acting method
and backlash wherever the wiki gives them. Each Sequence has its own heading, e.g. `[[Fool Pathway#Sequence 9 - Seer]]`.
Pathway reference notes: """ + ', '.join(f'[[{e}]]' for e in extra) + """

| Pathway | Sequence 9 | Sequence 0 |
|---|---|---|
""" + '\n'.join(rows) + """

## Related
- [[LOTMCraft Codebase Map]]: the mod's code graph, so canon here can be compared with the implementation.
"""
(W / 'LOTM Wiki Map.md').write_text(hub, encoding='utf-8')
print('written notes per folder:', written)
print('index buckets:', counts)
missing = sorted({note_name(t) for t in core} - set(notes))
print(f'core pages without a note: {len(missing)}')
for m in missing[:60]:
    print('  -', m)
