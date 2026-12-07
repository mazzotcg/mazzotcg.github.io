#!/usr/bin/env python3
"""Comprueba que todos los enlaces e imágenes internos de la web existen."""
import os, re, sys
from html.parser import HTMLParser
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class P(HTMLParser):
    def __init__(s): super().__init__(); s.refs = []; s.ids = set()
    def handle_starttag(s, tag, attrs):
        a = dict(attrs)
        if 'id' in a: s.ids.add(a['id'])
        for k in ('href', 'src'):
            if a.get(k): s.refs.append(a[k])
def destino(pagina, ref):
    ref = ref.split('#')[0].split('?')[0]
    if not ref: return pagina
    base = RAIZ if ref.startswith('/') else os.path.dirname(pagina)
    p = os.path.normpath(os.path.join(base, ref.lstrip('/')))
    return os.path.join(p, 'index.html') if os.path.isdir(p) or ref.endswith('/') else p
fallos = 0
for r, d, fs in os.walk(RAIZ):
    d[:] = [x for x in d if not x.startswith('.')]
    for f in fs:
        if not f.endswith('.html'): continue
        pag = os.path.join(r, f); p = P(); p.feed(open(pag, encoding='utf8').read())
        for ref in p.refs:
            if re.match(r'^(https?:|mailto:|tel:|data:)', ref): continue
            if f == '404.html' and ref.startswith('/'): continue
            t = destino(pag, ref)
            if not os.path.exists(t):
                print('ROTO:', os.path.relpath(pag, RAIZ), '->', ref); fallos += 1
print('enlaces rotos:', fallos)
sys.exit(1 if fallos else 0)
