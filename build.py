#!/usr/bin/env python3
"""Render bilingual Markdown sources to static GitHub Pages HTML."""
from pathlib import Path
import html, re, unicodedata
import mistune

DOCS = Path(__file__).resolve().parent / "docs"

class Renderer(mistune.HTMLRenderer):
    def __init__(self):
        super().__init__(escape=False)
        self.toc = []
        self.ids = set()

    def heading(self, text, level, **attrs):
        plain = html.unescape(re.sub(r'<[^>]*>', '', text))
        slug = unicodedata.normalize('NFKD', plain).encode('ascii','ignore').decode().lower()
        slug = re.sub(r'[^a-z0-9]+', '-', slug).strip('-') or 'section'
        base = slug
        n = 2
        while slug in self.ids:
            slug = f'{base}-{n}'
            n += 1
        self.ids.add(slug)
        if level in (2, 3):
            self.toc.append((level, slug, plain))
        return f'<h{level} id="{slug}">{text}</h{level}>\n'

    def image(self, text, url, title=None):
        return f'<a href="{html.escape(url, quote=True)}"><img src="{html.escape(url, quote=True)}" alt="{html.escape(text, quote=True)}" loading="lazy"></a>'

def build(lang, source, dest):
    pt = lang == 'pt-BR'
    renderer = Renderer()
    md = mistune.create_markdown(renderer=renderer, plugins=['table'])
    content = md((DOCS/source).read_text(encoding='utf-8'))
    content = content.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')
    toc = '\n'.join(f'<a class="{"sub" if level==3 else ""}" href="#{slug}">{html.escape(label)}</a>' for level, slug, label in renderer.toc)
    canonical = 'https://rafaelromao.github.io/caster/' + ('index.pt.html' if pt else '')
    desc = 'Layout de teclado dividido para português e inglês.' if pt else 'A split keyboard layout for Portuguese and English.'
    nav = 'Navegação' if pt else 'Navigation'
    home = 'Início' if pt else 'Home'
    theme = 'Alternar tema' if pt else 'Toggle theme'
    lang_en = '' if pt else ' aria-current="page"'
    lang_pt = ' aria-current="page"' if pt else ''
    page = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Caster — Rafael Romão</title><meta name="description" content="{desc}"><link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="en" href="https://rafaelromao.github.io/caster/"><link rel="alternate" hreflang="pt-BR" href="https://rafaelromao.github.io/caster/index.pt.html"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><script defer src="site.js"></script></head>
<body><header><button id="menu" aria-label="{nav}" aria-controls="toc" aria-expanded="false">☰</button><a href="#caster" aria-label="{home}">⌂</a><span class="spacer"></span><button id="theme" aria-label="{theme}">◐</button><a href="index.html" lang="en"{lang_en}>EN</a><a href="index.pt.html" lang="pt-BR"{lang_pt}>PT</a><a href="https://github.com/rafaelromao/caster">GitHub</a></header><aside id="toc" hidden>{toc}</aside><main>{content}<footer><a href="https://rafaelromao.github.io/">Rafael Romão</a> · <a href="https://rafaelromao.github.io/romak/">Romak</a> · <a href="https://layerbench.github.io/">LayerBench</a></footer></main></body></html>'''
    (DOCS/dest).write_text(page, encoding='utf-8')

if __name__ == '__main__':
    build('en', 'index.md', 'index.html')
    build('pt-BR', 'index.pt.md', 'index.pt.html')
