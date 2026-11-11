#!/usr/bin/env python3
"""Contas da MONETA (MONETA v1.0, seção 29).

Faz as contas que a MONETA nunca faz de cabeça, sempre mostrando os dados usados: DRE gerencial do mês,
ponto de equilíbrio e margem de segurança, faturamento para um lucro desejado, capital de giro (ciclo e
necessidade), caixa semana a semana com a semana do aperto, investimento (payback, VPL, TIR), custo efetivo
de um crédito pelas parcelas, custo de antecipar recebíveis, quanto vender a mais com um desconto, custo da
hora de máquina e quanto os sócios podem retirar sem furar o caixa mínimo. É conta de bolso para decidir: o contador fecha a contabilidade e
o NESTOR dá o imposto (o script não calcula imposto; ele recebe a alíquota que o NESTOR deu).

Dinheiro é tratado em centavos inteiros por dentro (Decimal com 2 casas), para a soma não errar centavo.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 MONETA/scripts/calcular_financas.py dre MONETA/exemplos/empresa_exemplo.json
  python3 MONETA/scripts/calcular_financas.py caixa MONETA/exemplos/empresa_exemplo.json
  python3 MONETA/scripts/calcular_financas.py equilibrio --fixo 18000 --mc-pct 31.5 --faturamento 70000
  python3 MONETA/scripts/calcular_financas.py equilibrio --fixo 18000 --mc-pct 31.5 --lucro-desejado 6000
  python3 MONETA/scripts/calcular_financas.py giro --faturamento-mes 70000 --cmv-mes 21000 --pme 35 --pmr 12 --pmp 20
  python3 MONETA/scripts/calcular_financas.py investimento --valor 7500 --fluxos 900x12 --taxa-mes 1.1
  python3 MONETA/scripts/calcular_financas.py credito --liberado 50000 --parcela 2650 --n 24 --custos 900
  python3 MONETA/scripts/calcular_financas.py antecipacao --valor 10000 --desconto 290 --dias 25
  python3 MONETA/scripts/calcular_financas.py desconto --preco 100 --custo-unidade 40 --pct-sobre-preco 26 --desconto-pct 10
  python3 MONETA/scripts/calcular_financas.py hora-maquina --preco 7000 --vida-horas 12000 --watts 140 \
          --tarifa 1.00 --manutencao-ano 700 --horas-ano 4000 --falha-pct 5
  python3 MONETA/scripts/calcular_financas.py retirada --lucro-mes 9000 --caixa 41000 --caixa-minimo 36000 --reinvestir-pct 30
  python3 MONETA/scripts/calcular_financas.py --testar
Erro de dado para com uma mensagem que diz o que corrigir (código de saída 2).
"""
import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal('0.01')


class ErroDado(Exception):
    pass


def d(x):
    """Converte para Decimal com 2 casas (dinheiro)."""
    try:
        return Decimal(str(x)).quantize(CENT, rounding=ROUND_HALF_UP)
    except Exception:
        raise ErroDado(f'valor de dinheiro inválido: {x!r} (use número com ponto, ex.: 1234.56)')


def p(x):
    """Porcentagem como Decimal (ex.: 31.5 -> 0.315)."""
    try:
        return Decimal(str(x)) / Decimal(100)
    except Exception:
        raise ErroDado(f'porcentagem inválida: {x!r} (use número, ex.: 31.5 para 31,5%)')


def brl(v):
    """Formata em reais no jeito brasileiro: R$ 12.345,67 (negativo com sinal)."""
    v = Decimal(v).quantize(CENT, rounding=ROUND_HALF_UP)
    s = f'{abs(v):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return ('-R$ ' if v < 0 else 'R$ ') + s


def pct(v, casas=1):
    q = Decimal(1).scaleb(-casas)
    return f'{(Decimal(v) * 100).quantize(q, rounding=ROUND_HALF_UP)}%'.replace('.', ',')


# ---------------------------------------------------------------- DRE gerencial (seção 11)
def dre(dados):
    """Monta a DRE gerencial do mês a partir do JSON (bloco "dre"). Devolve (linhas, resumo)."""
    x = dados.get('dre')
    if not x:
        raise ErroDado('o arquivo não tem o bloco "dre" (veja MONETA/exemplos/empresa_exemplo.json)')
    receita = sum((d(v) for v in x.get('receita_bruta', {}).values()), Decimal(0))
    if receita <= 0:
        raise ErroDado('receita_bruta vazia ou zero: a DRE precisa de pelo menos uma receita')
    imposto_pct = p(x.get('imposto_sobre_venda_pct', 0))
    imposto = (receita * imposto_pct).quantize(CENT, rounding=ROUND_HALF_UP)
    devol = d(x.get('devolucoes_e_cancelamentos', 0))
    rl = receita - imposto - devol
    var = {k: d(v) for k, v in x.get('custos_variaveis', {}).items()}
    tvar = sum(var.values(), Decimal(0))
    mc = rl - tvar
    fixos = {k: d(v) for k, v in x.get('despesas_fixas', {}).items()}
    tfix = sum(fixos.values(), Decimal(0))
    ebitda = mc - tfix
    depr = d(x.get('depreciacao', 0))
    fin = d(x.get('resultado_financeiro', 0))  # negativo = juros pagos
    irpj_csll = d(x.get('irpj_csll_fora_do_simples', 0))
    ll = ebitda - depr + fin - irpj_csll
    linhas = [('Receita bruta', receita), (f'(-) Imposto sobre a venda ({pct(imposto_pct)})', -imposto),
              ('(-) Devoluções e cancelamentos', -devol), ('= Receita líquida', rl)]
    for k, v in var.items():
        linhas.append((f'(-) {k}', -v))
    linhas += [('= Margem de contribuição', mc)]
    for k, v in fixos.items():
        linhas.append((f'(-) {k}', -v))
    linhas += [('= EBITDA (resultado antes de depreciação, juros e IR)', ebitda), ('(-) Depreciação', -depr),
               ('(+/-) Resultado financeiro (juros, rendimento)', fin),
               ('(-) IRPJ e CSLL (só fora do Simples; o NESTOR dá)', -irpj_csll), ('= Lucro líquido', ll)]
    resumo = {'receita': receita, 'mc': mc, 'mc_pct': mc / receita, 'fixo': tfix, 'ebitda': ebitda,
              'lucro': ll, 'lucro_pct': ll / receita}
    return linhas, resumo


def imprimir_dre(dados):
    linhas, r = dre(dados)
    print(f"DRE gerencial · {dados.get('empresa', 'empresa')} · {dados.get('mes', 'mês')} (dados do arquivo)")
    for nome, v in linhas:
        print(f'  {nome:<58} {brl(v):>16}  {pct(v / r["receita"]):>7}')
    eq = r['fixo'] / r['mc_pct'] if r['mc_pct'] > 0 else None
    print(f"  Margem de contribuição: {pct(r['mc_pct'])} · Lucro líquido: {pct(r['lucro_pct'])}")
    if eq:
        print(f"  Ponto de equilíbrio do mês: {brl(eq)} de receita bruta (fixo {brl(r['fixo'])} ÷ MC {pct(r['mc_pct'])})")
    return r


# ---------------------------------------------------------------- ponto de equilíbrio (seção 14)
def equilibrio(fixo, mc_pct, faturamento=None, lucro_desejado=None):
    fixo, m = d(fixo), p(mc_pct)
    if m <= 0:
        raise ErroDado('a margem de contribuição precisa ser maior que zero: com MC zero ou negativa, '
                       'vender mais aumenta o prejuízo (corrija preço ou custo variável antes, com o MIDAS)')
    out = {'equilibrio': (fixo / m).quantize(CENT, rounding=ROUND_HALF_UP)}
    if faturamento is not None:
        f = d(faturamento)
        out['margem_seguranca'] = (f - out['equilibrio']) / f if f > 0 else Decimal(0)
        out['lucro_no_faturamento'] = (f * m - fixo).quantize(CENT, rounding=ROUND_HALF_UP)
    if lucro_desejado is not None:
        out['faturamento_para_lucro'] = ((fixo + d(lucro_desejado)) / m).quantize(CENT, rounding=ROUND_HALF_UP)
    return out


# ---------------------------------------------------------------- capital de giro (seção 13)
def giro(faturamento_mes, cmv_mes, pme, pmr, pmp, compras_mes=None):
    fat, cmv = d(faturamento_mes), d(cmv_mes)
    compras = d(compras_mes) if compras_mes is not None else cmv
    for nome, v in (('pme', pme), ('pmr', pmr), ('pmp', pmp)):
        if Decimal(str(v)) < 0:
            raise ErroDado(f'{nome} não pode ser negativo (é número de dias)')
    pme, pmr, pmp = Decimal(str(pme)), Decimal(str(pmr)), Decimal(str(pmp))
    receber = (fat / 30 * pmr).quantize(CENT, rounding=ROUND_HALF_UP)
    estoque = (cmv / 30 * pme).quantize(CENT, rounding=ROUND_HALF_UP)
    pagar = (compras / 30 * pmp).quantize(CENT, rounding=ROUND_HALF_UP)
    return {'ciclo_operacional': pme + pmr, 'ciclo_financeiro': pme + pmr - pmp, 'a_receber': receber,
            'em_estoque': estoque, 'a_pagar': pagar, 'ncg': receber + estoque - pagar}


# ---------------------------------------------------------------- caixa semana a semana (seção 10)
def caixa(dados):
    c = dados.get('caixa')
    if not c:
        raise ErroDado('o arquivo não tem o bloco "caixa" (veja MONETA/exemplos/empresa_exemplo.json)')
    saldo = inicial = d(c.get('saldo_inicial', 0))
    minimo = d(c.get('caixa_minimo', 0))
    semanas = c.get('semanas') or []
    if not semanas:
        raise ErroDado('"semanas" vazio: liste ao menos uma semana com entradas e saídas')
    linhas, menor, menor_sem, primeira_abaixo = [], None, None, None
    total_saidas = Decimal(0)
    for i, s in enumerate(semanas, 1):
        ent = sum((d(v) for v in s.get('entradas', {}).values()), Decimal(0))
        sai = sum((d(v) for v in s.get('saidas', {}).values()), Decimal(0))
        total_saidas += sai
        saldo = saldo + ent - sai
        rot = s.get('rotulo', f'semana {i}')
        linhas.append((rot, ent, sai, saldo))
        if menor is None or saldo < menor:
            menor, menor_sem = saldo, rot
        if primeira_abaixo is None and saldo < minimo:
            primeira_abaixo = rot
    saida_dia = total_saidas / (7 * len(semanas))
    dias = (inicial / saida_dia).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP) if saida_dia > 0 else None
    return {'linhas': linhas, 'menor': menor, 'menor_semana': menor_sem, 'abaixo_do_minimo': primeira_abaixo,
            'minimo': minimo, 'saida_media_dia': saida_dia.quantize(CENT, rounding=ROUND_HALF_UP),
            'dias_de_caixa': dias, 'final': saldo}


# ---------------------------------------------------------------- investimento (seção 17)
def _vpl(taxa, fluxos):
    return sum((Decimal(str(f)) / (1 + taxa) ** t for t, f in enumerate(fluxos)), Decimal(0))


def _tir(fluxos):
    """TIR por bisseção (por período). Devolve None se não houver troca de sinal."""
    lo, hi = Decimal('-0.99'), Decimal('10')
    flo, fhi = _vpl(lo, fluxos), _vpl(hi, fluxos)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = _vpl(mid, fluxos)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2


def expandir_fluxos(txt):
    """'900x12' -> [900]*12 ; '500,600,700' -> lista ; misturas: '0x2,900x10'."""
    out = []
    for parte in str(txt).split(','):
        parte = parte.strip()
        if not parte:
            continue
        if 'x' in parte:
            v, n = parte.split('x', 1)
            out += [Decimal(v)] * int(n)
        else:
            out.append(Decimal(parte))
    if not out:
        raise ErroDado('fluxos vazios: use, por exemplo, 900x12 ou 500,600,700')
    return out


def investimento(valor, fluxos, taxa_mes):
    v = d(valor)
    fl = [-v] + list(fluxos)
    taxa = p(taxa_mes)
    acum, payback = -v, None
    acum_desc, payback_desc = -v, None
    for t, f in enumerate(fluxos, 1):
        acum += f
        acum_desc += f / (1 + taxa) ** t
        if payback is None and acum >= 0:
            payback = t
        if payback_desc is None and acum_desc >= 0:
            payback_desc = t
    tir = _tir(fl)
    return {'vpl': _vpl(taxa, fl).quantize(CENT, rounding=ROUND_HALF_UP), 'tir_mes': tir,
            'tir_ano': ((1 + tir) ** 12 - 1) if tir is not None else None, 'payback': payback,
            'payback_descontado': payback_desc, 'total_entra': sum(fluxos, Decimal(0)), 'n': len(fluxos)}


# ---------------------------------------------------------------- crédito e antecipação (seções 18 e 20)
def credito(liberado, parcela, n, custos=0, carencia=0):
    lib, parc = d(liberado), d(parcela)
    if n < 1:
        raise ErroDado('n (número de parcelas) precisa ser 1 ou mais')
    liquido = lib - d(custos)
    fl = [liquido] + [Decimal(0)] * int(carencia) + [-parc] * int(n)
    tir = _tir([-f for f in fl])
    total = parc * n
    return {'liquido': liquido, 'total_pago': total, 'juros_e_custos': total - liquido, 'taxa_mes': tir,
            'taxa_ano': ((1 + tir) ** 12 - 1) if tir is not None else None}


def antecipacao(valor, desconto, dias):
    v, dsc = d(valor), d(desconto)
    if dias <= 0 or dsc >= v:
        raise ErroDado('dias precisa ser maior que zero e o desconto menor que o valor')
    recebe = v - dsc
    fator = v / recebe
    taxa_mes = Decimal(str(float(fator) ** (30 / float(dias)) - 1))
    return {'recebe': recebe, 'taxa_mes': taxa_mes, 'taxa_ano': (1 + taxa_mes) ** 12 - 1,
            'taxa_periodo': fator - 1}


# ---------------------------------------------------------------- desconto (seção 21.3)
def desconto(preco, custo_unidade, pct_sobre_preco, desconto_pct):
    pr, cu = d(preco), d(custo_unidade)
    sobre, dsc = p(pct_sobre_preco), p(desconto_pct)
    if pr <= 0 or not (0 <= dsc < 1) or not (0 <= sobre < 1):
        raise ErroDado('preço precisa ser maior que zero; desconto e % sobre o preço entre 0 e 100 (sem chegar a 100)')
    antes = (pr * (1 - sobre) - cu).quantize(CENT, rounding=ROUND_HALF_UP)
    depois = (pr * (1 - dsc) * (1 - sobre) - cu).quantize(CENT, rounding=ROUND_HALF_UP)
    if antes <= 0:
        raise ErroDado('a margem por unidade já é zero ou negativa sem desconto: corrija preço ou custo com o MIDAS')
    out = {'mc_antes': antes, 'mc_depois': depois, 'preco_com_desconto': (pr * (1 - dsc)).quantize(CENT, rounding=ROUND_HALF_UP)}
    out['vender_a_mais'] = (antes / depois - 1) if depois > 0 else None
    return out


# ---------------------------------------------------------------- hora de máquina (seção 12.4)
def hora_maquina(preco, vida_horas, watts, tarifa, manutencao_ano, horas_ano, falha_pct=0):
    if vida_horas <= 0 or horas_ano <= 0:
        raise ErroDado('vida-horas e horas-ano precisam ser maiores que zero')
    dep = d(preco) / Decimal(str(vida_horas))
    energia = Decimal(str(watts)) / 1000 * d(tarifa)
    manut = d(manutencao_ano) / Decimal(str(horas_ano))
    base = dep + energia + manut
    falha = base * p(falha_pct)
    total = base + falha
    q = Decimal('0.0001')
    return {'depreciacao': dep.quantize(q), 'energia': energia.quantize(q), 'manutencao': manut.quantize(q),
            'falha': falha.quantize(q), 'total': total.quantize(q)}


# ---------------------------------------------------------------- retirada dos sócios (seção 19)
def retirada(lucro_mes, caixa_atual, caixa_minimo, reinvestir_pct=0):
    lucro, cx, mn = d(lucro_mes), d(caixa_atual), d(caixa_minimo)
    if lucro <= 0:
        return {'pode_retirar': Decimal(0), 'motivo': 'sem lucro no período: retirada além do pró-labore '
                                                      'tira dinheiro do caixa, não do lucro'}
    pelo_lucro = (lucro * (1 - p(reinvestir_pct))).quantize(CENT, rounding=ROUND_HALF_UP)
    pelo_caixa = max(Decimal(0), cx - mn)
    pode = min(pelo_lucro, pelo_caixa)
    motivo = 'limitado pelo lucro (depois do reinvestimento)' if pelo_lucro <= pelo_caixa else \
        'limitado pelo caixa mínimo (o lucro existe, mas ainda não virou dinheiro livre)'
    return {'pode_retirar': pode, 'pelo_lucro': pelo_lucro, 'pelo_caixa': pelo_caixa, 'motivo': motivo}


# ---------------------------------------------------------------- testes
def testar():
    falhas, conta = [], [0]

    def ok(cond, nome):
        conta[0] += 1
        if not cond:
            falhas.append(nome)

    ok(brl(Decimal('12345.678')) == 'R$ 12.345,68', 'brl arredonda e formata')
    ok(brl(Decimal('-5')) == '-R$ 5,00', 'brl negativo')
    e = equilibrio(18000, 31.5, faturamento=70000, lucro_desejado=6000)
    ok(e['equilibrio'] == Decimal('57142.86'), 'equilíbrio 18000/0,315')
    ok(e['faturamento_para_lucro'] == Decimal('76190.48'), 'faturamento para lucro 24000/0,315')
    ok(e['lucro_no_faturamento'] == Decimal('4050.00'), 'lucro em 70 mil = 22050 - 18000')
    try:
        equilibrio(1000, 0)
        ok(False, 'MC zero deveria dar erro')
    except ErroDado:
        ok(True, 'MC zero dá erro')
    g = giro(70000, 21000, 35, 12, 20)
    ok(g['ciclo_financeiro'] == 27, 'ciclo financeiro 35+12-20')
    ok(g['ncg'] == Decimal('38500.00'), 'NCG = 28000 a receber + 24500 em estoque - 14000 a pagar')
    inv = investimento(7500, expandir_fluxos('900x12'), 1.1)
    ok(inv['payback'] == 9, 'payback simples de 7500 com 900/mês = 9 meses')
    ok(inv['vpl'] > 0, 'VPL positivo a 1,1% a.m.')
    ok(abs(inv['tir_mes'] - Decimal('0.0611')) < Decimal('0.0005'), f'TIR perto de 6,11% a.m. (deu {inv["tir_mes"]:.4f})')
    ok(inv['payback_descontado'] == 9, 'payback descontado a 1,1% a.m. = 9 meses')
    cr = credito(50000, 2650, 24, custos=900)
    ok(cr['total_pago'] == Decimal('63600.00'), 'total pago 2650 x 24')
    ok(Decimal('0.0215') < cr['taxa_mes'] < Decimal('0.0235'), 'taxa do crédito perto de 2,2% a.m.')
    an = antecipacao(10000, 290, 25)
    ok(Decimal('0.0350') < an['taxa_mes'] < Decimal('0.0360'), 'antecipação 2,9% em 25 dias ~ 3,5% a.m.')
    hm = hora_maquina(7000, 12000, 140, 1.00, 700, 4000, 5)
    ok(abs(hm['total'] - Decimal('0.9433')) <= Decimal('0.0001'), f'hora de máquina (0,5833+0,14+0,175) x 1,05 (deu {hm["total"]})')
    dc = desconto(100, 40, 26, 10)
    ok(dc['mc_antes'] == Decimal('34.00') and dc['mc_depois'] == Decimal('26.60'), 'desconto: MC 34,00 -> 26,60')
    ok(abs(dc['vender_a_mais'] - Decimal('0.2782')) < Decimal('0.0005'), f'desconto: vender 27,8% a mais (deu {dc["vender_a_mais"]:.4f})')
    ok(desconto(100, 40, 26, 50)['vender_a_mais'] is None, 'desconto que zera a margem: sem empate possível')
    rt = retirada(9000, 41000, 36000, 30)
    ok(rt['pode_retirar'] == Decimal('5000.00'), 'retirada limitada pelo caixa (5000 < 6300)')
    rt2 = retirada(-100, 50000, 10000)
    ok(rt2['pode_retirar'] == 0, 'sem lucro, sem retirada')
    ex = json.load(open(EXEMPLO, encoding='utf-8'))
    _, r = dre(ex)
    ok(r['receita'] == Decimal('70000.00'), 'DRE exemplo: receita 70 mil')
    ok(r['lucro'] == Decimal('2858.00'), f'DRE exemplo: lucro líquido 2858 (deu {r["lucro"]})')
    cx = caixa(ex)
    ok(cx['menor_semana'].startswith('semana 3 '), f'caixa: semana do aperto é a 3 (deu {cx["menor_semana"]})')
    ok(cx['menor'] == Decimal('17050.00'), f'caixa: menor saldo 17050 (deu {cx["menor"]})')
    ok(cx['abaixo_do_minimo'] == cx['menor_semana'], 'caixa: aviso de abaixo do mínimo na semana 3')
    ok(cx['dias_de_caixa'] == Decimal('10.8'), f'caixa: 10,8 dias de caixa (deu {cx["dias_de_caixa"]})')
    ex2 = json.loads(json.dumps(ex))
    ex2['caixa']['semanas'][2]['saidas']['Filamento (estoque da Black Friday)'] = 12000
    ex2['caixa']['semanas'][4]['saidas']['Filamento, 2ª metade'] = 12000
    cx2 = caixa(ex2)
    ok(cx2['abaixo_do_minimo'] is None and cx2['menor'] == Decimal('22500.00'),
       'caixa: com o filamento em duas vezes, nenhuma semana abaixo do mínimo (menor 22500)')
    for f in falhas:
        print('FALHOU:', f)
    total = conta[0]
    print(f'{total - len(falhas)} de {total} conferências passaram')
    return 1 if falhas else 0


EXEMPLO = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(
    __import__('os').path.abspath(__file__))), 'exemplos', 'empresa_exemplo.json')


def main(argv=None):
    ap = argparse.ArgumentParser(description='Contas da MONETA (seção 29 do prompt).')
    ap.add_argument('--testar', action='store_true', help='roda as conferências do próprio script')
    sub = ap.add_subparsers(dest='cmd')
    a = sub.add_parser('dre'); a.add_argument('arquivo')
    a = sub.add_parser('caixa'); a.add_argument('arquivo')
    a = sub.add_parser('equilibrio'); a.add_argument('--fixo', required=True); a.add_argument('--mc-pct', required=True)
    a.add_argument('--faturamento'); a.add_argument('--lucro-desejado')
    a = sub.add_parser('giro'); a.add_argument('--faturamento-mes', required=True); a.add_argument('--cmv-mes', required=True)
    a.add_argument('--pme', type=float, required=True); a.add_argument('--pmr', type=float, required=True)
    a.add_argument('--pmp', type=float, required=True); a.add_argument('--compras-mes')
    a = sub.add_parser('investimento'); a.add_argument('--valor', required=True); a.add_argument('--fluxos', required=True)
    a.add_argument('--taxa-mes', required=True, help='custo do dinheiro ao mês, em %% (ex.: CDI do mês da base)')
    a = sub.add_parser('credito'); a.add_argument('--liberado', required=True); a.add_argument('--parcela', required=True)
    a.add_argument('--n', type=int, required=True); a.add_argument('--custos', default='0'); a.add_argument('--carencia', type=int, default=0)
    a = sub.add_parser('antecipacao'); a.add_argument('--valor', required=True); a.add_argument('--desconto', required=True)
    a.add_argument('--dias', type=float, required=True)
    a = sub.add_parser('desconto'); a.add_argument('--preco', required=True); a.add_argument('--custo-unidade', required=True)
    a.add_argument('--pct-sobre-preco', required=True, help='imposto + comissão + taxa, em %% do preço'); a.add_argument('--desconto-pct', required=True)
    a = sub.add_parser('hora-maquina'); a.add_argument('--preco', required=True); a.add_argument('--vida-horas', type=float, required=True)
    a.add_argument('--watts', type=float, required=True); a.add_argument('--tarifa', required=True)
    a.add_argument('--manutencao-ano', required=True); a.add_argument('--horas-ano', type=float, required=True)
    a.add_argument('--falha-pct', default='0')
    a = sub.add_parser('retirada'); a.add_argument('--lucro-mes', required=True); a.add_argument('--caixa', required=True)
    a.add_argument('--caixa-minimo', required=True); a.add_argument('--reinvestir-pct', default='0')
    args = ap.parse_args(argv)
    try:
        if args.testar:
            return testar()
        if args.cmd == 'dre':
            imprimir_dre(json.load(open(args.arquivo, encoding='utf-8')))
        elif args.cmd == 'caixa':
            r = caixa(json.load(open(args.arquivo, encoding='utf-8')))
            print('Caixa semana a semana (dados do arquivo)')
            for rot, ent, sai, sal in r['linhas']:
                alerta = '  <- abaixo do mínimo' if sal < r['minimo'] else ''
                print(f'  {rot:<66} entra {brl(ent):>14}  sai {brl(sai):>14}  saldo {brl(sal):>14}{alerta}')
            print(f"  Menor saldo: {brl(r['menor'])} em {r['menor_semana']} · caixa mínimo {brl(r['minimo'])}")
            print(f"  Primeira semana abaixo do mínimo: {r['abaixo_do_minimo'] or 'nenhuma'}")
            print(f"  Saída média por dia: {brl(r['saida_media_dia'])} · dias de caixa hoje: {str(r['dias_de_caixa']).replace('.', ',')}")
        elif args.cmd == 'equilibrio':
            r = equilibrio(args.fixo, args.mc_pct, args.faturamento, args.lucro_desejado)
            print(f"Ponto de equilíbrio: {brl(r['equilibrio'])} de receita no mês (fixo {brl(d(args.fixo))} ÷ MC {str(args.mc_pct).replace('.', ',')}%)")
            if 'margem_seguranca' in r:
                print(f"Margem de segurança em {brl(d(args.faturamento))}: {pct(r['margem_seguranca'])} · lucro {brl(r['lucro_no_faturamento'])}")
            if 'faturamento_para_lucro' in r:
                print(f"Para lucrar {brl(d(args.lucro_desejado))} no mês: {brl(r['faturamento_para_lucro'])} de receita")
        elif args.cmd == 'giro':
            r = giro(args.faturamento_mes, args.cmv_mes, args.pme, args.pmr, args.pmp, args.compras_mes)
            print(f"Ciclo operacional: {float(r['ciclo_operacional']):g} dias · ciclo financeiro: {float(r['ciclo_financeiro']):g} dias")
            print(f"A receber {brl(r['a_receber'])} + em estoque {brl(r['em_estoque'])} - a pagar {brl(r['a_pagar'])}")
            print(f"Necessidade de capital de giro: {brl(r['ncg'])}")
        elif args.cmd == 'investimento':
            r = investimento(args.valor, expandir_fluxos(args.fluxos), args.taxa_mes)
            print(f"Investe {brl(d(args.valor))}; entram {brl(r['total_entra'])} em {r['n']} meses (custo do dinheiro {str(args.taxa_mes).replace('.', ',')}% a.m.)")
            print(f"Payback simples: {r['payback'] or 'não se paga no período'} meses · descontado: {r['payback_descontado'] or 'não se paga'} meses")
            print(f"VPL: {brl(r['vpl'])} · TIR: {pct(r['tir_mes'], 2) if r['tir_mes'] is not None else 'sem TIR'} a.m."
                  + (f" ({pct(r['tir_ano'])} a.a.)" if r['tir_ano'] is not None else ''))
        elif args.cmd == 'credito':
            r = credito(args.liberado, args.parcela, args.n, args.custos, args.carencia)
            print(f"Cai na conta {brl(r['liquido'])}; paga {brl(r['total_pago'])}; custo total {brl(r['juros_e_custos'])}")
            print(f"Custo efetivo: {pct(r['taxa_mes'], 2)} a.m. ({pct(r['taxa_ano'])} a.a.), pelas parcelas e pelo que caiu de fato")
        elif args.cmd == 'antecipacao':
            r = antecipacao(args.valor, args.desconto, args.dias)
            print(f"Recebe {brl(r['recebe'])} agora em vez de {brl(d(args.valor))} em {args.dias:g} dias")
            print(f"Custo: {pct(r['taxa_periodo'], 2)} no período = {pct(r['taxa_mes'], 2)} a.m. ({pct(r['taxa_ano'])} a.a.)")
        elif args.cmd == 'desconto':
            r = desconto(args.preco, args.custo_unidade, args.pct_sobre_preco, args.desconto_pct)
            print(f"Preço {brl(d(args.preco))} -> {brl(r['preco_com_desconto'])}: margem por unidade {brl(r['mc_antes'])} -> {brl(r['mc_depois'])}")
            if r['vender_a_mais'] is None:
                print('Com este desconto cada venda dá prejuízo: não existe volume que empate')
            else:
                print(f"Para empatar a margem total, vender {pct(r['vender_a_mais'])} a mais")
        elif args.cmd == 'hora-maquina':
            r = hora_maquina(args.preco, args.vida_horas, args.watts, args.tarifa, args.manutencao_ano, args.horas_ano, args.falha_pct)
            v = lambda x: str(x).replace('.', ',')
            print(f"Hora de máquina: R$ {v(r['total'])} = depreciação {v(r['depreciacao'])} + energia {v(r['energia'])}"
                  f" + manutenção {v(r['manutencao'])} + falha {v(r['falha'])} (por hora impressa)")
        elif args.cmd == 'retirada':
            r = retirada(args.lucro_mes, args.caixa, args.caixa_minimo, args.reinvestir_pct)
            print(f"Pode retirar: {brl(r['pode_retirar'])} ({r['motivo']})")
            if 'pelo_lucro' in r:
                print(f"  pelo lucro: {brl(r['pelo_lucro'])} · pelo caixa acima do mínimo: {brl(r['pelo_caixa'])}")
        else:
            ap.print_help()
        return 0
    except ErroDado as e:
        print('Erro de dado:', e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
