"""Ícone da Central dos Agentes: um raio e um ponto por agente, na ordem em que cada um nasceu.

Uso, da raiz do repositório:  python3 PAINEL/gerar-central-icone.py
Gera `PAINEL/central.svg`, `PAINEL/central.png` (512 px), `PAINEL/central.ico`,
`icones/agentes.png` (1024 px) e `icones/agentes.ico` (o ícone da pasta no computador).

Agente novo: acrescente o par de cores no fim de CORES, com o nome do agente ao lado.
Os raios ficam na ordem de nascimento, começando no topo e girando para a direita; o passo
é 360/N, então o desenho se reequilibra sozinho a cada agente novo.
"""
import math
import os
import subprocess
import sys

# (claro, escuro, agente) — ordem de nascimento. O tom é o do ícone do próprio agente,
# um pouco mais vivo na ponta escura para o raio não sumir no fundo grafite.
CORES = [
    ("#F5C66B", "#E39A3B", "DÉDALO"),
    ("#FF9AA8", "#F0567A", "LUDO"),
    ("#7CC4FF", "#3B82F6", "Thomas"),
    ("#FDBA74", "#EA580C", "PARKER"),
    ("#6EE7C8", "#14B8A6", "3D MAKER"),
    ("#D9F99D", "#65A30D", "HERMES"),
    ("#F5B8F0", "#C026D3", "MURDOCK"),
    ("#BBF7D0", "#16A34A", "DEMÉTER"),
    ("#A5B4FC", "#4F46E5", "MIDAS"),
    ("#67E8F9", "#0891B2", "ARGOS"),
    ("#FCA5A5", "#DC2626", "TESEU"),
    ("#FDE047", "#CA8A04", "QUÍRON"),
    ("#F4F4F5", "#A1A1AA", "ÍRIS"),
    ("#D8B4FE", "#9333EA", "MÍSTICA"),
    ("#EED5B4", "#A86B3C", "SHERAZADE"),
    ("#F9A8D4", "#7DD3FC", "EDNA"),
    ("#5EEAD4", "#9F1239", "ARACNE"),
    ("#38BDF8", "#FACC15", "FLASH"),
    ("#F0B67F", "#BE123C", "LEÔNIDAS"),
    ("#FDE3A7", "#6E9460", "HÉSTIA"),
    ("#4ADE80", "#F87171", "TALES"),
    ("#FDA4AF", "#4361EE", "ORFEU"),
    ("#FDE68A", "#8B5CF6", "APOLO"),
    ("#FECACA", "#DC2626", "PROMETEU"),
    ("#C7F9CC", "#EC4899", "APELES"),
    ("#FDBA8C", "#2BA3C8", "VITRÚVIO"),
    ("#F2A065", "#7B8FBA", "HEFESTO"),
    ("#34D399", "#EAB308", "MONETA"),
    ("#A5F3FC", "#9D4EDD", "NESTOR"),
    ("#E9C79A", "#64748B", "ATLAS"),
    ("#C4B5FD", "#A3E635", "PALAMEDES"),
    ("#F6D7A7", "#3BA3F0", "MARCO"),
    ("#FF8FC8", "#FBBF24", "GEPETO"),
    ("#67E8F9", "#F59E0B", "DIÓGENES"),
    ("#FFB38A", "#A855F7", "MACGYVER"),
    ("#F3E3C3", "#4F8EF7", "ULISSES"),
    ("#FFF3B0", "#DB2777", "MÉLIÈS"),
    ("#C5D86D", "#6366F1", "SÓCRATES"),
    ("#FFEDB5", "#EA580C", "NYX"),
    ("#6EE7B7", "#F59E0B", "ÁRTEMIS"),
    ("#F9C6D3", "#10B981", "SELDON"),
    ("#5EEAD4", "#FBBF24", "ARIADNE"),
    ("#F6C445", "#F26B5B", "HERGÉ"),
    ("#E879F9", "#22D3EE", "MORFEU"),
    ("#F4A07E", "#7E9A3E", "ARISTÓTELES"),
    ("#FFD166", "#118AB2", "HEIMDALL"),
    ("#FBCFE8", "#0F9D74", "ATENA"),
    ("#C6F36B", "#D946EF", "ZÊUXIS"),
    ("#5EEAD4", "#6366F1", "ECO"),
    ("#FFE1D0", "#0E9AA7", "TRITÃO"),
]

CX, CY = 128.0, 124.0   # centro do cubo, acima do meio da moldura
RAIO_PONTO = 64.0       # onde ficam os pontos
RAIO_RAIO = 56.0        # onde termina o raio (o ponto cobre o resto)


def desenho():
    n = len(CORES)
    r_ponto = min(10.0, RAIO_PONTO * math.sin(math.pi / n) * 0.86)  # nunca encostam um no outro
    defs, raios, pontos = [], [], []
    for i, (c1, c2, _nome) in enumerate(CORES):
        ang = math.radians(-90 + i * 360 / n)
        px, py = CX + RAIO_PONTO * math.cos(ang), CY + RAIO_PONTO * math.sin(ang)
        rx, ry = CX + RAIO_RAIO * math.cos(ang), CY + RAIO_RAIO * math.sin(ang)
        defs.append(f'<linearGradient id="r{i}" gradientUnits="userSpaceOnUse" x1="{CX:.1f}" y1="{CY:.1f}"'
                    f' x2="{px:.1f}" y2="{py:.1f}"><stop offset="0" stop-color="{c1}"/>'
                    f'<stop offset="1" stop-color="{c2}"/></linearGradient>')
        defs.append(f'<linearGradient id="d{i}" gradientUnits="userSpaceOnUse" x1="{px - r_ponto - 3:.1f}"'
                    f' y1="{py - r_ponto - 3:.1f}" x2="{px + r_ponto + 3:.1f}" y2="{py + r_ponto + 3:.1f}">'
                    f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
        raios.append(f'<path d="M{CX:.0f} {CY:.0f} L{rx:.1f} {ry:.1f}" stroke="url(#r{i})"/>')
        pontos.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r_ponto:.1f}" fill="url(#d{i})"/>')
    largura_raio = 6.5 if n <= 16 else 6.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 256 256"><defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#273449"/><stop offset="1" stop-color="#111827"/></linearGradient>
<linearGradient id="hub" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1F5FB"/><stop offset="1" stop-color="#AAB8CC"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.47" r="0.5"><stop offset="0" stop-color="#C9D6EA" stop-opacity="0.2"/><stop offset="1" stop-color="#C9D6EA" stop-opacity="0"/></radialGradient>
{''.join(defs)}
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#000" flood-opacity="0.35"/></filter>
</defs>
<g filter="url(#sh)"><rect x="18" y="14" width="220" height="220" rx="54" fill="url(#bg)"/></g>
<rect x="18" y="14" width="220" height="220" rx="54" fill="url(#glow)"/>
<rect x="19" y="15" width="218" height="218" rx="53" fill="none" stroke="#fff" stroke-opacity="0.09" stroke-width="2"/>
<circle cx="128" cy="124" r="64" fill="none" stroke="#fff" stroke-opacity="0.1" stroke-width="4"/>
<g stroke-width="{largura_raio}" stroke-linecap="round" fill="none">{''.join(raios)}</g>
{''.join(pontos)}
<circle cx="128" cy="124" r="25" fill="url(#bg)" stroke="url(#hub)" stroke-width="9"/>
<circle cx="128" cy="124" r="7" fill="url(#hub)"/>
</svg>
'''


def main(raiz='.'):
    svg = os.path.join(raiz, 'PAINEL', 'central.svg')
    open(svg, 'w', encoding='utf-8').write(desenho())
    try:
        import cairosvg
        from PIL import Image
    except ImportError:
        print(f'{svg} gravado. Sem cairosvg/Pillow aqui: gere o .png e o .ico onde eles existirem.')
        return 0
    for destino, px in ((os.path.join(raiz, 'PAINEL', 'central.png'), 512),
                        (os.path.join(raiz, 'icones', 'agentes.png'), 1024)):
        cairosvg.svg2png(url=svg, write_to=destino, output_width=px, output_height=px)
    grande = Image.open(os.path.join(raiz, 'icones', 'agentes.png'))
    tamanhos = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    for ico in (os.path.join(raiz, 'PAINEL', 'central.ico'), os.path.join(raiz, 'icones', 'agentes.ico')):
        grande.save(ico, sizes=tamanhos)
    print(f'{len(CORES)} agentes: central.svg, central.png, central.ico, agentes.png e agentes.ico gravados.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
