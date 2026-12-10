"""Gera js/i18n-en.js e js/i18n-es.js: os textos em inglês e espanhol da página, na mesma ordem em que aparecem no index.html.

Uso (na pasta do site):  python -I docs/build_i18n.py
Traduções: inglês na lista PAIRS de docs/make_en.py; espanhol em PAIRS_ES e HEAD_ES de docs/pairs_es.py
(pares "trecho em português" -> "trecho traduzido"). Se um trecho do index.html mudou e o par não bate mais, o script para e diz qual.
"""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pt = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

# pares do inglês (make_en.py)
src = open(os.path.join(ROOT, 'docs', 'make_en.py'), encoding='utf-8').read()
ns = {}
exec(src[src.index('PAIRS = ['):src.index('\n]\n', src.index('PAIRS = [')) + 3], ns)
HEAD_EN = [
    ('<title>Grupo Almeida Transportes · Inteligência em transporte, de Contagem/MG para todo o Brasil e o Mercosul</title>',
     '<title>Grupo Almeida Transportes · Transport intelligence, from Minas Gerais to all of Brazil and Mercosur</title>'),
    ('content="Inteligência em transporte há 18 anos: planejamento e execução para o agro e a indústria, cargas indivisíveis e dedicadas, em zona urbana ou rural, para todo o Brasil e o Mercosul."',
     'content="Transport intelligence for 18 years: planning and execution for agribusiness and industry, oversized and dedicated loads, in cities or the countryside, across Brazil and Mercosur."'),
    ('content="Grupo Almeida Transportes · Sua carga na estrada certa"', 'content="Grupo Almeida Transportes · Your cargo on the right road"'),
    ('content="Agro, indústria, cargas indivisíveis e dedicadas. Brasil e Mercosul, zona urbana ou rural."',
     'content="Agribusiness, industry, oversized and dedicated loads. Brazil and Mercosur, cities or countryside."'),
    ('aria-label="Idioma: português">PT</button>', 'aria-label="Language: English">EN</button>'),
]
# pares do espanhol (pairs_es.py)
es_ns = {}
exec(open(os.path.join(ROOT, 'docs', 'pairs_es.py'), encoding='utf-8').read(), es_ns)

LANGS = {
    'en': {'pairs': HEAD_EN + ns['PAIRS'], 'msg': 'Hello! I found you on the Grupo Almeida website.',
           'flags': [('Brasil', 'Brazil'), ('Paraguai', 'Paraguay'), ('Uruguai', 'Uruguay'), ('Bolívia', 'Bolivia')]},
    'es': {'pairs': es_ns['HEAD_ES'] + es_ns['PAIRS_ES'], 'msg': '¡Hola! Los encontré en el sitio web de Grupo Almeida.',
           'flags': [('Paraguai', 'Paraguay'), ('Uruguai', 'Uruguay'), ('Bolívia', 'Bolivia')]},
}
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

a = Walk(); a.feed(pt)
for lang, cfg in LANGS.items():
    out = pt
    for x, y in cfg['pairs']:
        n = out.count(x)
        if n != 1:
            sys.exit(f'[{lang}] Par não encontrado uma vez só ({n}x): {x[:100]}')
        out = out.replace(x, y)
    out = out.replace('data-msg="Olá! Vim pelo site do Grupo Almeida."', f'data-msg="{cfg["msg"]}"')
    out = out.replace('(31) 98446-7200', '+55 31 98446-7200').replace('(31) 99122-4323', '+55 31 99122-4323')
    for x, y in cfg['flags']:
        out = out.replace(f'aria-label="{x}"><title>{x}</title>', f'aria-label="{y}"><title>{y}</title>')
    b = Walk(); b.feed(out)
    if len(a.text) != len(b.text) or len(a.attr) != len(b.attr):
        sys.exit(f'[{lang}] Estrutura diferente entre PT e a tradução: textos {len(a.text)}/{len(b.text)}, elementos {len(a.attr)}/{len(b.attr)}')
    # só guarda o que muda; o resto fica null
    text = [y if y != x else None for x, y in zip(a.text, b.text)]
    attr = [[y if y != x else None for x, y in zip(xa, ya)] if xa != ya else None for xa, ya in zip(a.attr, b.attr)]
    while attr and attr[-1] is None: attr.pop()
    js = ('/* Gerado por docs/build_i18n.py: não editar à mão. */\n'
          f'window.I18N_{lang.upper()} = {json.dumps({"n": len(a.text), "attrs": ATTRS, "text": text, "attr": attr}, ensure_ascii=False, separators=(",", ":"))};\n')
    open(os.path.join(ROOT, 'js', f'i18n-{lang}.js'), 'w', encoding='utf-8').write(js)
    left = [x for x, y in zip(a.text, b.text) if x == y and re.search(r'[a-zà-ú]{4,}', x)]
    print(f'[{lang}] {len(a.text)} textos ({sum(t is not None for t in text)} traduzidos), {len(a.attr)} elementos. Iguais ao português:', left[:40])
