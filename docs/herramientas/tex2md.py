#!/usr/bin/env python3
"""Convierte main.tex a un .md reversible (sin pérdidas) para editar la prosa."""
import re, sys

HEAD = {'chapter':'#','section':'##','subsection':'###','subsubsection':'####'}

def inline_fwd(l):
    t = l.replace('*', r'\*')
    t = re.sub(r'\\textbf\{([^{}*]*)\}', r'**\1**', t)
    t = re.sub(r'\\textit\{([^{}*]*)\}', r'*\1*', t)
    t = t.replace(r'\%', '%')
    return t

def inline_rev(t):
    t = t.replace('%', r'\%')
    t = re.sub(r'(?<!\\)\*\*([^*]+?)(?<!\\)\*\*', r'\\textbf{\1}', t)
    t = re.sub(r'(?<!\\)\*([^*]+?)(?<!\\)\*', r'\\textit{\1}', t)
    t = t.replace(r'\*', '*')
    return t

def prose(l):
    t = inline_fwd(l)
    return t if inline_rev(t) == l and not t.startswith(('#','- ','```','<!--')) and not re.match(r'\d+\. ', t) else None

def depth_delta(l):
    code = re.sub(r'(?<!\\)%.*', '', l)
    code = code.replace(r'\{','').replace(r'\}','')
    d = code.count('{') - code.count('}')
    d += 10*(len(re.findall(r'\\begin\{', code)) - len(re.findall(r'\\end\{', code)))
    d += 10*(code.count(r'\begingroup') - code.count(r'\endgroup'))
    return d

def convert(src):
    lines = src.split('\n')
    start = next(i for i,l in enumerate(lines) if l.startswith(r'\chapter{'))
    # retroceder hasta el bloque de comentarios del capítulo
    out = ['<!-- TESIS: archivo generado desde main.tex. Editar solo la prosa; no modificar los bloques ```latex ni las marcas {#...} y <!-- ... -->. -->','']
    raw = lines[:start]
    i = start
    def flush():
        nonlocal raw
        if raw:
            out.append('```latex'); out.extend(raw); out.append('```'); raw = []
    n = len(lines)
    while i < n:
        l = lines[i]
        m = re.fullmatch(r'\\(chapter|section|subsection|subsubsection)\{([^{}]*)\}', l)
        if m:
            flush()
            h = HEAD[m.group(1)] + ' ' + m.group(2)
            if i+1 < n and re.fullmatch(r'\\label\{[^{}]*\}', lines[i+1]):
                h += ' {#' + lines[i+1][7:-1] + '}'; i += 1
            out.append(h); i += 1; continue
        m = re.fullmatch(r'\\begin\{(itemize|enumerate)\}(\[.*\])?', l)
        if m:
            env, opt = m.group(1), m.group(2) or ''
            j = i+1; items = []
            while j < n and lines[j].startswith('  \\item ') and not lines[j].startswith('  \\item \\textbf{') is None:
                items.append(lines[j]); j += 1
            if j < n and lines[j] == r'\end{'+env+'}' and items and all(prose(x[8:]) is not None and '\\begin' not in x for x in items):
                flush()
                out.append('<!-- lista: %s %s -->' % (env, opt))
                for k,x in enumerate(items):
                    out.append(('- ' if env=='itemize' else f'{k+1}. ') + prose(x[8:]))
                out.append('<!-- fin de lista -->')
                i = j+1; continue
        if l.strip() == '':
            if raw: raw.append(l)
            else: out.append(l)
            i += 1; continue
        if not l.startswith(('\\','%',' ','&','}','{')) and not raw:
            p = prose(l)
            if p is not None:
                out.append(p); i += 1; continue
        if not l.startswith(('\\','%',' ','&','}','{')) and raw and all(x.strip()=='' for x in raw[-1:]) :
            p = prose(l)
            if p is not None and depth_open == 0:
                # quitar líneas en blanco finales del bloque crudo y devolverlas afuera
                tail = []
                while raw and raw[-1].strip()=='': tail.append(raw.pop())
                flush(); out.extend(tail); out.append(p); i += 1; continue
        # bloque crudo: consumir hasta equilibrar llaves/entornos
        if l.strip() == r'\iffalse':
            j = i
            while lines[j].strip() != r'\fi': j += 1
            raw.extend(lines[i:j+1]); i = j+1; depth_open = 0; continue
        d = depth_delta(l); raw.append(l); i += 1
        while d > 0 and i < n:
            d += depth_delta(lines[i]); raw.append(lines[i]); i += 1
        depth_open = 0
    flush()
    return '\n'.join(out)

depth_open = 0
if __name__ == '__main__':
    src = open(sys.argv[1], encoding='utf-8').read()
    open(sys.argv[2], 'w', encoding='utf-8').write(convert(src))
