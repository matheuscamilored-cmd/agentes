#!/usr/bin/env python3
"""Contas do NESTOR (NESTOR v1.0, seção 26).

Faz as contas de imposto que o NESTOR nunca faz de cabeça, sempre mostrando a tabela e os dados usados:
alíquota efetiva do Simples Nacional (anexo, faixa, parcela a deduzir, partilha dos Anexos I e II, receita com
ICMS já pago por substituição), fator R, Lucro Presumido federal do trimestre, comparação de bolso entre o
Simples e o Presumido, pró-labore (INSS do sócio e IRRF de 2026 com a redução da Lei 15.270/2025), retenção
sobre lucros e dividendos de 2026 e o crédito de IBS e CBS que o cliente empresa toma ao comprar de quem está
no Simples (2027 e 2028). As tabelas são as da base de 11/11/2026 (parte G); quando a lei mudar, muda-se a
base e as tabelas daqui, e roda-se --testar. É conta para aconselhar: quem fecha a guia e assina é o contador.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 NESTOR/scripts/calcular_impostos.py simples --anexo II --rbt12 330000 --receita-mes 70000
  python3 NESTOR/scripts/calcular_impostos.py simples --anexo I --rbt12 600000 --receita-mes 10000 --receita-st 10000
  python3 NESTOR/scripts/calcular_impostos.py fator-r --folha12 70000 --rbt12 240000
  python3 NESTOR/scripts/calcular_impostos.py presumido --receita-trimestre 300000 --atividade comercio
  python3 NESTOR/scripts/calcular_impostos.py comparar --anexo II --rbt12 330000 --receita-ano 840000 \
          --folha-ano 117600 --atividade industria --icms-pct 12 --ipi-pct 0
  python3 NESTOR/scripts/calcular_impostos.py pro-labore --valor 7000
  python3 NESTOR/scripts/calcular_impostos.py dividendos --valor-mes 60000
  python3 NESTOR/scripts/calcular_impostos.py credito-cliente --anexo I --rbt12 180000
  python3 NESTOR/scripts/calcular_impostos.py --testar
Erro de dado para com uma mensagem que diz o que corrigir (código de saída 2).
"""
import argparse
import sys
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal('0.01')
D = Decimal

# ------------------------------------------------------------ tabelas (base de 11/11/2026, parte G)
# Simples Nacional: LC 123/2006, Anexos I a V (redação da LC 155/2016), válidos em 2026.
# (limite superior da faixa, alíquota nominal %, parcela a deduzir R$)
ANEXOS = {
    'I':   [(180000, '4.00', 0), (360000, '7.30', 5940), (720000, '9.50', 13860), (1800000, '10.70', 22500),
            (3600000, '14.30', 87300), (4800000, '19.00', 378000)],
    'II':  [(180000, '4.50', 0), (360000, '7.80', 5940), (720000, '10.00', 13860), (1800000, '11.20', 22500),
            (3600000, '14.70', 85500), (4800000, '30.00', 720000)],
    'III': [(180000, '6.00', 0), (360000, '11.20', 9360), (720000, '13.50', 17640), (1800000, '16.00', 35640),
            (3600000, '21.00', 125640), (4800000, '33.00', 648000)],
    'IV':  [(180000, '4.50', 0), (360000, '9.00', 8100), (720000, '10.20', 12420), (1800000, '14.00', 39780),
            (3600000, '22.00', 183780), (4800000, '33.00', 828000)],
    'V':   [(180000, '15.50', 0), (360000, '18.00', 4500), (720000, '19.50', 9900), (1800000, '20.50', 17100),
            (3600000, '23.00', 62100), (4800000, '30.50', 540000)],
}
# Partilha do DAS em 2026 (% do valor do DAS), faixas 1 a 5 e faixa 6. Só I e II nesta versão.
PARTILHA = {
    'I': ({'IRPJ': '5.50', 'CSLL': '3.50', 'Cofins': '12.74', 'PIS': '2.76', 'CPP': '41.50', 'ICMS': '34.00'},
          {'IRPJ': '13.50', 'CSLL': '10.00', 'Cofins': '28.27', 'PIS': '6.13', 'CPP': '42.10', 'ICMS': '0'}),
    'II': ({'IRPJ': '5.50', 'CSLL': '3.50', 'Cofins': '11.51', 'PIS': '2.49', 'CPP': '37.50', 'IPI': '7.50', 'ICMS': '32.00'},
           {'IRPJ': '8.50', 'CSLL': '7.50', 'Cofins': '20.96', 'PIS': '4.54', 'CPP': '23.50', 'IPI': '35.00', 'ICMS': '0'}),
}
# 2027 e 2028, Anexo I (faixas 1 a 5): CBS 15,33% + IBS 0,17% do DAS (no lugar de PIS e Cofins, 15,50%).
CBS_IBS_NO_DAS_2027 = {'I': D('15.50')}
CBS_IBS_REGULAR_2027_ESTIMADA = D('9.21')   # CBS de referência estimada 9,21 - 0,1 + IBS 0,1 [ESTIMATIVA]
LIMITE_SIMPLES = D(4800000)
SUBLIMITE_ICMS_ISS = D(3600000)
LIMITE_MEI = D(81000)

# Lucro Presumido (federal; até 2026 PIS e Cofins cumulativos)
PRESUNCAO = {'comercio': ('8', '12'), 'industria': ('8', '12'), 'servicos': ('32', '32')}
IRPJ, ADICIONAL, LIMITE_ADICIONAL_TRI = D('0.15'), D('0.10'), D(60000)
CSLL, PIS_CUM, COFINS_CUM = D('0.09'), D('0.0065'), D('0.03')
LC224_LIMITE_ANO = D(5000000)

# INSS e IRRF de 2026
TETO_INSS = D('8475.55')
INSS_SOCIO = D('0.11')
IRRF_2026 = [(D('2428.80'), D('0'), D('0')), (D('2826.65'), D('0.075'), D('182.16')),
             (D('3751.05'), D('0.15'), D('394.16')), (D('4664.68'), D('0.225'), D('675.49')),
             (None, D('0.275'), D('908.73'))]
DEPENDENTE = D('189.59')
SIMPLIFICADO = D('607.20')
REDUCAO_ATE_5000 = D('312.89')
CPP_FORA = D('0.20')

# Lucros e dividendos (Lei 15.270/2025)
DIVIDENDO_LIMITE_MES = D(50000)
DIVIDENDO_RETENCAO = D('0.10')


class ErroDado(Exception):
    pass


def d(x):
    try:
        return D(str(x)).quantize(CENT, rounding=ROUND_HALF_UP)
    except Exception:
        raise ErroDado(f'valor inválido: {x!r} (use número com ponto, ex.: 1234.56)')


def brl(v):
    v = D(v).quantize(CENT, rounding=ROUND_HALF_UP)
    s = f'{abs(v):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return ('-R$ ' if v < 0 else 'R$ ') + s


def pct(v, casas=2):
    q = D(1).scaleb(-casas)
    return f'{(D(v) * 100).quantize(q, rounding=ROUND_HALF_UP)}%'.replace('.', ',')


# ------------------------------------------------------------ Simples Nacional (seção 9)
def simples(anexo, rbt12, receita_mes=None, receita_st=0):
    anexo = str(anexo).upper()
    if anexo not in ANEXOS:
        raise ErroDado('anexo precisa ser I, II, III, IV ou V')
    r = d(rbt12)
    if r <= 0:
        raise ErroDado('RBT12 precisa ser maior que zero (empresa no primeiro ano: o contador proporcionaliza; seção 9.2)')
    avisos = []
    if r > LIMITE_SIMPLES:
        raise ErroDado(f'RBT12 de {brl(r)} passa do limite do Simples ({brl(LIMITE_SIMPLES)}): fale com o contador já (seção 9.6)')
    if r > SUBLIMITE_ICMS_ISS:
        avisos.append('acima do sublimite de R$ 3,6 milhões: ICMS e ISS saem do DAS e são pagos por fora (seção 9.6)')
    faixa = next(i for i, (lim, _, _) in enumerate(ANEXOS[anexo], 1) if r <= lim)
    lim, nom, pd = ANEXOS[anexo][faixa - 1]
    nom, pd = D(nom) / 100, D(pd)
    efetiva = (r * nom - pd) / r
    out = {'anexo': anexo, 'faixa': faixa, 'nominal': nom, 'deduzir': pd, 'efetiva': efetiva, 'avisos': avisos}
    if anexo in PARTILHA:
        out['partilha'] = PARTILHA[anexo][0 if faixa < 6 else 1]
    if receita_mes is not None:
        rm, st = d(receita_mes), d(receita_st)
        if st > rm:
            raise ErroDado('receita com ICMS por substituição (receita-st) não pode ser maior que a receita do mês')
        das = rm * efetiva
        if st > 0:
            if anexo not in PARTILHA:
                raise ErroDado('segregação de ICMS por substituição só está no script para os Anexos I e II')
            icms_share = D(out['partilha']['ICMS']) / 100
            das = (rm - st) * efetiva + st * efetiva * (1 - icms_share)
        out['das'] = das.quantize(CENT, rounding=ROUND_HALF_UP)
        out['receita_mes'] = rm
    return out


def fator_r(folha12, rbt12):
    f, r = d(folha12), d(rbt12)
    if r <= 0:
        raise ErroDado('RBT12 precisa ser maior que zero')
    razao = f / r
    return {'razao': razao, 'anexo': 'III' if razao >= D('0.28') else 'V'}


# ------------------------------------------------------------ Lucro Presumido (seção 10)
def presumido(receita_trimestre, atividade, receita_ano=None):
    if atividade not in PRESUNCAO:
        raise ErroDado('atividade precisa ser comercio, industria ou servicos')
    rt = d(receita_trimestre)
    p_irpj, p_csll = (D(x) / 100 for x in PRESUNCAO[atividade])
    base_ir, base_cs = rt * p_irpj, rt * p_csll
    irpj = base_ir * IRPJ
    adic = max(D(0), base_ir - LIMITE_ADICIONAL_TRI) * ADICIONAL
    csll = base_cs * CSLL
    pis, cofins = rt * PIS_CUM, rt * COFINS_CUM
    q = lambda v: v.quantize(CENT, rounding=ROUND_HALF_UP)
    total = q(irpj) + q(adic) + q(csll) + q(pis) + q(cofins)
    avisos = []
    if receita_ano is not None and d(receita_ano) > LC224_LIMITE_ANO:
        avisos.append('receita do ano acima de R$ 5 milhões: a LC 224/2025 sobe em 10% a presunção sobre o '
                      'excedente (IRPJ desde 01/01/2026, CSLL desde 01/04/2026), com liminares e ADIs no STF; '
                      'este cálculo NÃO aplicou o acréscimo (seção 10.3)')
    return {'irpj': q(irpj), 'adicional': q(adic), 'csll': q(csll), 'pis': q(pis), 'cofins': q(cofins),
            'total': total, 'pct': total / rt if rt > 0 else D(0), 'avisos': avisos}


def comparar(anexo, rbt12, receita_ano, folha_ano, atividade, icms_pct=0, ipi_pct=0, cpp_pct='27.8'):
    """Comparação de bolso: Simples (alíquota efetiva x receita do ano) contra Presumido (federal + CPP sobre a
    folha + ICMS e IPI informados por fora). ESTIMATIVA: o contador refaz com os números reais (seção 10.4)."""
    s = simples(anexo, rbt12)
    ra = d(receita_ano)
    simples_total = (ra * s['efetiva']).quantize(CENT, rounding=ROUND_HALF_UP)
    tri = presumido(ra / 4, atividade, receita_ano=ra)
    pres_fed = tri['total'] * 4
    cpp = (d(folha_ano) * D(str(cpp_pct)) / 100).quantize(CENT, rounding=ROUND_HALF_UP)
    icms = (ra * D(str(icms_pct)) / 100).quantize(CENT, rounding=ROUND_HALF_UP)
    ipi = (ra * D(str(ipi_pct)) / 100).quantize(CENT, rounding=ROUND_HALF_UP)
    pres_total = pres_fed + cpp + icms + ipi
    return {'simples': simples_total, 'simples_pct': s['efetiva'], 'presumido_federal': pres_fed, 'cpp': cpp,
            'icms': icms, 'ipi': ipi, 'presumido': pres_total, 'presumido_pct': pres_total / ra,
            'diferenca': pres_total - simples_total, 'avisos': tri['avisos']}


# ------------------------------------------------------------ pró-labore (seção 14)
def irrf_tabela(base):
    for teto, aliq, ded in IRRF_2026:
        if teto is None or base <= teto:
            return max(D(0), base * aliq - ded)


def pro_labore(valor, dependentes=0, cpp_fora=False):
    v = d(valor)
    if v < 0:
        raise ErroDado('pró-labore não pode ser negativo')
    inss = (min(v, TETO_INSS) * INSS_SOCIO).quantize(CENT, rounding=ROUND_HALF_UP)
    legal = inss + DEPENDENTE * int(dependentes)
    deducao = max(legal, SIMPLIFICADO)
    base = max(D(0), v - deducao)
    imposto = irrf_tabela(base).quantize(CENT, rounding=ROUND_HALF_UP)
    if v <= 5000:
        reducao = min(imposto, REDUCAO_ATE_5000)
    elif v <= D('7350'):
        reducao = min(imposto, max(D(0), D('978.62') - D('0.133145') * v)).quantize(CENT, rounding=ROUND_HALF_UP)
    else:
        reducao = D(0)
    ir = imposto - reducao
    cpp = (v * CPP_FORA).quantize(CENT, rounding=ROUND_HALF_UP) if cpp_fora else D(0)
    return {'inss': inss, 'deducao': deducao, 'usou': 'simplificado' if deducao == SIMPLIFICADO and legal < SIMPLIFICADO else 'legal',
            'base': base, 'imposto_tabela': imposto, 'reducao': reducao, 'irrf': ir, 'liquido': v - inss - ir,
            'cpp_empresa': cpp, 'custo_empresa': v + cpp}


# ------------------------------------------------------------ dividendos (seção 15)
def dividendos(valor_mes):
    v = d(valor_mes)
    ret = (v * DIVIDENDO_RETENCAO).quantize(CENT, rounding=ROUND_HALF_UP) if v > DIVIDENDO_LIMITE_MES else D(0)
    return {'valor': v, 'retencao': ret, 'liquido': v - ret}


# ------------------------------------------------------------ crédito do cliente na reforma (seção 13)
def credito_cliente(anexo, rbt12):
    anexo = str(anexo).upper()
    if anexo not in CBS_IBS_NO_DAS_2027:
        raise ErroDado('a partilha de CBS e IBS de 2027 só está no script para o Anexo I (base G); peça ao contador a do seu anexo')
    s = simples(anexo, rbt12)
    if s['faixa'] == 6:
        raise ErroDado('faixa 6: a partilha é outra; não está no script')
    das_cred = s['efetiva'] * CBS_IBS_NO_DAS_2027[anexo] / 100
    regular = CBS_IBS_REGULAR_2027_ESTIMADA / 100
    return {'efetiva': s['efetiva'], 'credito_no_das': das_cred, 'credito_regular': regular,
            'vezes': regular / das_cred if das_cred > 0 else None}


# ------------------------------------------------------------ testes
def testar():
    falhas, conta = [], [0]

    def ok(cond, nome):
        conta[0] += 1
        if not cond:
            falhas.append(nome)

    s = simples('II', 330000, 70000)
    ok(s['faixa'] == 2 and s['efetiva'] == D('0.06'), f'Anexo II com RBT12 de 330 mil: faixa 2, 6,00% (deu {s["efetiva"]})')
    ok(s['das'] == D('4200.00'), 'DAS de 70 mil a 6% = 4.200 (o mesmo da DRE de exemplo da MONETA)')
    ok(abs(simples('I', 840000)['efetiva'] - D('0.080214')) < D('0.000001'), 'Anexo I com 840 mil: 8,0214%')
    ok(abs(simples('II', 840000)['efetiva'] - D('0.085214')) < D('0.000001'), 'Anexo II com 840 mil: 8,5214%')
    ok(simples('III', 180000)['efetiva'] == D('0.06'), 'Anexo III faixa 1: 6%')
    ok(simples('I', 180000.01)['faixa'] == 2, 'RBT12 de 180.000,01 já é faixa 2')
    s2 = simples('I', 600000, 10000, 10000)
    ok(s2['das'] == D('474.54'), f'Anexo I, 600 mil, 10 mil com ICMS-ST: DAS sem a parte do ICMS = 474,54 (deu {s2["das"]})')
    ok(sum(D(v) for v in PARTILHA['I'][0].values()) == 100 and sum(D(v) for v in PARTILHA['II'][1].values()) == 100,
       'partilhas somam 100%')
    ok(simples('I', 4000000)['avisos'], 'acima de 3,6 milhões: aviso do sublimite')
    try:
        simples('I', 5000000)
        ok(False, 'acima de 4,8 milhões deveria dar erro')
    except ErroDado:
        ok(True, 'acima de 4,8 milhões dá erro')
    fr = fator_r(70000, 240000)
    ok(fr['anexo'] == 'III' and abs(fr['razao'] - D('0.2917')) < D('0.0001'), 'fator R 29,17%: Anexo III')
    ok(fator_r(60000, 240000)['anexo'] == 'V', 'fator R 25%: Anexo V')
    pc = presumido(300000, 'comercio')
    ok(pc['total'] == D('17790.00'), f'Presumido comércio, trimestre de 300 mil: 17.790 (deu {pc["total"]})')
    ps = presumido(300000, 'servicos')
    ok(ps['adicional'] == D('3600.00') and ps['total'] == D('37590.00'), f'Presumido serviços: adicional 3.600, total 37.590 (deu {ps["total"]})')
    ok(presumido(1500000, 'comercio', receita_ano=6000000)['avisos'], 'aviso da LC 224/2025 acima de 5 milhões')
    p1 = pro_labore(5000)
    ok(p1['inss'] == D('550.00') and p1['irrf'] == 0 and p1['liquido'] == D('4450.00'), f'pró-labore de 5 mil: IR zero (deu {p1["irrf"]})')
    p2 = pro_labore(7000)
    ok(p2['irrf'] == D('757.91') and p2['liquido'] == D('5472.09'), f'pró-labore de 7 mil: IR 757,91 (deu {p2["irrf"]})')
    p3 = pro_labore(10000, cpp_fora=True)
    ok(p3['inss'] == D('932.31') and p3['irrf'] == D('1584.88') and p3['custo_empresa'] == D('12000.00'),
       f'pró-labore de 10 mil: INSS no teto 932,31, IR 1.584,88, CPP 20% fora do Simples (deu {p3["inss"]}, {p3["irrf"]})')
    ok(dividendos(60000)['retencao'] == D('6000.00'), 'dividendo de 60 mil no mês: 10% sobre o total = 6.000')
    ok(dividendos(50000)['retencao'] == 0, 'dividendo de 50 mil: sem retenção')
    cc = credito_cliente('I', 180000)
    ok(abs(cc['credito_no_das'] - D('0.0062')) < D('0.00001'), 'crédito do cliente que compra do Simples Anexo I faixa 1: 0,62%')
    cp = comparar('II', 330000, 840000, 117600, 'industria', icms_pct=12)
    ok(cp['simples'] == D('50400.00') and cp['presumido'] > cp['simples'], f'comparação de bolso: Simples 50.400 (deu {cp["simples"]})')
    for f in falhas:
        print('FALHOU:', f)
    print(f'{conta[0] - len(falhas)} de {conta[0]} conferências passaram')
    return 1 if falhas else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Contas do NESTOR (seção 26 do prompt).')
    ap.add_argument('--testar', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    a = sub.add_parser('simples'); a.add_argument('--anexo', required=True); a.add_argument('--rbt12', required=True)
    a.add_argument('--receita-mes'); a.add_argument('--receita-st', default='0', help='parte da receita do mês com ICMS já pago por substituição')
    a = sub.add_parser('fator-r'); a.add_argument('--folha12', required=True); a.add_argument('--rbt12', required=True)
    a = sub.add_parser('presumido'); a.add_argument('--receita-trimestre', required=True)
    a.add_argument('--atividade', required=True, choices=sorted(PRESUNCAO)); a.add_argument('--receita-ano')
    a = sub.add_parser('comparar'); a.add_argument('--anexo', required=True); a.add_argument('--rbt12', required=True)
    a.add_argument('--receita-ano', required=True); a.add_argument('--folha-ano', required=True)
    a.add_argument('--atividade', required=True, choices=sorted(PRESUNCAO)); a.add_argument('--icms-pct', default='0')
    a.add_argument('--ipi-pct', default='0'); a.add_argument('--cpp-pct', default='27.8')
    a = sub.add_parser('pro-labore'); a.add_argument('--valor', required=True); a.add_argument('--dependentes', type=int, default=0)
    a.add_argument('--cpp-fora', action='store_true', help='empresa fora do Simples ou no Anexo IV: 20%% de CPP sobre o pró-labore')
    a = sub.add_parser('dividendos'); a.add_argument('--valor-mes', required=True)
    a = sub.add_parser('credito-cliente'); a.add_argument('--anexo', required=True); a.add_argument('--rbt12', required=True)
    args = ap.parse_args(argv)
    try:
        if args.testar:
            return testar()
        if args.cmd == 'simples':
            r = simples(args.anexo, args.rbt12, args.receita_mes, args.receita_st)
            print(f"Simples, Anexo {r['anexo']}, RBT12 {brl(d(args.rbt12))} (tabela da base de 11/11/2026)")
            print(f"  Faixa {r['faixa']}: alíquota nominal {pct(r['nominal'])}, parcela a deduzir {brl(r['deduzir'])}")
            print(f"  Alíquota efetiva = ({brl(d(args.rbt12))} x {pct(r['nominal'])} - {brl(r['deduzir'])}) / {brl(d(args.rbt12))} = {pct(r['efetiva'], 4)}")
            if 'das' in r:
                print(f"  DAS sobre {brl(r['receita_mes'])}: {brl(r['das'])}" + (' (com a parte do ICMS tirada da receita com ICMS-ST)' if d(args.receita_st) > 0 else ''))
            if 'partilha' in r:
                print('  Partilha do DAS: ' + ', '.join(f'{k} {v.replace(".", ",")}%' for k, v in r['partilha'].items()))
            for a_ in r['avisos']:
                print('  Aviso:', a_)
        elif args.cmd == 'fator-r':
            r = fator_r(args.folha12, args.rbt12)
            print(f"Fator R = folha de 12 meses ÷ RBT12 = {pct(r['razao'])} → Anexo {r['anexo']} (28% ou mais: III; abaixo: V)")
        elif args.cmd == 'presumido':
            r = presumido(args.receita_trimestre, args.atividade, args.receita_ano)
            print(f"Lucro Presumido, {args.atividade}, trimestre de {brl(d(args.receita_trimestre))} (federal, PIS e Cofins cumulativos de 2026)")
            print(f"  IRPJ {brl(r['irpj'])} + adicional {brl(r['adicional'])} + CSLL {brl(r['csll'])} + PIS {brl(r['pis'])} + Cofins {brl(r['cofins'])}")
            print(f"  Total {brl(r['total'])} = {pct(r['pct'])} da receita (sem ICMS, ISS, IPI e CPP da folha)")
            for a_ in r['avisos']:
                print('  Aviso:', a_)
        elif args.cmd == 'comparar':
            r = comparar(args.anexo, args.rbt12, args.receita_ano, args.folha_ano, args.atividade, args.icms_pct, args.ipi_pct, args.cpp_pct)
            print('Comparação de bolso (ESTIMATIVA; o contador refaz com os números reais)')
            print(f"  Simples: {brl(r['simples'])} ({pct(r['simples_pct'])} da receita do ano, pela alíquota de hoje)")
            print(f"  Presumido: {brl(r['presumido'])} ({pct(r['presumido_pct'])}) = federal {brl(r['presumido_federal'])} + CPP da folha {brl(r['cpp'])} + ICMS {brl(r['icms'])} + IPI {brl(r['ipi'])}")
            print(f"  Diferença: o Presumido custa {brl(r['diferenca'])} a mais no ano" if r['diferenca'] >= 0 else f"  Diferença: o Presumido custa {brl(-r['diferenca'])} a menos no ano")
            for a_ in r['avisos']:
                print('  Aviso:', a_)
        elif args.cmd == 'pro-labore':
            r = pro_labore(args.valor, args.dependentes, args.cpp_fora)
            print(f"Pró-labore de {brl(d(args.valor))} (tabelas de 2026)")
            print(f"  INSS do sócio (11% até o teto): {brl(r['inss'])}")
            print(f"  IRRF: base {brl(r['base'])} (dedução {r['usou']} de {brl(r['deducao'])}), tabela {brl(r['imposto_tabela'])}, redução da Lei 15.270 {brl(r['reducao'])} → {brl(r['irrf'])}")
            print(f"  Líquido para o sócio: {brl(r['liquido'])}" + (f" · custo para a empresa com CPP de 20%: {brl(r['custo_empresa'])}" if args.cpp_fora else ''))
        elif args.cmd == 'dividendos':
            r = dividendos(args.valor_mes)
            print(f"Lucro distribuído no mês, pela mesma empresa, à mesma pessoa: {brl(r['valor'])}")
            print(f"  Retenção de 10% (acima de R$ 50.000,00 no mês, sobre o total): {brl(r['retencao'])} · líquido {brl(r['liquido'])}")
            print('  Simples Nacional: aplicação discutida (base C do NESTOR); confirme com o contador antes de pagar')
        elif args.cmd == 'credito-cliente':
            r = credito_cliente(args.anexo, args.rbt12)
            print(f"Crédito de CBS e IBS que o cliente empresa toma em 2027 e 2028 ao comprar de quem está no Simples (Anexo {args.anexo.upper()}):")
            print(f"  Pelo DAS: {pct(r['credito_no_das'], 3)} do preço (efetiva {pct(r['efetiva'])} x 15,50% de CBS e IBS no DAS)")
            print(f"  Pelo regime regular (Simples híbrido): perto de {pct(r['credito_regular'])} (ESTIMATIVA: a alíquota de referência ainda não foi fixada)")
            if r['vezes']:
                print(f"  O cliente empresa toma perto de {str(r['vezes'].quantize(D('0.1'))).replace('.', ',')} vezes mais crédito no regime regular")
        else:
            ap.print_help()
        return 0
    except ErroDado as e:
        print('Erro de dado:', e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
