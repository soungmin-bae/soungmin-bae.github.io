"""Validate generated website links, content and the public artifact boundary."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
PAGES = ['index', 'research', 'publications', 'talks', 'software', 'background', 'funding', 'contact']

class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.h1 = 0
        self.active = 0
        self.classes = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, f'Duplicate id: {a["id"]}'
            self.ids.add(a['id'])
        self.h1 += tag == 'h1'
        self.active += a.get('aria-current') == 'page'
        self.classes.extend(a.get('class', '').split())
        for key in ('href', 'src'):
            if key in a:
                self.links.append(a[key])
        if tag == 'img':
            assert a.get('alt'), 'Missing image alt'

files = {p.name: p for p in DIST.glob('*.html')}
docs = {name: Document(p.read_text()) for name, p in files.items()}
assert set(files) == {p + '.html' for p in PAGES} | {'ssmt-study.html'}
for name, doc in docs.items():
    text = files[name].read_text()
    assert doc.h1 == 1 and doc.active == 1, f'{name}: heading/active navigation'
    assert '{{' not in text and '↗' not in text and 'Personal website · Draft' not in text
    for href in doc.links:
        url = urlsplit(href)
        if url.scheme or url.netloc:
            continue
        target = (DIST / unquote(url.path)) if url.path else files[name]
        assert target.exists() and target.is_file(), f'{name}: missing {href}'
        if url.fragment:
            assert target.name in docs and unquote(url.fragment) in docs[target.name].ids, f'{name}: missing anchor {href}'

pubs = json.loads((ROOT / 'data/publications.json').read_text())
pubdoc = docs['publications.html']
assert pubdoc.classes.count('paper') == len(pubs) == 31
assert pubdoc.classes.count('highlighted-paper') == 5
assert pubdoc.classes.count('author-self') == 36
highlights = json.loads((ROOT / 'data/highlights.json').read_text())
expected_roles = sum(p['soungmin_corresponding'] for p in pubs)
expected_roles += sum(next(p for p in pubs if p['doi'] == h['doi'])['soungmin_corresponding'] for h in highlights)
assert pubdoc.classes.count('corresponding-marker') == expected_roles
assert docs['talks.html'].classes.count('talk') == len(json.loads((ROOT / 'data/talks.json').read_text()))
assert docs['software.html'].classes.count('software-project') == 3
for name in ['index.html', 'contact.html']:
    assert 'mailto:soungminbae@gmail.com' in docs[name].links
    assert 'mailto:bae.soungmin.i8@f.gifu-u.ac.jp' in docs[name].links
allowed = set(files) | {'style.css', 'ssmt-study.css', 'app.js', 'assets/portrait.webp', '.nojekyll', 'robots.txt', 'sitemap.xml'}
actual = {str(p.relative_to(DIST)) for p in DIST.rglob('*') if p.is_file()}
assert actual == allowed, f'Unexpected or missing deployment files: {actual ^ allowed}'
print('Validated 8 pages + Home alias, local links/anchors/assets, bibliography roles, emails and public artifact allowlist.')
