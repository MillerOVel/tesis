#!/usr/bin/env python3
"""Reconstruye main.tex a partir del .md generado por tex2md.py."""
import re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from tex2md import inline_rev

CMD = {'#':'chapter','##':'section','###':'subsection','####':'subsubsection'}

def convert(md):
    lines = md.split('\n')
    out = []; i = 0; n = len(lines)
    if lines[0].startswith('<!-- TESIS:'): i = 2
    while i < n:
        l = lines[i]
        if l == '```latex':
            j = i+1
            while lines[j] != '```': j += 1
            out.extend(lines[i+1:j]); i = j+1; continue
        m = re.fullmatch(r'(#{1,4}) (.*?)(?: \{#([^}]*)\})?', l)
        if m:
            out.append('\\%s{%s}' % (CMD[m.group(1)], m.group(2)))
            if m.group(3): out.append('\\label{%s}' % m.group(3))
            i += 1; continue
        m = re.fullmatch(r'<!-- lista: (itemize|enumerate) (.*?) -->', l)
        if m:
            env, opt = m.group(1), m.group(2)
            out.append('\\begin{%s}%s' % (env, opt)); i += 1
            while lines[i] != '<!-- fin de lista -->':
                it = re.sub(r'^(- |\d+\. )', '', lines[i])
                out.append('  \\item ' + inline_rev(it)); i += 1
            out.append('\\end{%s}' % env); i += 1; continue
        out.append(inline_rev(l) if l.strip() else l); i += 1
    return '\n'.join(out)

if __name__ == '__main__':
    md = open(sys.argv[1], encoding='utf-8').read()
    open(sys.argv[2], 'w', encoding='utf-8').write(convert(md))
