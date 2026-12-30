#!/usr/bin/env python3
"""Confere ícones SVG pela régua da EDNA (seção 10.9, v1.17).

Roda com Python 3, sem instalar nada. Confere cada arquivo e, quando são vários,
a família inteira (mesmo traço, mesmas pontas, peso parecido).

Uso:
  python3 EDNA/scripts/conferir_icone.py pasta_ou_arquivos [--grade 24] [--traco 2]
         [--margem 2] [--estilo linha|solido|misto] [--peso-tol 0.45]

Saída: uma linha por ícone (OK, AVISO ou ERRO, com o motivo) e o resumo da família.
Termina com código 1 se houver ERRO.

A régua veio da medição de 6.800 ícones de 8 famílias abertas (Lucide, Tabler,
Phosphor, Material Symbols, Solar, MingCute, Streamline, Fluent Emoji) em 30/12/2026:
grade 24, área viva 20 (margem 2), traço 2 (ou 1,5) com ponta redonda, 1 a 5 elementos.
"""
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = '{http://www.w3.org/2000/svg}'
PROIBIDOS = {'text', 'image', 'script', 'foreignObject', 'style', 'filter', 'use', 'mask', 'pattern'}
FORMAS = {'path', 'circle', 'ellipse', 'rect', 'line', 'polyline', 'polygon'}
HERDA = ('stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'fill')


# ---------- geometria: transforma cada forma em pontos amostrados ----------
def _nums(s):
    return [float(x) for x in re.findall(r'-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', s or '')]


def _arco(x1, y1, rx, ry, fi, fa, fs, x2, y2, n=24):
    if rx == 0 or ry == 0:
        return [(x2, y2)]
    phi = math.radians(fi)
    c, s = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = c * dx + s * dy, -s * dx + c * dy
    rx, ry = abs(rx), abs(ry)
    lam = (x1p ** 2) / rx ** 2 + (y1p ** 2) / ry ** 2
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    co = math.sqrt(max(0, num / den)) if den else 0
    if fa == fs:
        co = -co
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx, cy = c * cxp - s * cyp + (x1 + x2) / 2, s * cxp + c * cyp + (y1 + y2) / 2

    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not fs and dt > 0:
        dt -= 2 * math.pi
    elif fs and dt < 0:
        dt += 2 * math.pi
    pts = []
    for i in range(1, n + 1):
        t = t1 + dt * i / n
        pts.append((cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c))
    return pts


def caminho(d):
    """Devolve lista de subcaminhos (listas de pontos) de um atributo d."""
    toks = re.findall(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', d or '')
    subs, cur = [], []
    x = y = sx = sy = 0.0
    lc = lq = None
    i, cmd = 0, None

    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v

    def flag():
        # flags de arco podem vir grudadas ("11" = 1 1)
        nonlocal i
        t = toks[i]
        if len(t) > 1 and t[0] in '01' and not t.startswith('0.'):
            toks[i] = t[1:]
            return int(t[0])
        i += 1
        return int(float(t))

    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            cmd = toks[i]; i += 1
            if cmd in 'Zz':
                if cur:
                    cur.append((sx, sy)); subs.append(cur); cur = []
                x, y = sx, sy
                lc = lq = None
                continue
        if cmd is None:
            break
        rel = cmd.islower()
        C = cmd.upper()
        ox, oy = (x, y) if rel else (0, 0)
        if C == 'M':
            if cur:
                subs.append(cur)
            x, y = ox + num(), oy + num(); sx, sy = x, y; cur = [(x, y)]
            cmd = 'l' if rel else 'L'
            lc = lq = None
        elif C == 'L':
            x, y = ox + num(), oy + num(); cur.append((x, y)); lc = lq = None
        elif C == 'H':
            x = (x if rel else 0) + num(); cur.append((x, y)); lc = lq = None
        elif C == 'V':
            y = (y if rel else 0) + num(); cur.append((x, y)); lc = lq = None
        elif C in 'CS':
            if C == 'C':
                x1, y1 = ox + num(), oy + num()
            else:
                x1, y1 = (2 * x - lc[0], 2 * y - lc[1]) if lc else (x, y)
            x2, y2 = ox + num(), oy + num()
            ex, ey = ox + num(), oy + num()
            for k in range(1, 13):
                t = k / 12
                a, b, c_, d_ = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
                cur.append((a * x + b * x1 + c_ * x2 + d_ * ex, a * y + b * y1 + c_ * y2 + d_ * ey))
            lc, lq = (x2, y2), None
            x, y = ex, ey
        elif C in 'QT':
            if C == 'Q':
                x1, y1 = ox + num(), oy + num()
            else:
                x1, y1 = (2 * x - lq[0], 2 * y - lq[1]) if lq else (x, y)
            ex, ey = ox + num(), oy + num()
            for k in range(1, 13):
                t = k / 12
                cur.append(((1 - t) ** 2 * x + 2 * t * (1 - t) * x1 + t * t * ex, (1 - t) ** 2 * y + 2 * t * (1 - t) * y1 + t * t * ey))
            lq, lc = (x1, y1), None
            x, y = ex, ey
        elif C == 'A':
            rx, ry, fi = num(), num(), num()
            fa, fs = flag(), flag()
            ex, ey = ox + num(), oy + num()
            cur.extend(_arco(x, y, rx, ry, fi, fa, fs, ex, ey))
            x, y = ex, ey
            lc = lq = None
        else:
            i += 1
    if cur:
        subs.append(cur)
    return subs


def elipse(cx, cy, rx, ry, n=48):
    return [[(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]]


def forma_para_pontos(el, tag):
    g = lambda k, p=0.0: float(el.get(k, p) or p)
    if tag == 'path':
        return caminho(el.get('d', ''))
    if tag == 'circle':
        return elipse(g('cx'), g('cy'), g('r'), g('r'))
    if tag == 'ellipse':
        return elipse(g('cx'), g('cy'), g('rx'), g('ry'))
    if tag == 'rect':
        x, y, w, h = g('x'), g('y'), g('width'), g('height')
        return [[(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]]
    if tag == 'line':
        return [[(g('x1'), g('y1')), (g('x2'), g('y2'))]]
    if tag in ('polyline', 'polygon'):
        v = _nums(el.get('points'))
        pts = list(zip(v[0::2], v[1::2]))
        if tag == 'polygon' and pts:
            pts.append(pts[0])
        return [pts]
    return []


def comprimento(subs):
    return sum(math.dist(a, b) for s in subs for a, b in zip(s, s[1:]))


def area(subs):
    tot = 0.0
    for s in subs:
        a = 0.0
        for (x1, y1), (x2, y2) in zip(s, s[1:]):
            a += x1 * y2 - x2 * y1
        tot += abs(a) / 2
    return tot


# ---------- conferência ----------
def estilo_do(el, pai):
    st = dict(pai)
    for k in HERDA:
        if el.get(k) is not None:
            st[k] = el.get(k)
    sty = el.get('style')
    if sty:
        for parte in sty.split(';'):
            if ':' in parte:
                k, v = [p.strip() for p in parte.split(':', 1)]
                if k in HERDA:
                    st[k] = v
    return st


def conferir(arq, op):
    erros, avisos = [], []
    texto = Path(arq).read_text(encoding='utf-8', errors='replace')
    if '<!DOCTYPE' in texto or '<!ENTITY' in texto:
        # ícone não precisa de DOCTYPE; entidade pode travar o leitor (billion laughs)
        return {'arq': arq, 'erros': ['DOCTYPE ou ENTITY no SVG: tire (ícone de baixa fonte pode trazer entidade maliciosa)'],
                'avisos': [], 'peso': None}
    try:
        raiz = ET.fromstring(texto)
    except ET.ParseError as e:
        return {'arq': arq, 'erros': [f'SVG inválido: {e}'], 'avisos': [], 'peso': None}
    vb = _nums(raiz.get('viewBox'))
    G = op['grade']
    if len(vb) != 4:
        erros.append('sem viewBox')
        vb = [0, 0, G, G]
    elif vb != [0, 0, G, G]:
        erros.append(f'viewBox {raiz.get("viewBox")} (a régua pede "0 0 {G} {G}")')
    esc = G / vb[2] if vb[2] else 1
    if raiz.get('width') and raiz.get('width') not in (str(G), f'{G}px', '1em'):
        avisos.append(f'width="{raiz.get("width")}" fixo: deixe o tamanho para quem usa (ou {G})')
    if raiz.get('style'):
        avisos.append('style="..." no SVG: as telas do Matheus têm CSP style-src \'self\'; use atributos')

    tracos, pontas, juntas, elems = set(), set(), set(), 0
    pts_todos, comp, area_cheia = [], 0.0, 0.0
    tem_cor_fixa = False
    max_sw = 0.0

    def andar(no, pai):
        nonlocal elems, comp, area_cheia, tem_cor_fixa, max_sw
        for el in no:
            tag = el.tag.replace(NS, '')
            if tag in PROIBIDOS:
                erros.append(f'<{tag}> não entra em ícone (texto, imagem, script, filtro e máscara ficam fora)')
                continue
            if el.get('transform'):
                avisos.append(f'transform em <{tag}>: achate (a medição ignora a transformação)')
            if el.get('id') and tag != 'g':
                avisos.append(f'id="{el.get("id")}": tire (id repetido quebra o sprite)')
            st = estilo_do(el, pai)
            if tag in ('g', 'svg'):
                andar(el, st)
                continue
            if tag not in FORMAS:
                continue
            elems += 1
            for k in ('stroke', 'fill'):
                v = (st.get(k) or '').lower()
                if v and v not in ('none', 'currentcolor', 'transparent'):
                    tem_cor_fixa = True
            subs = forma_para_pontos(el, tag)
            stroke = (st.get('stroke') or 'none').lower()
            fill = (st.get('fill') or 'black').lower()
            if stroke == 'none' and fill == 'none':
                elems -= 1  # moldura invisível (Tabler põe uma de 24 x 24): não conta
                continue
            sw = float(st.get('stroke-width') or 1) if stroke != 'none' else 0.0
            if stroke != 'none':
                tracos.add(round(sw * esc, 3)); max_sw = max(max_sw, sw * esc)
                pontas.add(st.get('stroke-linecap') or 'butt')
                juntas.add(st.get('stroke-linejoin') or 'miter')
                comp += comprimento(subs) * esc * sw * esc
            if fill != 'none':
                area_cheia += area(subs) * esc * esc
            for s in subs:
                pts_todos.extend((x * esc, y * esc, sw * esc / 2) for x, y in s)

    andar(raiz, estilo_do(raiz, {}))
    if elems == 0:
        erros.append('nenhuma forma desenhada')
        return {'arq': arq, 'erros': erros, 'avisos': avisos, 'peso': None}
    x0 = min(x - m for x, y, m in pts_todos); y0 = min(y - m for x, y, m in pts_todos)
    x1 = max(x + m for x, y, m in pts_todos); y1 = max(y + m for x, y, m in pts_todos)
    margem = min(x0, y0, G - x1, G - y1)
    if margem < -0.05:
        erros.append(f'desenho sai da grade (margem {margem:.2f})')
    elif margem < op['margem'] - 1 - 0.05:
        erros.append(f'margem {margem:.2f}: menos que {op["margem"] - 1} (a área viva é {G - 2 * op["margem"]})')
    elif margem < op['margem'] - 0.01:
        avisos.append(f'margem {margem:.2f}: só forma larga (seta, linha comprida) passa da área viva')
    larg, alt = x1 - x0, y1 - y0
    if max(larg, alt) < (G - 2 * op['margem']) * 0.7:
        avisos.append(f'desenho pequeno ({larg:.1f} x {alt:.1f}): fica mais leve que o resto da família')
    if tem_cor_fixa and op['estilo'] != 'cor':
        avisos.append('cor fixa no SVG: use currentColor (a cor vem do token da tela)')
    if op['estilo'] == 'linha':
        if not tracos:
            erros.append('estilo linha sem traço')
        if tracos and tracos != {op['traco']}:
            erros.append(f'traço {sorted(tracos)} (a família usa {op["traco"]})')
        if pontas - {'round'} or juntas - {'round'}:
            avisos.append(f'pontas {sorted(pontas)} e juntas {sorted(juntas)}: a régua da casa é redonda (round)')
    if elems > op['max_elem']:
        avisos.append(f'{elems} elementos: ícone com mais de {op["max_elem"]} peças costuma virar borrão em 16 px')
    # detalhe que some em 16 px: vão menor que 1 unidade da grade (traço de 2 em 16 px vira 1,3 px)
    peso = (comp + area_cheia) / (G * G)
    forma = 'quadrada' if abs(larg - alt) < 1.5 else ('retrato' if alt > larg else 'paisagem')
    return {'arq': arq, 'erros': erros, 'avisos': avisos, 'peso': peso, 'traco': tracos, 'pontas': pontas,
            'caixa': (round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)), 'forma': forma, 'elems': elems}


def main(argv):
    op = {'grade': 24, 'traco': 2.0, 'margem': 2.0, 'estilo': 'linha', 'peso_tol': 0.45, 'max_elem': 8}
    arqs, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a in ('--grade', '--traco', '--margem', '--peso-tol', '--max-elem'):
            k = a[2:].replace('-', '_')
            op[k] = float(argv[i + 1]) if k != 'grade' else int(argv[i + 1]); i += 2; continue
        if a == '--estilo':
            op['estilo'] = argv[i + 1]; i += 2; continue
        p = Path(a)
        arqs.extend(sorted(p.glob('*.svg')) if p.is_dir() else [p]); i += 1
    if not arqs:
        print(__doc__); return 2
    res = [conferir(str(a), op) for a in arqs]
    pesos = sorted(r['peso'] for r in res if r['peso'])
    med = pesos[len(pesos) // 2] if pesos else 0
    n_err = 0
    for r in res:
        if r['peso'] and len(res) >= 4 and med:
            desvio = r['peso'] / med - 1
            if abs(desvio) > op['peso_tol']:
                r['avisos'].append(f'peso {r["peso"]:.2f} contra {med:.2f} da família ({desvio:+.0%}): '
                                   + ('pesado, tire detalhe' if desvio > 0 else 'leve, aumente ou feche a forma'))
        est = 'ERRO' if r['erros'] else ('AVISO' if r['avisos'] else 'OK')
        n_err += bool(r['erros'])
        info = f" caixa {r.get('caixa')} {r.get('forma', '')} peso {r['peso']:.2f}" if r['peso'] else ''
        print(f'{est:5} {Path(r["arq"]).name}{info}')
        for m in r['erros']:
            print(f'      ERRO  {m}')
        for m in r['avisos']:
            print(f'      aviso {m}')
    tr = set().union(*[r.get('traco', set()) for r in res])
    pt = set().union(*[r.get('pontas', set()) for r in res])
    print(f'\nFamília: {len(res)} ícones, {n_err} com erro; traços {sorted(tr)}; pontas {sorted(pt)}; peso mediano {med:.2f}')
    if len(tr) > 1 and op['estilo'] == 'linha':
        print('      ERRO  mais de uma espessura de traço na mesma família')
        n_err += 1
    return 1 if n_err else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
