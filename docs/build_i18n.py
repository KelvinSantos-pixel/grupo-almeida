"""Gera js/i18n-en.js: os textos em inglês da página, na mesma ordem em que aparecem no index.html.

Uso (na pasta do site):  python -I docs/build_i18n.py
As traduções ficam na lista PAIRS de docs/make_en.py (pares "trecho em português" -> "trecho em inglês").
Se um trecho do index.html mudou e o par não bate mais, o script para e diz qual.
"""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pt = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

# pares do make_en.py
src = open(os.path.join(ROOT, 'docs', 'make_en.py'), encoding='utf-8').read()
ns = {}
exec(src[src.index('PAIRS = ['):src.index('\n]\n', src.index('PAIRS = [')) + 3], ns)
HEAD = [
    ('<title>Grupo Almeida Transportes · Operador logístico em Contagem/MG para todo o Brasil e Mercosul</title>',
     '<title>Grupo Almeida Transportes · Road freight from Minas Gerais to all of Brazil and Mercosur</title>'),
    ('content="Há 18 anos no transporte rodoviário de cargas. Agro, indústria, cargas indivisíveis e dedicadas, em zona urbana ou rural, para todo o Brasil e o Mercosul."',
     'content="18 years in road freight. Agribusiness, industry, oversized and dedicated loads, in cities or the countryside, across Brazil and Mercosur."'),
    ('content="Grupo Almeida Transportes · Sua carga na estrada certa"', 'content="Grupo Almeida Transportes · Your cargo on the right road"'),
    ('content="Agro, indústria, cargas indivisíveis e dedicadas. Brasil e Mercosul, zona urbana ou rural."',
     'content="Agribusiness, industry, oversized and dedicated loads. Brazil and Mercosur, cities or countryside."'),
    ('lang="en" aria-label="English version">EN</button>', 'lang="pt-BR" aria-label="Versão em português">PT</button>'),
]
en = pt
for a, b in HEAD + ns['PAIRS']:
    n = en.count(a)
    if n != 1:
        sys.exit(f'Par não encontrado uma vez só ({n}x): {a[:100]}')
    en = en.replace(a, b)
en = en.replace('data-msg="Olá! Vim pelo site do Grupo Almeida."', 'data-msg="Hello! I found you on the Grupo Almeida website."')
en = en.replace('(31) 98446-7200', '+55 31 98446-7200').replace('(31) 99122-4323', '+55 31 99122-4323')
for a, b in [('Brasil', 'Brazil'), ('Paraguai', 'Paraguay'), ('Uruguai', 'Uruguay'), ('Bolívia', 'Bolivia')]:
    en = en.replace(f'aria-label="{a}"><title>{a}</title>', f'aria-label="{b}"><title>{b}</title>')

ATTRS = ['alt', 'aria-label', 'placeholder', 'content', 'data-msg']

class Walk(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.attr, self.skip = [], [], 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        d = dict(attrs)
        self.attr.append([d.get(k) for k in ATTRS])
    def handle_startendtag(self, tag, attrs):
        d = dict(attrs)
        self.attr.append([d.get(k) for k in ATTRS])
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
    def handle_data(self, data):
        if not self.skip and data.strip(): self.text.append(data)

a, b = Walk(), Walk()
a.feed(pt); b.feed(en)
if len(a.text) != len(b.text) or len(a.attr) != len(b.attr):
    sys.exit(f'Estrutura diferente entre PT e EN: textos {len(a.text)}/{len(b.text)}, elementos {len(a.attr)}/{len(b.attr)}')
# só guarda o que muda; o resto fica null
text = [y if y != x else None for x, y in zip(a.text, b.text)]
attr = [[y if y != x else None for x, y in zip(xa, ya)] if xa != ya else None for xa, ya in zip(a.attr, b.attr)]
while attr and attr[-1] is None: attr.pop()
out = ('/* Gerado por docs/build_i18n.py: não editar à mão. */\n'
       f'window.I18N_EN = {json.dumps({"n": len(a.text), "attrs": ATTRS, "text": text, "attr": attr}, ensure_ascii=False, separators=(",", ":"))};\n')
open(os.path.join(ROOT, 'js', 'i18n-en.js'), 'w', encoding='utf-8').write(out)
left = [x for x, y in zip(a.text, b.text) if x == y and re.search(r'[a-zà-ú]{4,}', x)]
print(f'{len(a.text)} textos ({sum(t is not None for t in text)} traduzidos), {len(a.attr)} elementos. Iguais nas duas línguas:', left[:40])
