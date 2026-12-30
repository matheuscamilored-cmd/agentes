#!/usr/bin/env python3
"""ZÊUXIS · mola.py — transforma uma mola (rigidez, amortecimento, massa) em curva CSS `linear()` e duração.

Uso:
  python3 ZEUXIS/scripts/mola.py --preset suave
  python3 ZEUXIS/scripts/mola.py --rigidez 170 --amortecimento 26 --massa 1 --nome cartao
  python3 ZEUXIS/scripts/mola.py --css            (todas as molas da casa num bloco :root, pronto para colar)
  python3 ZEUXIS/scripts/mola.py --preset padrao --bezier   (e a cubic-bezier() mais próxima, para o DESIGN.md)
  python3 ZEUXIS/scripts/mola.py --testar

Por que mola: a animação com mola acelera e assenta como objeto de verdade (o "movimento discreto" que a casa
quer), sem biblioteca. O CSS `linear(...)` (Baseline desde dez/2023) desenha qualquer curva por pontos; aqui a
conta da mola vira esses pontos. A duração é o tempo até a mola assentar (erro < 0,1% e velocidade quase zero).

Física: m·x'' = −k·(x − 1) − c·x', x(0) = 0, x'(0) = 0 (sai de 0 e assenta em 1). Integração semi-implícita
de Euler com passo de 1 ms. Os pontos são simplificados (Ramer-Douglas-Peucker) até o erro máximo pedido.
Presets com os números do react-spring (MIT; só os números, que são parâmetros físicos, não código).
Biblioteca padrão do Python, sem rede.
"""
import argparse, json, math, re, sys

PRESETS = {
    # nome: (rigidez, amortecimento, massa, para que serve)
    "padrao": (170, 26, 1, "padrão da casa: botão, cartão, painel que abre"),
    "suave": (120, 14, 1, "entrada de bloco grande, com um leve passar do ponto"),
    "elastica": (180, 12, 1, "brincadeira, recompensa, selo que pula (só em marca leve)"),
    "firme": (210, 20, 1, "resposta rápida ao toque: menu, aba, interruptor"),
    "lenta": (280, 60, 1, "fundo, camada de profundidade, troca de cena"),
    "melado": (280, 120, 1, "ponteiro de progresso, coisa pesada que só assenta"),
}


def simular(k, c, m, passo=0.001, limite=10.0):
    """Devolve a lista de (t, x) até assentar. Para em `limite` segundos se não assentar."""
    if k <= 0 or c < 0 or m <= 0:
        raise ValueError("rigidez e massa precisam ser maiores que zero; amortecimento não pode ser negativo")
    x, v, t = 0.0, 0.0, 0.0
    pontos = [(0.0, 0.0)]
    parado = 0
    while t < limite:
        a = (-k * (x - 1.0) - c * v) / m
        v += a * passo
        x += v * passo
        t += passo
        pontos.append((t, x))
        if abs(x - 1.0) < 0.001 and abs(v) < 0.01:
            parado += 1
            if parado >= 20:  # 20 ms seguidos assentada
                break
        else:
            parado = 0
    pontos[-1] = (pontos[-1][0], 1.0)
    return pontos


def _dist(p, a, b):
    (x, y), (x1, y1), (x2, y2) = p, a, b
    if x2 == x1:
        return abs(y - y1)
    # distância vertical à reta (o erro que importa numa curva de tempo)
    return abs(y - (y1 + (y2 - y1) * (x - x1) / (x2 - x1)))


def simplificar(pts, erro):
    """Ramer-Douglas-Peucker iterativo: guarda as pontas e os pontos que se afastam mais que `erro`."""
    manter = [False] * len(pts)
    manter[0] = manter[-1] = True
    pilha = [(0, len(pts) - 1)]
    while pilha:
        i, j = pilha.pop()
        maior, idx = 0.0, None
        for n in range(i + 1, j):
            d = _dist(pts[n], pts[i], pts[j])
            if d > maior:
                maior, idx = d, n
        if idx is not None and maior > erro:
            manter[idx] = True
            pilha.append((i, idx))
            pilha.append((idx, j))
    return [p for p, ok in zip(pts, manter) if ok]


def mola(k, c, m, erro=0.002):
    pts = simular(k, c, m)
    dur = pts[-1][0]
    norm = [(t / dur, x) for t, x in pts]
    simples = simplificar(norm, erro)
    partes = []
    for i, (t, x) in enumerate(simples):
        val = f"{x:.4f}".rstrip("0").rstrip(".") if abs(x) > 1e-9 else "0"
        if i in (0, len(simples) - 1):
            partes.append(val)
        else:
            partes.append(f"{val} {t * 100:.2f}%".replace(".00%", "%"))
    pico = max(x for _, x in pts)
    zeta = c / (2 * math.sqrt(k * m))
    return {
        "linear": "linear(" + ", ".join(partes) + ")",
        "duracao_ms": int(round(dur * 1000)),
        "pontos": len(simples),
        "passa_do_ponto": round(max(0.0, pico - 1.0) * 100, 1),  # em %
        "amortecimento_relativo": round(zeta, 3),
    }


def _curva_bezier(x1, y1, x2, y2, n=60):
    pts = []
    for i in range(n + 1):
        t = i / n
        a, b, c = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t
        pts.append((b * x1 + c * x2 + t ** 3, b * y1 + c * y2 + t ** 3))
    return pts


def _erro_bezier(par, alvo):
    curva = _curva_bezier(*par)
    pior, j = 0.0, 0
    for x, y in alvo:
        while j < len(curva) - 2 and curva[j + 1][0] < x:
            j += 1
        (xa, ya), (xb, yb) = curva[j], curva[j + 1]
        yi = ya if xb == xa else ya + (yb - ya) * (x - xa) / (xb - xa)
        pior = max(pior, abs(yi - y))
    return pior


def ajustar_bezier(pontos, amostras=30):
    """A cubic-bezier() mais perto de uma curva (lista de (tempo 0-1, valor)). Serve onde linear() não é aceito,
    como o lint do DESIGN.md 0.5.0. Busca em grade e refina; devolve (texto, erro máximo)."""
    pontos = sorted(pontos)
    alvo = [pontos[round(i * (len(pontos) - 1) / amostras)] for i in range(amostras + 1)]
    xs = [i / 8 for i in range(9)]
    melhor = None
    for x1 in xs:
        for x2 in xs:
            for y1 in [i * 0.15 for i in range(11)]:
                for y2 in [i * 0.15 for i in range(12)]:
                    e = _erro_bezier((x1, y1, x2, y2), alvo)
                    if melhor is None or e < melhor[0]:
                        melhor = (e, (x1, y1, x2, y2))
    passo = 0.075
    for _ in range(4):
        e0, (a1, b1, a2, b2) = melhor
        for d1 in (-passo, 0, passo):
            for d2 in (-passo, 0, passo):
                for d3 in (-passo, 0, passo):
                    for d4 in (-passo, 0, passo):
                        par = (min(1, max(0, a1 + d1)), b1 + d2, min(1, max(0, a2 + d3)), b2 + d4)
                        e = _erro_bezier(par, alvo)
                        if e < melhor[0]:
                            melhor = (e, par)
        passo /= 2
    e, par = melhor
    return "cubic-bezier(" + ", ".join(f"{v:.3f}".rstrip("0").rstrip(".") or "0" for v in par) + ")", round(e, 3)


def pontos_do_linear(texto):
    """linear(0, 0.2 10%, ..., 1) -> [(0,0), (0.1,0.2), ..., (1,1)] (ponto sem % fica no meio dos vizinhos)."""
    corpo = re.search(r"linear\((.*)\)", texto).group(1)
    itens = [p.split() for p in corpo.split(",")]
    n = len(itens)
    out = []
    for i, it in enumerate(itens):
        v = float(it[0])
        t = float(it[1].rstrip("%")) / 100 if len(it) > 1 else (0.0 if i == 0 else 1.0 if i == n - 1 else None)
        out.append([t, v])
    for i, p in enumerate(out):
        if p[0] is None:
            p[0] = (out[i - 1][0] + next(q[0] for q in out[i + 1:] if q[0] is not None)) / 2
    return [tuple(p) for p in out]


def css(nome, r):
    return (f"  --mola-{nome}: {r['linear']};\n"
            f"  --mola-{nome}-dur: {r['duracao_ms']}ms; /* passa do ponto {r['passa_do_ponto']}% */\n")


def bloco_css():
    linhas = [":root {\n"]
    for nome, (k, c, m, uso) in PRESETS.items():
        linhas.append(f"  /* {nome}: {uso} (k={k}, c={c}, m={m}) */\n")
        linhas.append(css(nome, mola(k, c, m)))
    linhas.append("}\n@media (prefers-reduced-motion: reduce) {\n  :root {\n")
    for nome in PRESETS:
        linhas.append(f"    --mola-{nome}: linear(0, 1); --mola-{nome}-dur: 1ms;\n")
    linhas.append("  }\n}\n")
    return "".join(linhas)


def testar():
    casos = []

    def caso(nome, ok):
        casos.append((nome, bool(ok)))

    r = mola(170, 26, 1)
    caso("padrão começa em 0 e termina em 1", r["linear"].startswith("linear(0,") and r["linear"].endswith(", 1)"))
    caso("padrão dura entre 300 e 1500 ms", 300 <= r["duracao_ms"] <= 1500)
    caso("padrão tem poucos pontos (até 30)", 2 < r["pontos"] <= 30)
    caso("elástica passa do ponto mais de 10%", mola(180, 12, 1)["passa_do_ponto"] > 10)
    caso("melado não passa do ponto", mola(280, 120, 1)["passa_do_ponto"] == 0)
    caso("firme assenta antes da lenta", mola(210, 20, 1)["duracao_ms"] < mola(280, 60, 1)["duracao_ms"])
    caso("amortecimento crítico (zeta=1) não oscila", mola(100, 20, 1)["passa_do_ponto"] == 0)
    caso("massa maior demora mais", mola(170, 26, 3)["duracao_ms"] > mola(170, 26, 1)["duracao_ms"])
    try:
        mola(0, 10, 1)
        caso("rigidez zero é recusada", False)
    except ValueError:
        caso("rigidez zero é recusada", True)
    try:
        mola(100, 10, 0)
        caso("massa zero é recusada", False)
    except ValueError:
        caso("massa zero é recusada", True)
    s = simplificar([(0, 0), (0.5, 0.5), (1, 1)], 0.001)
    caso("reta vira só as duas pontas", s == [(0, 0), (1, 1)])
    b = bloco_css()
    caso("bloco CSS tem todas as molas e o reduced-motion",
         all(f"--mola-{n}:" in b for n in PRESETS) and "prefers-reduced-motion" in b)
    caso("percentuais crescem dentro da curva", _percent_crescente(r["linear"]))
    bz, erro = ajustar_bezier(pontos_do_linear(r["linear"]))
    caso("a mola padrão vira cubic-bezier com erro até 0,05", bz.startswith("cubic-bezier(") and erro <= 0.05)
    bz2, erro2 = ajustar_bezier([(i / 20, i / 20) for i in range(21)])
    caso("reta vira bezier quase sem erro", erro2 <= 0.01)
    falhas = [n for n, ok in casos if not ok]
    for n, ok in casos:
        print(("ok    " if ok else "FALHA ") + n)
    print(f"{len(casos) - len(falhas)} de {len(casos)} testes passaram")
    return 0 if not falhas else 1


def _percent_crescente(lin):
    import re
    pc = [float(x) for x in re.findall(r"([\d.]+)%", lin)]
    return all(a < b for a, b in zip(pc, pc[1:]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=sorted(PRESETS))
    ap.add_argument("--rigidez", type=float)
    ap.add_argument("--amortecimento", type=float)
    ap.add_argument("--massa", type=float, default=1.0)
    ap.add_argument("--erro", type=float, default=0.002, help="erro máximo da curva simplificada (padrão 0,002)")
    ap.add_argument("--nome", default=None)
    ap.add_argument("--css", action="store_true", help="bloco :root com todas as molas da casa")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--bezier", action="store_true", help="também a cubic-bezier() mais próxima (para o DESIGN.md)")
    ap.add_argument("--testar", action="store_true")
    a = ap.parse_args()
    if a.testar:
        return testar()
    if a.css:
        sys.stdout.write(bloco_css())
        return 0
    if a.preset:
        k, c, m, _ = PRESETS[a.preset]
        nome = a.nome or a.preset
    elif a.rigidez and a.amortecimento is not None:
        k, c, m, nome = a.rigidez, a.amortecimento, a.massa, a.nome or "minha"
    else:
        ap.error("use --preset, ou --rigidez e --amortecimento (e --massa), ou --css")
    try:
        r = mola(k, c, m, a.erro)
    except ValueError as e:
        print(f"FALHA: {e}")
        return 2
    if a.bezier:
        r["bezier"], r["erro_bezier"] = ajustar_bezier(pontos_do_linear(r["linear"]))
    if a.json:
        print(json.dumps({"nome": nome, **r}, ensure_ascii=False, indent=2))
    else:
        extra = f"  --mola-{nome}-bezier: {r['bezier']}; /* erro máximo {r['erro_bezier']} */\n" if a.bezier else ""
        sys.stdout.write(":root {\n" + css(nome, r) + extra + "}\n")
        print(f"/* uso: transition: transform var(--mola-{nome}-dur) var(--mola-{nome}); "
              f"amortecimento relativo {r['amortecimento_relativo']} (1 = sem passar do ponto) */")
    return 0


if __name__ == "__main__":
    sys.exit(main())
