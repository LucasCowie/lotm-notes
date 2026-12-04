"""Strip the tab/HTML scaffolding from the expanded Advancement pages so they are compact text."""
import html, re, sys
from pathlib import Path

D = Path(sys.argv[1]) / 'raw_adv'
for p in sorted(D.glob('*.wiki')):
    t = p.read_text(encoding='utf-8')
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'\[\[File:[^\]]*\]\]', '', t)
    t = re.sub(r'<div class="wds-tabs__tab-label">([^<]*)</div>', r'\n[\1 tab]\n', t)
    t = re.sub(r'<h3>(.*?)</h3>', r'\n#### \1\n', t, flags=re.S)
    t = re.sub(r'<li[^>]*>', '\n- ', t)
    t = re.sub(r'<br\s*/?>|</br>|</p>', '\n', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'__TOC__', '', t)
    t = html.unescape(t)
    t = re.sub(r'[ \t]+\n', '\n', t)
    t = re.sub(r'\n[ \t]+', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    p.write_text(t, encoding='utf-8')
    print(f'{p.name}: {len(t)} chars')
