"""Sayfalardaki SSS (<details class="qa">) ve sayfa yolundan FAQPage + BreadcrumbList JSON-LD üretir.
Kullanım: python3 tools/schema.py  (SSS metni değişince tekrar çalıştırın)"""
import re, json, html, glob

BASE = 'https://www.gorunur360.com'
START, END = '<!-- schema:auto -->', '<!-- /schema:auto -->'

def text(fragment):
    t = re.sub(r'<[^>]+>', ' ', fragment)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()

for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    s = re.sub(re.escape(START) + r'[\s\S]*?' + re.escape(END) + r'\n?', '', s)
    graph = []
    qas = re.findall(r'<details class="qa"><summary>([\s\S]*?)<span class="qa-badge">[\s\S]*?</summary><div class="qa-a">([\s\S]*?)</div></details>', s)
    if qas:
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in qas]})
    if f not in ('index.html', 'en.html'):
        slug = f[:-5]
        title = text(re.search(r'<title>([\s\S]*?)</title>', s).group(1)).split(' — ')[0]
        home = 'Home' if f == 'en.html' else 'Ana sayfa'
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': home, 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': title, 'item': f'{BASE}/{slug}'}]})
    if graph:
        block = START + '\n<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>\n' + END + '\n'
        s = s.replace('</head>', block + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(s)
    print(f"{f:22} SSS={len(qas):2}  sayfa_yolu={'evet' if f!='index.html' else '-'}")
