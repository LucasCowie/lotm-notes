"""Check every [[wikilink]] in the LOTM Wiki fact sheets; unlink targets/headings that don't exist.

argv[1] = vault 'LOTM Wiki' dir; argv[2] = 'check' or 'fix'.
"""
import re, sys
from collections import Counter
from pathlib import Path

W = Path(sys.argv[1])
fix = sys.argv[2] == 'fix'
FOLDERS = ['Pathways', 'Sealed Artifacts', 'Mystical Items', 'Beyonder Weapons', 'Terminology', 'Deities',
           'Angel Families', 'Organizations']
files = [p for f in FOLDERS for p in (W / f).glob('*.md')]
vault_root = W.parent.parent
# Anything in the vault counts as a valid target (wiki notes, hub notes, code-graph notes)
all_notes = {p.stem for p in vault_root.rglob('*.md')}
headings = {}
for p in files:
    headings[p.stem] = {re.sub(r'\s+', ' ', h.strip()) for h in re.findall(r'^#{1,6}\s+(.+)$', p.read_text(encoding='utf-8'), re.M)}

# Target and heading stop at '\' too, so a table-escaped alias '[[T\|A]]' parses as target T, alias '\|A'
LINK = re.compile(r'(!?)\[\[([^\]|#\\]*)(#[^\]|\\]*)?(\\?\|[^\]]*)?\]\]')
TABLE_LINK = re.compile(r'\[\[([^\]|\\]*)\|([^\]]*)\]\]')
bad_targets, bad_heads = Counter(), Counter()
changed = 0
for p in files:
    text = p.read_text(encoding='utf-8')

    def repl(m):
        bang, target, head, alias = m.group(1), m.group(2).strip(), m.group(3), m.group(4)
        sep = '\\|' if alias and alias.startswith('\\') else '|'
        alias_text = alias.lstrip('\\')[1:] if alias else None
        shown = alias_text if alias else (target + (head or '')).replace('#', ' ')
        if target and target not in all_notes:
            bad_targets[target] += 1
            return shown
        if head and target in headings:
            h = re.sub(r'\s+', ' ', head[1:].strip())
            if h not in headings[target]:
                bad_heads[f'{target}#{h}'] += 1
                # keep the link to the note, drop the broken heading
                return f'{bang}[[{target}{sep}{alias_text if alias else h}]]'
        return m.group(0)

    new = LINK.sub(repl, text)
    # Inside table rows an alias pipe must be escaped or it splits the cell
    new = '\n'.join(TABLE_LINK.sub(r'[[\1\\|\2]]', ln) if ln.lstrip().startswith('|') else ln
                    for ln in new.split('\n'))
    if new != text:
        changed += 1
        if fix:
            p.write_text(new, encoding='utf-8')

print(f'notes scanned: {len(files)}; notes with broken links: {changed}')
print(f'broken targets: {sum(bad_targets.values())} ({len(bad_targets)} distinct)')
for t, n in bad_targets.most_common(25):
    print(f'  {n:3d}  {t}')
print(f'broken headings: {sum(bad_heads.values())} ({len(bad_heads)} distinct)')
for t, n in bad_heads.most_common(15):
    print(f'  {n:3d}  {t}')
print('FIXED' if fix else 'check only')
