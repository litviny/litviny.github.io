#!/usr/bin/env python3
"""Build /en/ /uk/ /ru/ /es/ and sitemap.xml from the main page (the only file to edit by hand).
Run from the repo root after every index.html change:  python3 _tools/build_lang.py
Other source / output folder:  python3 _tools/build_lang.py school-draft/main.html school-draft/lang [--school]"""
import re, sys, os, html
args = [a for a in sys.argv[1:] if a != '--school']
src, outdir = (args + ['index.html', '.'])[:2] if args else ('index.html', '.')
school = '--school' in sys.argv or os.path.exists('school/index.html')
h = open(src, encoding='utf-8').read()
LANGS = ['en', 'uk', 'ru', 'es']
BASE = 'https://litviny.com/'
start = h.find('<div class="lang-block"')
end = h.find('<script>const titles=')
assert start > 0 and end > start
parts = [p for p in re.split(r'(?=<div class="lang-block")', h[start:end]) if p]
assert len(parts) == 4
# parts[-1] also holds whatever closes the wrapper around the blocks
last = parts[-1]
cut = last.find('</main></div>') + len('</main></div>')
parts[-1], closing = last[:cut], last[cut:]
blocks = {re.match(r'<div class="lang-block" data-lang="(\w+)"', p).group(1): p for p in parts}
STORE = "try{const s=localStorage.getItem('lang');if(s)setLang(s)}catch{}\n"
for lang in LANGS:
    block = re.sub(r'^(<div class="lang-block" data-lang="\w+") hidden>', r'\1>', blocks[lang])
    title = re.search(r'<h1>(.*?)</h1>', block, re.S).group(1)
    desc = re.search(r'<div class="lv-hero-consult"><p>(.*?)</p>', block, re.S).group(1)
    desc = html.escape(html.unescape(re.sub(r'<[^>]+>', '', desc)), quote=True)
    head = h[:start]
    url = BASE + lang + '/'
    for old, new in [(r'<html lang="en">', f'<html lang="{lang}">'),
                     (r'<title>.*?</title>', f'<title>{title}</title>'),
                     (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">'),
                     (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">'),
                     (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">')]:
        head, n = re.subn(old, lambda m: new, head, count=1)
        assert n == 1, old
    tail = closing + h[end:]
    assert STORE in tail
    tail = tail.replace(STORE, '')  # the address decides the language here
    page = head + block + tail
    page = re.sub(r'((?:src|href|poster)=")assets/', r'\1/assets/', page)
    os.makedirs(f'{outdir}/{lang}', exist_ok=True)
    open(f'{outdir}/{lang}/index.html', 'w', encoding='utf-8').write(page)
alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{l}/"/>' for l in LANGS)
alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/>'
urls = [f'  <url><loc>{BASE}{p}</loc>{alts}</url>' for p in [''] + [l + '/' for l in LANGS]]
if school:
    urls.append(f'  <url><loc>{BASE}school/</loc></url>')
open(f'{outdir}/sitemap.xml', 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + '\n'.join(urls) + '\n</urlset>\n')
print('built', outdir)
