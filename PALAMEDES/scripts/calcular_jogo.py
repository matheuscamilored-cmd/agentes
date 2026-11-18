#!/usr/bin/env python3
"""Contas do PALAMEDES (PALAMEDES v1.0, seções 13, 17, 18, 19 e 23): as contas de quem cria jogo de tabuleiro e de cartas.

O PALAMEDES não estima de cabeça número que se calcula. Este script faz, com os números à mostra:
  dados       chance de cada soma de dados (NdS+M), de passar de um alvo e de tirar k sucessos
  hiper       chance de ter pelo menos k cartas de um tipo na mão (hipergeométrica), compra a compra
  folha       quantas cartas cabem numa folha da gráfica (com sangria, margem e espaço), nas duas posições
  primeiro    vantagem de quem começa: vitórias por posição, intervalo de 95% (Wilson), qui-quadrado e
              quantas partidas seriam precisas para ver uma diferença
  duracao     quanto dura a partida e quanto cada um espera entre os próprios turnos
  curva       cartas fora da curva de custo e valor (reta de mínimos quadrados e o desvio de cada carta)
  custo       custo por unidade em cada tiragem, preço sugerido, quanto sobra em cada canal, ponto de
              equilíbrio dos custos fixos e conta do financiamento coletivo (arquivo JSON)

É conta de bolso para decidir, com as suposições escritas. Preço final é do MIDAS; se o caixa comporta a
tiragem é da MONETA; imposto e taxa de canal reais são do NESTOR e dos donos dos canais (ARGOS, TALES, ORFEU).
Diversão não se calcula: o script só diz onde a matemática está torta; quem diz se o jogo é bom é o teste com gente.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 PALAMEDES/scripts/calcular_jogo.py dados 2d6 --alvo 8
  python3 PALAMEDES/scripts/calcular_jogo.py dados 4d6 --sucesso 5 --pelo-menos 2
  python3 PALAMEDES/scripts/calcular_jogo.py hiper --baralho 40 --copias 3 --compra 5 --pelo-menos 1
  python3 PALAMEDES/scripts/calcular_jogo.py folha --folha 320x450 --carta poker --sangria 3 --margem 10 --quantidade 110
  python3 PALAMEDES/scripts/calcular_jogo.py primeiro --vitorias 31,22,25,22
  python3 PALAMEDES/scripts/calcular_jogo.py duracao --jogadores 4 --rodadas 8 --segundos-turno 60 --preparo 10 --contagem 5
  python3 PALAMEDES/scripts/calcular_jogo.py curva PALAMEDES/exemplos/jogo_exemplo.json
  python3 PALAMEDES/scripts/calcular_jogo.py custo PALAMEDES/exemplos/jogo_exemplo.json
  python3 PALAMEDES/scripts/calcular_jogo.py custo PALAMEDES/exemplos/jogo_exemplo.json --json
  python3 PALAMEDES/scripts/calcular_jogo.py --testar
Erro de dado para com uma mensagem que diz o que corrigir (código de saída 2).

Formato do arquivo de entrada de `custo` e `curva` (JSON; o exemplo inventado está em PALAMEDES/exemplos/):
{
  "jogo": {"nome": "...", "tiragens": [300, 500, 1000]},
  "componentes": [                                  # uma linha por componente da caixa (a lista de materiais)
    {"nome": "Cartas 63x88 (110)", "unitario": {"300": 14.0, "500": 10.5, "1000": 7.2}},   # R$ por jogo, por tiragem
    {"nome": "Peões impressos em 3D (12)", "unitario": 4.80}                               # igual em toda tiragem
  ],
  "custos_fixos": [{"nome": "Ilustração", "valor": 6000}],   # gasto uma vez (arte, prova, faca, molde, teste)
  "frete_entrada_unitario": 1.50,     # da gráfica até o estoque, por jogo
  "royalty_pct_preco": 0,             # % do preço de capa ao autor licenciado (0 se o jogo é da casa)
  "preco": {"multiplicadores": [4, 5], "preco_alvo": 179.90},  # preco_alvo: preço do mercado -> custo-alvo;
                                      # preco_capa (opcional) fixa o preço da conta; o MIDAS decide o final
  "imposto_pct": 6,                   # SUPOSIÇÃO para a conta; o NESTOR confirma
  "canais": {                         # taxa real de marketplace vem do ARGOS, do TALES ou do ORFEU
    "direto":      {"taxa_pct": 5, "taxa_fixa": 0, "frete_saida": 0},
    "marketplace": {"taxa_pct": 20, "taxa_fixa": 4.50, "frete_saida": 0},
    "lojista":     {"desconto_pct": 45},
    "distribuidor":{"desconto_pct": 60}
  },
  "campanha": {"apoios": 250, "valor_medio": 189.90, "taxa_plataforma_pct": 5,
               "taxa_pagamento_pct": 3, "taxa_pagamento_fixa": 0.20, "frete_por_apoio": 25.0,
               "tiragem": 500},
  "cartas": [{"nome": "...", "custo": 2, "valor": 5.0}]      # para `curva`: custo e valor na mesma régua do autor
}
"""
import argparse
import json
import math
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

CENT = Decimal('0.01')
Z95 = 1.959963984540054

# Medidas de carta comuns no mercado (mm, largura x altura). Força [SECUNDÁRIA]: a gráfica confirma a faca.
CARTAS = {
    'poker': (63, 88),
    'bridge': (57, 89),
    'tarot': (70, 120),
    'mini-euro': (44, 68),
    'mini-usa': (41, 63),
    'quadrada': (70, 70),
}


class ErroDado(Exception):
    pass


def reais(v):
    return Decimal(str(v)).quantize(CENT, rounding=ROUND_HALF_UP)


def fmt_r(v):
    s = f'{reais(v):,.2f}'
    return 'R$ ' + s.replace(',', '_').replace('.', ',').replace('_', '.')


def pct(x, casas=1):
    return f'{x * 100:.{casas}f}%'.replace('.', ',')


# ---------------------------------------------------------------- dados

def ler_dados(txt):
    m = re.fullmatch(r'\s*(\d+)\s*[dD]\s*(\d+)\s*([+-]\s*\d+)?\s*', txt or '')
    if not m:
        raise ErroDado(f'dados "{txt}": escreva como 2d6, 3d6+2 ou 1d20')
    n, s = int(m.group(1)), int(m.group(2))
    mod = int(m.group(3).replace(' ', '')) if m.group(3) else 0
    if not (1 <= n <= 40) or not (2 <= s <= 100):
        raise ErroDado(f'dados "{txt}": de 1 a 40 dados, de 2 a 100 faces')
    return n, s, mod


def distribuicao_soma(n, s):
    """Contagem exata de cada soma de n dados de s faces (convolução). Devolve {soma: maneiras}."""
    dist = {0: 1}
    for _ in range(n):
        nova = {}
        for soma, c in dist.items():
            for f in range(1, s + 1):
                nova[soma + f] = nova.get(soma + f, 0) + c
        dist = nova
    return dist


def chance_sucessos(n, s, face_minima):
    """Chance de exatamente k sucessos (face >= face_minima) em n dados de s faces. Devolve lista de Fraction."""
    if not (1 <= face_minima <= s):
        raise ErroDado(f'--sucesso {face_minima}: precisa estar entre 1 e {s}')
    p = Fraction(s - face_minima + 1, s)
    return [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


def cmd_dados(a):
    n, s, mod = ler_dados(a.expressao)
    out = {'expressao': a.expressao, 'n': n, 'faces': s, 'modificador': mod}
    if a.sucesso:
        dist = chance_sucessos(n, s, a.sucesso)
        out['sucessos'] = [{'k': k, 'chance': float(p), 'pelo_menos': float(sum(dist[k:]))} for k, p in enumerate(dist)]
        if a.pelo_menos is not None:
            out['pelo_menos'] = {'k': a.pelo_menos, 'chance': float(sum(dist[a.pelo_menos:]))}
        out['media_sucessos'] = float(n * Fraction(s - a.sucesso + 1, s))
        return out
    dist = distribuicao_soma(n, s)
    total = s ** n
    linhas, acum = [], 0
    for soma in sorted(dist):
        acum += dist[soma]
        linhas.append({'soma': soma + mod, 'chance': dist[soma] / total, 'ate': acum / total,
                       'pelo_menos': (total - acum + dist[soma]) / total})
    out['somas'] = linhas
    out['media'] = n * (s + 1) / 2 + mod
    out['desvio'] = math.sqrt(n * (s * s - 1) / 12)
    if a.alvo is not None:
        out['alvo'] = {'alvo': a.alvo, 'pelo_menos': sum(dist[x] for x in dist if x + mod >= a.alvo) / total}
    return out


def imprime_dados(r):
    print(f"Dados {r['expressao']}")
    if 'sucessos' in r:
        print('  sucessos  exatamente  pelo menos')
        for l in r['sucessos']:
            print(f"  {l['k']:>8}  {pct(l['chance']):>11}  {pct(l['pelo_menos']):>10}")
        print(f"  média de sucessos: {r['media_sucessos']:.2f}".replace('.', ','))
        if 'pelo_menos' in r:
            print(f"  chance de pelo menos {r['pelo_menos']['k']}: {pct(r['pelo_menos']['chance'])}")
        return
    print('  soma  chance   até ela  ela ou mais')
    for l in r['somas']:
        print(f"  {l['soma']:>4}  {pct(l['chance']):>6}  {pct(l['ate']):>8}  {pct(l['pelo_menos']):>10}")
    print(f"  média {r['media']:.2f}, desvio {r['desvio']:.2f}".replace('.', ','))
    if 'alvo' in r:
        print(f"  chance de tirar {r['alvo']['alvo']} ou mais: {pct(r['alvo']['pelo_menos'])}")


# ---------------------------------------------------------------- hipergeométrica

def hiper_pelo_menos(baralho, copias, compra, k):
    """P(X >= k): compra `compra` cartas de um baralho de `baralho` com `copias` cartas do tipo."""
    if not (0 < baralho) or not (0 <= copias <= baralho) or not (0 <= compra <= baralho) or k < 0:
        raise ErroDado('hiper: precisa 0 <= cópias <= baralho, 0 <= compra <= baralho e k >= 0')
    total = math.comb(baralho, compra)
    return sum(math.comb(copias, x) * math.comb(baralho - copias, compra - x)
               for x in range(k, min(copias, compra) + 1)) / total


def cmd_hiper(a):
    k = a.pelo_menos if a.pelo_menos is not None else 1
    linhas = [{'compradas': c, 'chance': hiper_pelo_menos(a.baralho, a.copias, c, k)}
              for c in range(1, a.compra + (a.extra or 0) + 1) if c <= a.baralho]
    return {'baralho': a.baralho, 'copias': a.copias, 'compra': a.compra, 'pelo_menos': k,
            'chance': hiper_pelo_menos(a.baralho, a.copias, a.compra, k), 'por_compra': linhas,
            'esperado': a.compra * a.copias / a.baralho}


def imprime_hiper(r):
    media = f"{r['esperado']:.2f}".replace('.', ',')
    print(f"Baralho de {r['baralho']} com {r['copias']} do tipo; comprando {r['compra']}: chance de ter pelo menos "
          f"{r['pelo_menos']} = {pct(r['chance'])} (em média {media} na mão)")
    print('  compradas  chance')
    for l in r['por_compra']:
        print(f"  {l['compradas']:>9}  {pct(l['chance']):>6}")


# ---------------------------------------------------------------- folha da gráfica

def ler_medida(txt, nome):
    if txt in CARTAS:
        return CARTAS[txt]
    m = re.fullmatch(r'\s*(\d+(?:[.,]\d+)?)\s*[xX]\s*(\d+(?:[.,]\d+)?)\s*', txt or '')
    if not m:
        raise ErroDado(f'{nome} "{txt}": escreva LARGURAxALTURA em mm (ex.: 63x88) ou um nome: {", ".join(CARTAS)}')
    return float(m.group(1).replace(',', '.')), float(m.group(2).replace(',', '.'))


def cabem(folha, carta, sangria, margem, espaco):
    fw, fh = folha[0] - 2 * margem, folha[1] - 2 * margem
    if fw <= 0 or fh <= 0:
        return 0, 0
    cw, ch = carta[0] + 2 * sangria, carta[1] + 2 * sangria
    col = int((fw + espaco) // (cw + espaco))
    lin = int((fh + espaco) // (ch + espaco))
    return max(col, 0), max(lin, 0)


def cmd_folha(a):
    folha = ler_medida(a.folha, '--folha')
    carta = ler_medida(a.carta, '--carta')
    if a.sangria < 0 or a.margem < 0 or a.espaco < 0:
        raise ErroDado('sangria, margem e espaço não podem ser negativos')
    em_pe = cabem(folha, carta, a.sangria, a.margem, a.espaco)
    deitada = cabem(folha, (carta[1], carta[0]), a.sangria, a.margem, a.espaco)
    pos = [{'posicao': 'em pé', 'colunas': em_pe[0], 'linhas': em_pe[1], 'por_folha': em_pe[0] * em_pe[1]},
           {'posicao': 'deitada', 'colunas': deitada[0], 'linhas': deitada[1], 'por_folha': deitada[0] * deitada[1]}]
    melhor = max(pos, key=lambda p: p['por_folha'])
    out = {'folha_mm': folha, 'carta_mm': carta, 'sangria_mm': a.sangria, 'margem_mm': a.margem,
           'espaco_mm': a.espaco, 'posicoes': pos, 'melhor': melhor}
    if a.quantidade:
        if melhor['por_folha'] == 0:
            raise ErroDado('nenhuma carta cabe na folha: confira as medidas')
        folhas = math.ceil(a.quantidade / melhor['por_folha'])
        out['quantidade'] = a.quantidade
        out['folhas_por_jogo'] = folhas
        out['sobra_na_ultima'] = folhas * melhor['por_folha'] - a.quantidade
    return out


def imprime_folha(r):
    f, c = r['folha_mm'], r['carta_mm']
    print(f"Folha {f[0]:g} x {f[1]:g} mm, carta {c[0]:g} x {c[1]:g} mm, sangria {r['sangria_mm']:g}, "
          f"margem {r['margem_mm']:g}, espaço {r['espaco_mm']:g}")
    for p in r['posicoes']:
        print(f"  {p['posicao']:<8} {p['colunas']} x {p['linhas']} = {p['por_folha']} por folha")
    print(f"  melhor: {r['melhor']['posicao']}, {r['melhor']['por_folha']} por folha")
    if 'folhas_por_jogo' in r:
        print(f"  {r['quantidade']} cartas = {r['folhas_por_jogo']} folhas por jogo "
              f"({r['sobra_na_ultima']} lugares livres na última: dá para mais cartas sem custo de folha)")


# ---------------------------------------------------------------- vantagem de quem começa

def wilson(sucessos, n, z=Z95):
    if n == 0:
        return 0.0, 1.0
    p = sucessos / n
    d = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / d
    meia = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, centro - meia), min(1.0, centro + meia)


def gamma_q(a, x):
    """Função gama incompleta superior regularizada Q(a, x) (série e fração contínua, Numerical Recipes)."""
    if x < 0 or a <= 0:
        raise ValueError('gamma_q fora do domínio')
    if x == 0:
        return 1.0
    ln_pref = -x + a * math.log(x) - math.lgamma(a)
    if x < a + 1:
        ap, soma = a, 1.0 / a
        d = soma
        for _ in range(1000):
            ap += 1
            d *= x / ap
            soma += d
            if abs(d) < abs(soma) * 1e-15:
                break
        return max(0.0, 1.0 - soma * math.exp(ln_pref))
    tiny = 1e-300
    b = x + 1 - a
    c = 1 / tiny
    d = 1 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = tiny if abs(d) < tiny else d
        c = b + an / c
        c = tiny if abs(c) < tiny else c
        d = 1 / d
        de = d * c
        h *= de
        if abs(de - 1) < 1e-15:
            break
    return math.exp(ln_pref) * h


def qui_quadrado_p(chi2, gl):
    return gamma_q(gl / 2, chi2 / 2)


def partidas_necessarias(jogadores, diferenca, z=Z95):
    """Partidas para o intervalo de 95% da taxa de vitória do 1º ter meia largura <= diferença (em fração)."""
    p = 1 / jogadores
    return math.ceil(z * z * p * (1 - p) / (diferenca * diferenca))


def cmd_primeiro(a):
    try:
        v = [int(x) for x in a.vitorias.split(',')]
    except ValueError:
        raise ErroDado('--vitorias: escreva as vitórias de cada posição separadas por vírgula, ex.: 31,22,25,22')
    if len(v) < 2 or any(x < 0 for x in v) or sum(v) == 0:
        raise ErroDado('--vitorias: pelo menos 2 posições, números inteiros, e alguma vitória')
    n, k = sum(v), len(v)
    esperado = n / k
    chi2 = sum((o - esperado) ** 2 / esperado for o in v)
    p = qui_quadrado_p(chi2, k - 1)
    pos = []
    for i, o in enumerate(v, 1):
        lo, hi = wilson(o, n)
        pos.append({'posicao': i, 'vitorias': o, 'taxa': o / n, 'ic95': [lo, hi], 'justo': 1 / k,
                    'fora_do_justo': not (lo <= 1 / k <= hi)})
    pontos = [5, 10]
    return {'partidas': n, 'jogadores': k, 'posicoes': pos, 'qui_quadrado': chi2, 'graus_liberdade': k - 1,
            'p_valor': p, 'diferenca_clara': p < 0.05,
            'partidas_para_ver': {f'{d} pontos': partidas_necessarias(k, d / 100) for d in pontos},
            'aviso_poucas': n < 5 * k}


def imprime_primeiro(r):
    print(f"Vantagem de quem começa: {r['partidas']} partidas de {r['jogadores']} jogadores "
          f"(justo = {pct(1 / r['jogadores'])} para cada posição)")
    print('  posição  vitórias  taxa     intervalo de 95%')
    for p in r['posicoes']:
        marca = '  <- fora do justo' if p['fora_do_justo'] else ''
        print(f"  {p['posicao']:>7}  {p['vitorias']:>8}  {pct(p['taxa']):>6}  {pct(p['ic95'][0])} a {pct(p['ic95'][1])}{marca}")
    chi, pv = f"{r['qui_quadrado']:.2f}".replace('.', ','), f"{r['p_valor']:.3f}".replace('.', ',')
    print(f"  qui-quadrado {chi} com {r['graus_liberdade']} graus de liberdade, p = {pv}")
    if r['diferenca_clara']:
        print('  Diferença clara entre as posições (p < 0,05): mexa na compensação de quem joga depois.')
    else:
        print('  Sem diferença clara com estas partidas: não prova que é justo, só que não deu para ver.')
    vv = r['partidas_para_ver']
    print('  Para ver uma diferença de 5 pontos percentuais no 1º: ~' + str(vv['5 pontos']) +
          ' partidas; de 10 pontos: ~' + str(vv['10 pontos']) + ' (teste com gente não chega lá; use simulação ou registro de partidas online)')
    if r['aviso_poucas']:
        print('  Atenção: menos de 5 partidas por posição; o qui-quadrado fica fraco.')


# ---------------------------------------------------------------- duração

def cmd_duracao(a):
    if a.jogadores < 1 or a.rodadas < 1 or a.segundos_turno <= 0:
        raise ErroDado('duracao: jogadores e rodadas >= 1 e segundos por turno > 0')
    jogo = a.rodadas * a.jogadores * a.segundos_turno / 60
    total = a.preparo + jogo + a.contagem
    espera = (a.jogadores - 1) * a.segundos_turno / 60
    return {'jogadores': a.jogadores, 'rodadas': a.rodadas, 'segundos_turno': a.segundos_turno,
            'preparo_min': a.preparo, 'jogo_min': jogo, 'contagem_min': a.contagem, 'total_min': total,
            'espera_entre_turnos_min': espera, 'turnos_por_jogador': a.rodadas}


def imprime_duracao(r):
    f = lambda x: f'{x:.1f}'.replace('.', ',')
    print(f"Partida de {r['jogadores']} com {r['rodadas']} rodadas de turnos de {r['segundos_turno']:g} s:")
    print(f"  preparo {f(r['preparo_min'])} + jogo {f(r['jogo_min'])} + contagem {f(r['contagem_min'])} = "
          f"{f(r['total_min'])} min")
    print(f"  cada um espera {f(r['espera_entre_turnos_min'])} min entre os próprios turnos "
          f"(ponto de partida da casa: acima de 2 min sem nada a decidir, a mesa esfria; seção 13.6)")


# ---------------------------------------------------------------- curva de custo e valor

def cmd_curva(dado, limite_pct):
    cartas = dado.get('cartas') or []
    if len(cartas) < 3:
        raise ErroDado('curva: o arquivo precisa de "cartas" com pelo menos 3 itens {nome, custo, valor}')
    xs, ys = [], []
    for i, c in enumerate(cartas):
        try:
            xs.append(float(c['custo']))
            ys.append(float(c['valor']))
        except (KeyError, TypeError, ValueError):
            raise ErroDado(f'curva: carta {i + 1} precisa de "custo" e "valor" numéricos')
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0:
        raise ErroDado('curva: todas as cartas têm o mesmo custo; não há curva para comparar')
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a0 = my - b * mx
    linhas = []
    for c, x, y in zip(cartas, xs, ys):
        prev = a0 + b * x
        desvio = (y - prev) / prev if prev else 0.0
        linhas.append({'nome': c.get('nome', '?'), 'custo': x, 'valor': y, 'esperado': prev, 'desvio': desvio,
                       'alerta': ('forte demais' if desvio > limite_pct / 100 else
                                  'fraca demais' if desvio < -limite_pct / 100 else '')})
    return {'reta': {'a': a0, 'b': b}, 'limite_pct': limite_pct, 'cartas': linhas}


def imprime_curva(r):
    a0, b = r['reta']['a'], r['reta']['b']
    fa, fb = f'{a0:.2f}'.replace('.', ','), f'{b:.2f}'.replace('.', ',')
    print(f"Curva de custo e valor: valor esperado = {fa} + {fb} x custo (limite de alerta {r['limite_pct']:g}%)")
    for l in r['cartas']:
        al = f"  <- {l['alerta']}" if l['alerta'] else ''
        n = lambda x: f'{x:.2f}'.replace('.', ',')
        print(f"  {l['nome'][:28]:<28} custo {n(l['custo']):>5}  valor {n(l['valor']):>6}  esperado {n(l['esperado']):>6}  "
              f"{pct(l['desvio']):>7}{al}")
    print('  A reta é da própria coleção: carta fora dela é para olhar, não para cortar sem teste (seção 13.5).')


# ---------------------------------------------------------------- custo, tiragem, preço

def num(v, nome, minimo=0.0):
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise ErroDado(f'{nome}: precisa ser número (veio {v!r})')
    if x < minimo:
        raise ErroDado(f'{nome}: não pode ser menor que {minimo:g}')
    return x


def custo_componente(comp, tiragem):
    u = comp.get('unitario')
    if isinstance(u, dict):
        if str(tiragem) not in u:
            raise ErroDado(f'componente "{comp.get("nome")}": falta o preço da tiragem {tiragem} em "unitario"')
        return num(u[str(tiragem)], f'{comp.get("nome")} {tiragem}')
    return num(u, f'componente "{comp.get("nome")}" unitario')


def receita_canal(nome, canal, preco, imposto_pct):
    """Quanto entra por jogo vendido no canal, antes do custo do jogo."""
    if 'desconto_pct' in canal:
        bruto = preco * (1 - num(canal['desconto_pct'], f'{nome}.desconto_pct') / 100)
        taxa = 0.0
    else:
        bruto = preco
        taxa = preco * num(canal.get('taxa_pct', 0), f'{nome}.taxa_pct') / 100 + num(canal.get('taxa_fixa', 0), f'{nome}.taxa_fixa')
    imposto = bruto * imposto_pct / 100
    frete = num(canal.get('frete_saida', 0), f'{nome}.frete_saida')
    return bruto, taxa, imposto, frete, bruto - taxa - imposto - frete


def cmd_custo(dado):
    jogo = dado.get('jogo') or {}
    tiragens = jogo.get('tiragens') or []
    if not tiragens:
        raise ErroDado('custo: "jogo.tiragens" precisa de pelo menos uma tiragem, ex.: [300, 500, 1000]')
    comps = dado.get('componentes') or []
    if not comps:
        raise ErroDado('custo: "componentes" vazio; liste o que vai na caixa com o custo por jogo')
    fixos = sum(num(f.get('valor'), f'custo fixo "{f.get("nome")}"') for f in dado.get('custos_fixos', []))
    frete_in = num(dado.get('frete_entrada_unitario', 0), 'frete_entrada_unitario')
    royalty = num(dado.get('royalty_pct_preco', 0), 'royalty_pct_preco')
    imposto = num(dado.get('imposto_pct', 0), 'imposto_pct')
    precfg = dado.get('preco') or {}
    mults = precfg.get('multiplicadores') or [4, 5]
    canais = dado.get('canais') or {}
    res = {'nome': jogo.get('nome', ''), 'custos_fixos': fixos, 'tiragens': []}
    for t in tiragens:
        t = int(num(t, 'tiragem', 1))
        var = sum(custo_componente(c, t) for c in comps)
        fix_u = fixos / t
        chegado = var + frete_in
        cheio = chegado + fix_u
        sugestoes = {f'x{m:g}': chegado * float(m) for m in mults}
        preco = float(precfg['preco_capa']) if precfg.get('preco_capa') else chegado * float(mults[-1])
        alvo = None
        if precfg.get('preco_alvo'):
            pa = num(precfg['preco_alvo'], 'preco.preco_alvo')
            ca = pa / float(mults[-1])
            alvo = {'preco_alvo': pa, 'multiplicador': float(mults[-1]), 'custo_alvo': ca,
                    'cabe': chegado <= ca, 'falta_cortar': max(0.0, chegado - ca)}
        linhas_c = []
        for nome, canal in canais.items():
            bruto, taxa, imp, frete, entra = receita_canal(nome, canal, preco, imposto)
            roy = preco * royalty / 100
            sobra = entra - roy - chegado
            sobra_cheia = sobra - fix_u
            equil = math.ceil(fixos / sobra) if sobra > 0 and fixos > 0 else (0 if fixos == 0 else None)
            linhas_c.append({'canal': nome, 'bruto': bruto, 'taxa': taxa, 'imposto': imp, 'frete': frete,
                             'royalty': roy, 'entra': entra, 'sobra_sem_fixos': sobra,
                             'margem_sem_fixos': sobra / preco if preco else 0.0,
                             'sobra_com_fixos': sobra_cheia, 'equilibrio_unidades': equil,
                             'equilibrio_cabe_na_tiragem': (equil is not None and equil <= t)})
        res['tiragens'].append({'tiragem': t, 'variavel_unit': var, 'frete_entrada_unit': frete_in,
                                'chegado_unit': chegado, 'fixo_por_unidade': fix_u, 'custo_cheio_unit': cheio,
                                'dinheiro_da_tiragem': chegado * t + fixos, 'precos_sugeridos': sugestoes,
                                'preco_usado': preco, 'preco_e_do_midas': not precfg.get('preco_capa'), 'alvo': alvo,
                                'canais': linhas_c})
    camp = dado.get('campanha')
    if camp:
        apoios = int(num(camp.get('apoios'), 'campanha.apoios', 1))
        medio = num(camp.get('valor_medio'), 'campanha.valor_medio')
        arrec = apoios * medio
        taxas = arrec * (num(camp.get('taxa_plataforma_pct', 0), 'campanha.taxa_plataforma_pct') +
                         num(camp.get('taxa_pagamento_pct', 0), 'campanha.taxa_pagamento_pct')) / 100 \
            + apoios * num(camp.get('taxa_pagamento_fixa', 0), 'campanha.taxa_pagamento_fixa')
        imp = arrec * imposto / 100
        frete = apoios * num(camp.get('frete_por_apoio', 0), 'campanha.frete_por_apoio')
        t = int(num(camp.get('tiragem', tiragens[0]), 'campanha.tiragem', 1))
        linha_t = next((x for x in res['tiragens'] if x['tiragem'] == t), None)
        if linha_t is None:
            raise ErroDado(f'campanha.tiragem {t} precisa estar em jogo.tiragens')
        producao = linha_t['chegado_unit'] * t + fixos
        liquido = arrec - taxas - imp - frete
        res['campanha'] = {'apoios': apoios, 'arrecadado': arrec, 'taxas': taxas, 'imposto': imp,
                           'frete': frete, 'liquido': liquido, 'tiragem': t, 'producao_da_tiragem': producao,
                           'sobra_apos_produzir': liquido - producao, 'jogos_que_sobram': t - apoios,
                           'aviso_tiragem_menor': t < apoios}
    return res


def imprime_custo(r):
    print(f"Custo e preço: {r['nome']}  (custos fixos {fmt_r(r['custos_fixos'])})")
    for t in r['tiragens']:
        print(f"\n  Tiragem {t['tiragem']}: variável {fmt_r(t['variavel_unit'])} + frete {fmt_r(t['frete_entrada_unit'])} = "
              f"chegado {fmt_r(t['chegado_unit'])} por jogo; com os fixos {fmt_r(t['custo_cheio_unit'])}; "
              f"dinheiro da tiragem {fmt_r(t['dinheiro_da_tiragem'])}")
        sug = ', '.join(f"{k} {fmt_r(v)}" for k, v in t['precos_sugeridos'].items())
        print(f"    preço de capa sugerido (multiplicador sobre o chegado): {sug}")
        quem = ' (o maior multiplicador; o MIDAS decide o final)' if t['preco_e_do_midas'] else ' (preço de capa do arquivo)'
        print(f"    conta feita com {fmt_r(t['preco_usado'])}{quem}")
        if t['alvo']:
            al = t['alvo']
            if al['cabe']:
                print(f"    custo-alvo para vender a {fmt_r(al['preco_alvo'])} (÷ {al['multiplicador']:g}): {fmt_r(al['custo_alvo'])}: cabe")
            else:
                print(f"    custo-alvo para vender a {fmt_r(al['preco_alvo'])} (÷ {al['multiplicador']:g}): {fmt_r(al['custo_alvo'])}: "
                      f"NÃO cabe; cortar {fmt_r(al['falta_cortar'])} por jogo ou subir a tiragem (seção 18.2)")
        print('    canal          entra/jogo   sobra/jogo  margem  sobra c/ fixos  equilíbrio')
        for c in t['canais']:
            eq = '—' if c['equilibrio_unidades'] is None else f"{c['equilibrio_unidades']} jogos"
            aviso = '' if c['equilibrio_cabe_na_tiragem'] or c['equilibrio_unidades'] is None else '  <- não cabe na tiragem'
            if c['equilibrio_unidades'] is None:
                aviso = '  <- dá prejuízo por jogo'
            print(f"    {c['canal']:<13} {fmt_r(c['entra']):>11} {fmt_r(c['sobra_sem_fixos']):>12}  "
                  f"{pct(c['margem_sem_fixos'], 0):>5} {fmt_r(c['sobra_com_fixos']):>14}  {eq}{aviso}")
    c = r.get('campanha')
    if c:
        print(f"\n  Financiamento coletivo: {c['apoios']} apoios, arrecadado {fmt_r(c['arrecadado'])} - taxas {fmt_r(c['taxas'])}"
              f" - imposto {fmt_r(c['imposto'])} - frete {fmt_r(c['frete'])} = {fmt_r(c['liquido'])}")
        print(f"    produzir a tiragem de {c['tiragem']} custa {fmt_r(c['producao_da_tiragem'])}: "
              f"sobra {fmt_r(c['sobra_apos_produzir'])} e {c['jogos_que_sobram']} jogos para vender depois")
        if c['aviso_tiragem_menor']:
            print('    ATENÇÃO: a tiragem é menor que o número de apoios.')
    print('\n  Suposições: imposto e taxas do arquivo (NESTOR e donos dos canais confirmam); preço final do MIDAS; '
          'caixa da MONETA.')


# ---------------------------------------------------------------- testes

def testar():
    falhas = []

    def ok(cond, nome):
        print(('ok    ' if cond else 'FALHA ') + nome)
        if not cond:
            falhas.append(nome)

    d = distribuicao_soma(2, 6)
    ok(d[7] == 6 and sum(d.values()) == 36, '1. 2d6: 6 de 36 maneiras dão 7')
    ok(sum(c for s, c in d.items() if s >= 10) == 6, '2. 2d6: 10 ou mais = 6/36')
    suc = chance_sucessos(3, 6, 5)
    ok(sum(suc[1:]) == Fraction(19, 27), '3. 3 dados, sucesso em 5 ou 6: pelo menos 1 = 19/27')
    d3 = distribuicao_soma(3, 6)
    ok(d3[10] == 27 and d3[11] == 27 and sum(d3.values()) == 216, '4. 3d6: 10 e 11 têm 27 maneiras cada')
    h = hiper_pelo_menos(60, 4, 7, 1)
    ok(abs(h - (1 - (53 * 52 * 51 * 50) / (60 * 59 * 58 * 57))) < 1e-12 and abs(h - 0.3995) < 1e-4,
       '5. hipergeométrica: 4 em 60, 7 compradas, pelo menos 1 = 39,95%')
    ok(hiper_pelo_menos(10, 10, 3, 3) == 1.0 and hiper_pelo_menos(10, 0, 3, 1) == 0.0, '6. hipergeométrica: extremos')
    ok(cabem((320, 450), (63, 88), 3, 10, 0) == (4, 4) and cabem((320, 450), (88, 63), 3, 10, 0) == (3, 6),
       '7. folha 320x450, poker com sangria 3 e margem 10: 16 em pé, 18 deitada')
    ok(cabem((100, 100), (63, 88), 3, 10, 0) == (1, 0), '8. folha pequena: não cabe nenhuma')
    lo, hi = wilson(50, 100)
    ok(abs(lo - 0.4038) < 1e-3 and abs(hi - 0.5962) < 1e-3, '9. Wilson 50 de 100 = 40,4% a 59,6%')
    ok(abs(qui_quadrado_p(3.841459, 1) - 0.05) < 1e-4 and abs(qui_quadrado_p(7.814728, 3) - 0.05) < 1e-4,
       '10. qui-quadrado: 3,84 com 1 g.l. e 7,81 com 3 g.l. dão p = 0,05')
    ok(abs(qui_quadrado_p(30.0, 10) - 0.000857) < 1e-5, '11. qui-quadrado: 30 com 10 g.l. dá p = 0,00086')
    ok(partidas_necessarias(2, 0.05) == 385 and partidas_necessarias(4, 0.10) == 73,
       '12. partidas para ver 5 pontos com 2 jogadores = 385; 10 pontos com 4 = 73')

    class A:
        pass
    a = A(); a.jogadores, a.rodadas, a.segundos_turno, a.preparo, a.contagem = 4, 8, 60, 10, 5
    r = cmd_duracao(a)
    ok(r['total_min'] == 47 and r['espera_entre_turnos_min'] == 3, '13. duração: 4 jogadores, 8 rodadas de 60 s = 47 min, espera 3')
    cartas = {'cartas': [{'nome': f'c{i}', 'custo': i, 'valor': 2 * i + 1} for i in range(1, 6)] +
              [{'nome': 'forte', 'custo': 3, 'valor': 12}]}
    cv = cmd_curva(cartas, 20)
    ok([l['nome'] for l in cv['cartas'] if l['alerta'] == 'forte demais'] == ['forte'],
       '14. curva: só a carta "forte" sai acima da reta')
    jogo = {'jogo': {'nome': 't', 'tiragens': [100]}, 'componentes': [{'nome': 'a', 'unitario': 10}],
            'custos_fixos': [{'nome': 'arte', 'valor': 1000}], 'frete_entrada_unitario': 0,
            'preco': {'multiplicadores': [5]}, 'imposto_pct': 10,
            'canais': {'lojista': {'desconto_pct': 50}, 'direto': {'taxa_pct': 0}},
            'campanha': {'apoios': 80, 'valor_medio': 60, 'taxa_plataforma_pct': 5, 'taxa_pagamento_pct': 3,
                         'taxa_pagamento_fixa': 0.2, 'frete_por_apoio': 10, 'tiragem': 100}}
    c = cmd_custo(jogo)
    t = c['tiragens'][0]
    loj = next(x for x in t['canais'] if x['canal'] == 'lojista')
    ok(t['preco_usado'] == 50 and abs(loj['entra'] - 22.5) < 1e-9 and abs(loj['sobra_sem_fixos'] - 12.5) < 1e-9
       and loj['equilibrio_unidades'] == 80, '15. custo: preço 5x = R$ 50; lojista entra 22,50, sobra 12,50, equilíbrio 80')
    cp = c['campanha']
    ok(abs(cp['arrecadado'] - 4800) < 1e-9 and abs(cp['taxas'] - (384 + 16)) < 1e-9
       and abs(cp['liquido'] - (4800 - 400 - 480 - 800)) < 1e-9 and abs(cp['sobra_apos_produzir'] - (3120 - 2000)) < 1e-9,
       '16. campanha: 80 x 60 = 4.800, taxas 400, líquido 3.120, sobra 1.120 depois da tiragem')
    try:
        cmd_custo({'jogo': {'tiragens': [100]}, 'componentes': [{'nome': 'a', 'unitario': {'300': 1}}]})
        ok(False, '17. erro de dado: tiragem sem preço')
    except ErroDado:
        ok(True, '17. erro de dado: tiragem sem preço para com mensagem')
    jogo2 = dict(jogo, preco={'multiplicadores': [5], 'preco_alvo': 40})
    al = cmd_custo(jogo2)['tiragens'][0]['alvo']
    ok(al['custo_alvo'] == 8 and not al['cabe'] and abs(al['falta_cortar'] - 2) < 1e-9,
       '19. custo-alvo: vender a R$ 40 com 5x pede custo de R$ 8; o jogo de R$ 10 não cabe (cortar R$ 2)')
    try:
        ler_dados('2x6')
        ok(False, '18. erro de dado: dados mal escritos')
    except ErroDado:
        ok(True, '18. erro de dado: dados mal escritos param com mensagem')
    print(f'\n{19 - len(falhas)} de 19 conferências passaram')
    return 1 if falhas else 0


# ---------------------------------------------------------------- linha de comando

def ler_json(caminho):
    try:
        with open(caminho, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        raise ErroDado(f'arquivo não achado: {caminho}')
    except json.JSONDecodeError as e:
        raise ErroDado(f'{caminho} não é JSON válido (linha {e.lineno}): {e.msg}')


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv and argv[0] == '--testar':
        return testar()
    ap = argparse.ArgumentParser(description='Contas do PALAMEDES (jogos de tabuleiro e de cartas)')
    ap.add_argument('--json', action='store_true', help='saída em JSON')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('dados'); p.add_argument('expressao'); p.add_argument('--alvo', type=int)
    p.add_argument('--sucesso', type=int); p.add_argument('--pelo-menos', type=int)
    p = sub.add_parser('hiper'); p.add_argument('--baralho', type=int, required=True)
    p.add_argument('--copias', type=int, required=True); p.add_argument('--compra', type=int, required=True)
    p.add_argument('--pelo-menos', type=int); p.add_argument('--extra', type=int, default=3)
    p = sub.add_parser('folha'); p.add_argument('--folha', required=True); p.add_argument('--carta', required=True)
    p.add_argument('--sangria', type=float, default=3); p.add_argument('--margem', type=float, default=10)
    p.add_argument('--espaco', type=float, default=0); p.add_argument('--quantidade', type=int)
    p = sub.add_parser('primeiro'); p.add_argument('--vitorias', required=True)
    p = sub.add_parser('duracao'); p.add_argument('--jogadores', type=int, required=True)
    p.add_argument('--rodadas', type=int, required=True); p.add_argument('--segundos-turno', type=float, required=True)
    p.add_argument('--preparo', type=float, default=0); p.add_argument('--contagem', type=float, default=0)
    p = sub.add_parser('curva'); p.add_argument('arquivo'); p.add_argument('--limite', type=float, default=20)
    p = sub.add_parser('custo'); p.add_argument('arquivo')
    for s in sub.choices.values():
        s.add_argument('--json', action='store_true', help='saída em JSON')
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'dados':
            r, imp = cmd_dados(a), imprime_dados
        elif a.cmd == 'hiper':
            r, imp = cmd_hiper(a), imprime_hiper
        elif a.cmd == 'folha':
            r, imp = cmd_folha(a), imprime_folha
        elif a.cmd == 'primeiro':
            r, imp = cmd_primeiro(a), imprime_primeiro
        elif a.cmd == 'duracao':
            r, imp = cmd_duracao(a), imprime_duracao
        elif a.cmd == 'curva':
            r, imp = cmd_curva(ler_json(a.arquivo), a.limite), imprime_curva
        else:
            r, imp = cmd_custo(ler_json(a.arquivo)), imprime_custo
    except ErroDado as e:
        print(f'Erro de dado: {e}', file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2, default=float))
    else:
        imp(r)
    return 0


if __name__ == '__main__':
    sys.exit(main())
