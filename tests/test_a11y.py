#!/usr/bin/env python3
"""Generoidun käyttöliittymän saavutettavuussopimukset."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    errors = []
    pages = list((ROOT / 'kurssi').glob('tunti-*/index.html'))
    for page in pages:
        text = page.read_text(encoding='utf-8')
        if 'role="tablist"' not in text or 'role="tab"' not in text or 'role="tabpanel"' not in text:
            errors.append(f'{page.relative_to(ROOT)}: välilehtiroolit puuttuvat')
        if 'aria-selected=' not in text or 'aria-controls=' not in text:
            errors.append(f'{page.relative_to(ROOT)}: välilehtien ARIA-tila puuttuu')
    js = (ROOT / 'assets' / 'practice.js').read_text(encoding='utf-8')
    for required in ('aria-live', "p.htmlFor=ta.id", "role','status"):
        if required not in js:
            errors.append(f'practice.js: {required!r} puuttuu')
    site_js = (ROOT / 'assets' / 'site.js').read_text(encoding='utf-8')
    for key in ('ArrowRight', 'ArrowLeft', "e.key==='Home'", "e.key==='End'"):
        if key not in site_js:
            errors.append(f'site.js: välilehtinäppäin {key} puuttuu')
    startti_pages = [
        ROOT / 'startti' / 'index.html',
        ROOT / 'luokka' / 'startti' / 'index.html',
        ROOT / 'opettaja' / 'startti' / 'index.html',
    ]
    for page in startti_pages:
        text = page.read_text(encoding='utf-8')
        if 'aria-label="AI-startin näkymä"' not in text:
            errors.append(f'{page.relative_to(ROOT)}: näkymän navigaation nimi puuttuu')
        ids = set(re.findall(r'id="([^"]+)"', text))
        for refs in re.findall(r'aria-labelledby="([^"]+)"', text):
            for ref in refs.split():
                if ref not in ids:
                    errors.append(f'{page.relative_to(ROOT)}: aria-labelledby-kohde {ref!r} puuttuu')
        for svg in re.findall(r'<svg\b[^>]*role="img"[^>]*>.*?</svg>', text, re.S):
            if '<title>' not in svg:
                errors.append(f'{page.relative_to(ROOT)}: informatiivisen dia-SVG:n title puuttuu')
    practice_js = (ROOT / 'assets' / 'practice.js').read_text(encoding='utf-8')
    for hook in ('initStarttiPractice', 'data-practice-lid', 'starttiTaskSets'):
        corpus = practice_js + site_js
        if hook not in corpus:
            errors.append(f'AI-startin harjoitusten saavutettava alustus puuttuu: {hook}')
    if errors:
        print(*errors, sep='\n')
        return 1
    print('OK: tabit, live-palautteet ja reflektiolabelit')
    return 0


if __name__ == '__main__':
    sys.exit(main())
