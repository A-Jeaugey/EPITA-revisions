#!/usr/bin/env python3
"""Repère les textes restés en français dans les pages anglaises (*.en.html).

Complète tools/check_i18n.js, qui ne relit pas les titres ni les étiquettes des pages : un bloc de texte (titre, paragraphe,
liste, tableau, légende, étiquette de carte, lien, attribut aria-label / title / alt) est signalé quand il contient plus de
mots outils français que de mots outils anglais. Les scripts et les styles sont ignorés.

    python3 tools/check_fr.py                 # toutes les pages anglaises
    python3 tools/check_fr.py phys2/*.en.html # quelques pages

Faux positifs connus, ignorés : « De Morgan », l'examen « LE » des maths.
"""
import glob
import html
import re
import sys

FR = re.compile(r"(?i)(?<![\w-])(de|et|un|une|en|pas|ne|se|il|tu|ton|ta|tes|ou|le|la|les|des|du|est|sont|avec|dans|pour|sur|qui|que"
                r"|cette|ces|aux|au|où|très|leur|entre|puis|donc|mais|c’est|n’est|l’|d’|qu’)(?![\w-])")
EN = re.compile(r"(?i)(?<![\w-])(the|of|and|is|are|with|in|for|to|on|this|that|from|by|an|a)(?![\w-])")
IGNORE = re.compile(r"De Morgan|\bLE\b")
BLOCK = re.compile(r'<(h1|h2|h3|h4|p|li|td|th|figcaption|summary|title|label|button)\b[^>]*>([\s\S]*?)</\1>')
LEAF = re.compile(r'<(span|a|b|div|strong|em|small|dt|dd|caption|option|output)\b[^>]*>([^<]{8,})<')
ATTR = re.compile(r'(aria-label|title|alt|placeholder)="([^"]{8,})"')
STRONG = {'h1', 'h2', 'h3', 'h4', 'title', 'summary', 'button', 'label', 'th'}


def french(txt, lim):
    if IGNORE.search(txt):
        return False
    fr, en = len(FR.findall(txt)), len(EN.findall(txt))
    return fr >= lim and fr > en


def scan(path):
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', '', src)
    out = []
    for m in BLOCK.finditer(src):
        txt = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        if len(txt) >= 12 and french(txt, 1 if m.group(1) in STRONG else 2):
            out.append('<%s> %s' % (m.group(1), txt[:110]))
    for m in LEAF.finditer(src):
        txt = html.unescape(m.group(2)).strip()
        if french(txt, 1):
            out.append('<%s> %s' % (m.group(1), txt[:110]))
    for m in ATTR.finditer(src):
        txt = html.unescape(m.group(2))
        if french(txt, 2):
            out.append('@%s %s' % (m.group(1), txt[:110]))
    return out


def main(args):
    files = args or sorted(glob.glob('*.en.html') + glob.glob('*/*.en.html'))
    n = 0
    for f in files:
        for line in scan(f):
            print('%s: %s' % (f, line))
            n += 1
    print('%d texte(s) en français dans %d page(s) anglaise(s)' % (n, len(files)))
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
