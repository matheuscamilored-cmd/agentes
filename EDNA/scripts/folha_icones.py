#!/usr/bin/env python3
"""Folha de prova de uma família de ícones (EDNA, seção 10.9, v1.17).

Gera um HTML que se abre em qualquer navegador: cada ícone em 16, 20, 24, 32 e 48 px,
em fundo claro e escuro, e ampliado sobre a grade de 24 com a área viva e as formas-guia
(círculo de 20, quadrado de 18, retrato 16 x 20, paisagem 20 x 16), como a grade do
Material e dos kits do Figma. Junta a saída do conferir_icone.py embaixo de cada ícone.

Uso:
  python3 EDNA/scripts/folha_icones.py pasta_dos_svgs saida.html [--titulo "Família X"]
         [--estilo linha|solido] [--traco 2] (repassados ao conferir_icone.py)
         [--claro "#1F2937" "#FFFFFF"] [--escuro "#F9FAFB" "#111827"] [--destaque "#2563EB"]

Os ícones entram como <img> com data URI (o SVG não roda nada dentro da folha).
"""
import base64
import html
import subprocess
import sys
from pathlib import Path

GUIA = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        + ''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="24" stroke="#E5E7EB" stroke-width="0.04"/>'
                  f'<line x1="0" y1="{i}" x2="24" y2="{i}" stroke="#E5E7EB" stroke-width="0.04"/>' for i in range(25))
        + '<rect x="2" y="2" width="20" height="20" fill="#FDE68A" fill-opacity="0.25" stroke="#F59E0B" stroke-width="0.06"/>'
        + '<circle cx="12" cy="12" r="10" fill="none" stroke="#EC4899" stroke-width="0.06"/>'
        + '<rect x="3" y="3" width="18" height="18" rx="1" fill="none" stroke="#8B5CF6" stroke-width="0.06"/>'
        + '<rect x="4" y="2" width="16" height="20" rx="1" fill="none" stroke="#06B6D4" stroke-width="0.06" stroke-dasharray="0.3 0.3"/>'
        + '<rect x="2" y="4" width="20" height="16" rx="1" fill="none" stroke="#10B981" stroke-width="0.06" stroke-dasharray="0.3 0.3"/>'
        + '</svg>')


def uri(svg_txt, cor):
    t = svg_txt.replace('currentColor', cor).replace('currentcolor', cor)
    return 'data:image/svg+xml;base64,' + base64.b64encode(t.encode('utf-8')).decode()


def main(a):
    if len(a) < 2:
        print(__doc__); return 2
    pasta, saida = Path(a[0]), Path(a[1])
    titulo, claro, escuro, dest = pasta.name, ('#1F2937', '#FFFFFF'), ('#F9FAFB', '#111827'), '#2563EB'
    i = 2
    while i < len(a):
        if a[i] == '--titulo': titulo = a[i + 1]; i += 2
        elif a[i] == '--claro': claro = (a[i + 1], a[i + 2]); i += 3
        elif a[i] == '--escuro': escuro = (a[i + 1], a[i + 2]); i += 3
        elif a[i] == '--destaque': dest = a[i + 1]; i += 2
        elif a[i] in ('--estilo', '--traco', '--grade', '--margem'): i += 2
        else: i += 1
    arqs = sorted(pasta.glob('*.svg'))
    conf = Path(__file__).with_name('conferir_icone.py')
    repassa = []
    for k in ('--estilo', '--traco', '--grade', '--margem'):
        if k in a:
            repassa += [k, a[a.index(k) + 1]]
    rel = subprocess.run([sys.executable, str(conf), str(pasta)] + repassa,
                         capture_output=True, text=True).stdout
    por_icone, atual = {}, None
    for linha in rel.splitlines():
        if linha[:5].strip() in ('OK', 'AVISO', 'ERRO') and not linha.startswith(' '):
            atual = linha[6:].split(' ')[0]; por_icone[atual] = [linha[:5].strip()]
        elif linha.startswith('      ') and atual:
            por_icone[atual].append(linha.strip())
    resumo = rel.strip().splitlines()[-1] if rel.strip() else ''
    guia = uri(GUIA, '#000')
    cartoes = []
    for f in arqs:
        t = f.read_text(encoding='utf-8', errors='replace')
        tams = ''.join(f'<img src="{uri(t, claro[0])}" width="{s}" height="{s}" alt="">' for s in (16, 20, 24, 32, 48))
        tams_e = ''.join(f'<img src="{uri(t, escuro[0])}" width="{s}" height="{s}" alt="">' for s in (16, 20, 24, 32, 48))
        est = por_icone.get(f.name, ['?'])
        cls = {'OK': 'ok', 'AVISO': 'av', 'ERRO': 'er'}.get(est[0], 'av')
        notas = ''.join(f'<li>{html.escape(n)}</li>' for n in est[1:])
        cartoes.append(f'''<figure class="c">
<div class="amp"><img src="{guia}" alt=""><img src="{uri(t, claro[0])}" alt=""></div>
<div class="fila claro">{tams}</div><div class="fila escuro">{tams_e}</div>
<div class="fila claro"><img src="{uri(t, dest)}" width="24" height="24" alt=""><span>destaque</span></div>
<figcaption><b class="{cls}">{html.escape(est[0])}</b> {html.escape(f.stem)}<ul>{notas}</ul></figcaption></figure>''')
    pagina = f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{html.escape(titulo)}</title>
<style>
body{{font:14px/1.4 system-ui,sans-serif;margin:24px;background:#F3F4F6;color:#111827}}
h1{{font-size:20px;margin:0 0 4px}} .resumo{{color:#4B5563;margin:0 0 16px}}
.leg span{{display:inline-block;margin-right:14px}} .leg i{{display:inline-block;width:12px;height:3px;vertical-align:middle;margin-right:4px}}
.grade{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}}
.c{{margin:0;background:#fff;border:1px solid #E5E7EB;border-radius:10px;padding:10px}}
.amp{{position:relative;width:192px;height:192px;margin:0 auto 8px}} .amp img{{position:absolute;inset:0;width:192px;height:192px}}
.fila{{display:flex;align-items:flex-end;gap:10px;padding:8px;border-radius:6px;margin-top:6px}}
.claro{{background:{claro[1]}; border:1px solid #E5E7EB}} .escuro{{background:{escuro[1]}}}
.fila span{{font-size:12px;color:#6B7280}}
figcaption{{margin-top:8px;font-size:13px}} figcaption ul{{margin:4px 0 0 16px;padding:0;color:#4B5563;font-size:12px}}
.ok{{color:#047857}} .av{{color:#B45309}} .er{{color:#B91C1C}}
</style>
<h1>{html.escape(titulo)}</h1><p class="resumo">{html.escape(resumo)}</p>
<p class="leg"><span><i style="background:#F59E0B"></i>área viva 20</span><span><i style="background:#EC4899"></i>círculo 20</span>
<span><i style="background:#8B5CF6"></i>quadrado 18</span><span><i style="background:#06B6D4"></i>retrato 16 x 20</span>
<span><i style="background:#10B981"></i>paisagem 20 x 16</span></p>
<div class="grade">{''.join(cartoes)}</div></html>'''
    saida.write_text(pagina, encoding='utf-8')
    print(f'Folha salva em {saida} ({len(arqs)} ícones). {resumo}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
