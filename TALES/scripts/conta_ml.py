"""A conta de uma venda no Mercado Livre (TALES, seção 9 do prompt): quanto o Mercado Livre fica, quanto sobra,
o preço de empate e as linhas de ACOS e ROAS de um anúncio.

uso:  python3 TALES/scripts/conta_ml.py --preco 49.90 --peso 0.3
      python3 TALES/scripts/conta_ml.py --preco 49.90 --peso 0.3 --custo 12 --imposto 6 --tipo premium
      python3 TALES/scripts/conta_ml.py --preco 79 --peso 0.4 --vizinhas        (faixas mortas em volta do preço)
      python3 TALES/scripts/conta_ml.py --preco 59 --dims 20x15x10 --peso 0.25  (peso cobrado = maior entre real e cubado)
      python3 TALES/scripts/conta_ml.py --preco 39.9 --peso 0.3 --modalidade flex --entrega 9 --bonus 7.99
      python3 TALES/scripts/conta_ml.py --preco 39.9 --peso 0.3 --full-dias 90 --tamanho pequeno
      python3 TALES/scripts/conta_ml.py --preco 78.99 --peso 0.3 --custo 14 --ficha --loja X --produto MLB123
                                                          (a ficha do canal para o MIDAS, seção 21)
      python3 TALES/scripts/conta_ml.py --conferir        (roda os exemplos da base e confere a tabela)
      python3 TALES/scripts/conta_ml.py --base TALES/TALES_base_2026_11_03.md ...  (outra base)
Python 3, sem instalar nada. Lê a tabela do bloco JSON da parte G da base de data mais recente da pasta TALES/
(entre <!-- tabela-ml:inicio --> e <!-- tabela-ml:fim -->). ERRO para a conta; AVISO é para olhar e decidir;
[CONFERIR] é dado que falta; a força de cada número vem da base e sai junto.

Convenções (iguais às da seção 9 do prompt):
- Tarifa de venda = % do tipo de anúncio na categoria × preço (arredondada para o centavo).
- Custo de envio (Full, Coleta, Agência) pela tabela de peso × faixa de preço da reputação verde; abaixo do
  mínimo do frete grátis, no máximo metade do preço. Amarela, laranja e vermelha: fator estimado a partir da
  única linha conhecida da tabela (sai [ESTIMATIVA]).
- Flex e envio próprio: custo fixo por unidade abaixo de R$ 79, mais o custo da sua entrega, menos o bônus
  do Flex (você informa os dois).
- c = sobra antes do Ads ÷ preço. Linha vermelha (empate do Ads): ACOS = c, ROAS = 1 ÷ c. Linha amarela
  (sobra o lucro combinado): ACOS = c − lucro, ROAS = 1 ÷ (c − lucro). Linha verde (pode acelerar):
  ROAS = amarela × 1,30, ACOS = 1 ÷ ROAS verde. As mesmas linhas da Central de Lojas e do ARGOS.
"""
import argparse
import glob
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.dirname(AQUI)
INICIO, FIM = '<!-- tabela-ml:inicio -->', '<!-- tabela-ml:fim -->'


def cent(x):
    return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def brl(x):
    s = f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return f'R$ {s}'


def pct(x):
    return f'{x * 100:.1f}%'.replace('.', ',')


def num(x, casas=2):
    return f'{x:.{casas}f}'.replace('.', ',')


def base_mais_nova():
    fs = glob.glob(os.path.join(PASTA, 'TALES_base_*.md'))
    if not fs:
        sys.exit('ERRO: nenhuma base TALES_base_*.md na pasta TALES/.')

    def chave(f):
        m = re.search(r'TALES_base_(\d{4})_(\d{2})_(\d{2})(_([b-z]))?\.md$', os.path.basename(f))
        return (m.group(1), m.group(2), m.group(3), m.group(5) or '') if m else ('0', '0', '0', '')
    return max(fs, key=chave)


def ler_tabela(caminho):
    txt = open(caminho, encoding='utf-8').read()
    if INICIO not in txt or FIM not in txt:
        sys.exit(f'ERRO: a base {caminho} não tem o bloco {INICIO} ... {FIM} (parte G).')
    bloco = txt.split(INICIO, 1)[1].split(FIM, 1)[0]
    bloco = bloco.strip().removeprefix('```json').removeprefix('```').removesuffix('```').strip()
    try:
        return json.loads(bloco)
    except json.JSONDecodeError as e:
        sys.exit(f'ERRO: o JSON da tabela na base {caminho} não abre: {e}')


def faixa_preco(t, preco):
    for i, (de, ate) in enumerate(t['faixas_preco']):
        if ate is None or preco <= ate + 1e-9:
            if preco >= de - 1e-9:
                return i
    return len(t['faixas_preco']) - 1


def linha_peso(t, peso):
    for i, limite in enumerate(t['custo_envio_verde']['pesos_kg']):
        if peso <= limite + 1e-9:
            return i
    return None


def tarifa_pct(t, categoria, tipo, tarifa_manual):
    if tarifa_manual is not None:
        return tarifa_manual / 100, 'informada por você'
    cats = t['tarifa_venda']['categorias']
    if categoria not in cats:
        sys.exit(f'ERRO: categoria "{categoria}" não está na base. Use --tarifa com o % do painel, ou uma de: '
                 + ', '.join(sorted(cats)))
    c = cats[categoria]
    return c[tipo] / 100, f"{c['nome']}, {tipo}: {c[tipo]}% · {c.get('forca', t['tarifa_venda']['forca'])} · {c.get('nota', '')}".rstrip(' ·')


def custo_envio(t, preco, peso, reputacao, avisos):
    """Custo de envio que o vendedor paga no Full, na Coleta e na Agência."""
    i = linha_peso(t, peso)
    if i is None:
        avisos.append(f"[CONFERIR] peso cobrado de {peso} kg passa do que a base tem (até "
                      f"{t['custo_envio_verde']['pesos_kg'][-1]} kg): use o simulador de custos do painel.")
        return None, 'fora da tabela'
    j = faixa_preco(t, preco)
    valor = t['custo_envio_verde']['valores'][i][j]
    fonte = t['custo_envio_verde']['forca']
    if reputacao != 'verde':
        f = t['fator_reputacao'][reputacao]
        fator = f['a_partir_79'] if preco >= 79 - 1e-9 else f['abaixo_79']
        valor = valor * fator
        avisos.append(f"[ESTIMATIVA] reputação {reputacao}: custo de envio da verde × {num(fator, 3)} "
                      f"(fator tirado de uma linha só da tabela, base parte G); confira no simulador.")
        fonte += ' + [ESTIMATIVA]'
    if preco < t['frete_gratis_minimo'] - 1e-9:
        teto = preco / 2
        if valor > teto:
            valor = teto
        avisos.append('[CONFERIR] abaixo de R$ 19 as fontes discordam: uma diz que o comprador paga o frete e o '
                      'vendedor não paga nada; outras dizem que o vendedor paga o custo de envio até metade do '
                      'preço (a conta usa esta, a mais cara para a loja; base A1).')
    return cent(valor), fonte


def custo_fixo_flex(t, preco):
    for de, ate, v in t['custo_fixo_flex_proprio']['faixas']:
        if preco >= de - 1e-9 and (ate is None or preco <= ate + 1e-9):
            return v
    return 0.0


def conta(t, a, preco, avisos, mostrar=True):
    tp, tfonte = tarifa_pct(t, a.categoria, a.tipo, a.tarifa)
    tarifa = cent(preco * tp)
    peso = a.peso
    if a.dims:
        try:
            c, l, h = (float(x.replace(',', '.')) for x in a.dims.lower().split('x'))
        except ValueError:
            sys.exit('ERRO: --dims no formato 20x15x10 (cm).')
        cubado = c * l * h / t['cubagem']['divisor']
        if cubado > peso:
            avisos.append(f"peso cubado {num(cubado, 3)} kg > peso real {num(peso, 3)} kg: a conta usa o cubado "
                          f"(divisor {t['cubagem']['divisor']} {t['cubagem']['forca']}).")
            peso = cubado
    if peso is None:
        sys.exit('ERRO: falta --peso (kg, embalado). Sem peso a conta abaixo e acima de R$ 79 não fecha.')
    envio = fixo = 0.0
    efonte = ''
    if a.modalidade in ('full', 'coleta', 'agencia'):
        envio, efonte = custo_envio(t, preco, peso, a.reputacao, avisos)
        if envio is None:
            return None
        if a.modalidade != 'full' and preco < 79:
            avisos.append('[CONFERIR] Coleta e Agência abaixo de R$ 79: as fontes mais novas dizem custo de envio '
                          'por peso (esta conta); duas mais antigas dizem custo fixo por unidade (base A1). '
                          'Confira no extrato de uma venda.')
    else:
        fixo = custo_fixo_flex(t, preco) if preco < 79 else 0.0
        entrega = a.entrega if a.entrega is not None else 0.0
        bonus = a.bonus if a.bonus is not None else 0.0
        if a.entrega is None:
            avisos.append('[CONFERIR] Flex ou envio próprio sem --entrega: a conta não tem o custo da sua entrega.')
        if a.modalidade == 'flex' and a.bonus is None:
            avisos.append('[CONFERIR] Flex sem --bonus: a conta não tem o bônus que o Mercado Livre paga pela entrega.')
        envio = cent(entrega - bonus)
        efonte = f"custo fixo {t['custo_fixo_flex_proprio']['forca']}; entrega e bônus informados por você"
    armazenagem = 0.0
    if a.full_dias:
        if a.modalidade != 'full':
            avisos.append('--full-dias só vale para o Full; ignorado.')
        else:
            dia = t['full']['armazenagem_dia'][a.tamanho]
            armazenagem = dia * a.full_dias
            antigo = t['full']['estoque_antigo']
            if a.full_dias > antigo['a_partir_de_dias']:
                # cada pedaço do tempo paga a taxa da sua faixa: 4 a 6 meses, 6 a 12, mais de 12
                cortes = [antigo['a_partir_de_dias'], 180, 365, float('inf')]
                extra = 0.0
                for faixa in range(3):
                    dias_faixa = max(0, min(a.full_dias, cortes[faixa + 1]) - cortes[faixa])
                    extra += antigo['por_mes'][a.tamanho][faixa] * dias_faixa / 30
                armazenagem += extra
                avisos.append(f"estoque antigo: {a.full_dias} dias passa de {antigo['a_partir_de_dias']} e soma "
                              f"{brl(cent(extra))} por unidade ({antigo['forca']}).")
            armazenagem = cent(armazenagem)
    custo = a.custo if a.custo is not None else cent(preco * 0.25)
    if a.custo is None:
        avisos.append('[ESTIMATIVA] sem --custo: produção = 25% do preço (padrão da Central de Lojas).')
    imposto = cent(preco * (a.imposto or 0) / 100)
    if not a.imposto:
        avisos.append('sem --imposto: a conta sai sem imposto e fica otimista.')
    ml = cent(tarifa + envio + fixo + armazenagem)
    sobra_ml = cent(preco - ml)
    contrib = cent(sobra_ml - custo - imposto)
    c = contrib / preco
    lucro = a.lucro / 100
    r = {'preco': preco, 'tarifa': tarifa, 'tarifa_pct': tp, 'envio': envio, 'fixo': fixo,
         'armazenagem': armazenagem, 'ml': ml, 'sobra_ml': sobra_ml, 'custo': custo, 'imposto': imposto,
         'contrib': contrib, 'c': c, 'peso': peso, 'tfonte': tfonte, 'efonte': efonte}
    if c > 0.02:
        r['roas_empate'] = 1 / c
        r['acos_empate'] = c
    if c - lucro > 0.02:
        r['roas_min'] = 1 / (c - lucro)
        r['acos_max'] = c - lucro
        r['roas_verde'] = r['roas_min'] * 1.30
        r['acos_verde'] = 1 / r['roas_verde']
    return r


def imprimir(r, a, avisos):
    print(f"Venda de {brl(r['preco'])} · {a.tipo} · {a.modalidade} · reputação {a.reputacao} · peso cobrado {num(r['peso'], 3)} kg")
    print(f"  Tarifa de venda     {brl(r['tarifa']):>12}   ({pct(r['tarifa_pct'])}; {r['tfonte']})")
    if a.modalidade in ('full', 'coleta', 'agencia'):
        print(f"  Custo de envio      {brl(r['envio']):>12}   ({r['efonte']})")
    else:
        print(f"  Custo fixo          {brl(r['fixo']):>12}   ({r['efonte']})")
        print(f"  Entrega − bônus     {brl(r['envio']):>12}")
    if r['armazenagem']:
        print(f"  Armazenagem Full    {brl(r['armazenagem']):>12}   ({a.full_dias} dias, {a.tamanho})")
    print(f"  Fica com o ML       {brl(r['ml']):>12}   ({pct(r['ml'] / r['preco'])} do preço)")
    print(f"  Sobra do ML         {brl(r['sobra_ml']):>12}   (antes do custo, do imposto e do Ads)")
    print(f"  Custo do produto    {brl(r['custo']):>12}")
    if r['imposto']:
        print(f"  Imposto             {brl(r['imposto']):>12}   ({a.imposto}% do preço)")
    print(f"  Sobra antes do Ads  {brl(r['contrib']):>12}   (c = {pct(r['c'])})")
    if 'roas_empate' not in r:
        print('  Linhas do Ads: INFINITAS (c ≤ 2%). Com este preço a margem não comporta anúncio: o assunto é preço ou')
        print('  kit (ficha do canal ao MIDAS), não Ads.')
    else:
        print(f"  Linha vermelha (empate)  ACOS {pct(r['acos_empate']):>6}  ROAS {num(r['roas_empate'])}")
        if 'roas_min' in r:
            print(f"  Linha amarela (lucro {a.lucro:g}%) ACOS {pct(r['acos_max']):>6}  ROAS {num(r['roas_min'])}")
            print(f"  Linha verde (acelerar)   ACOS {pct(r['acos_verde']):>6}  ROAS {num(r['roas_verde'])}")
        else:
            print(f'  Linha amarela: INFINITA (c − lucro ≤ 2%): paga os custos, mas nunca sobra o lucro de {a.lucro:g}% com Ads.')
    for av in avisos:
        print('  AVISO: ' + av)


def faixas_mortas(t, a, preco, todas=False):
    """Preços logo acima de uma mudança de faixa que deixam menos que o último preço da faixa de baixo.
    Devolve [(corte, ultimo_preco_morto ou None, preco_antes, sobra_antes)]."""
    cortes = sorted({de for de, _ in t['faixas_preco'] if de > 0} | {79.0})
    perto = cortes if todas else ([x for x in cortes if abs(x - preco) <= max(30, preco * 0.5)] or cortes)
    saida = []
    for corte in perto:
        antes = cent(corte - 0.01)
        ra = conta(t, a, antes, [], False)
        if ra is None:
            continue
        p = corte
        ultimo = None
        while p < corte * 1.5 + 10:
            rp = conta(t, a, p, [], False)
            if rp is None:
                break
            if rp['sobra_ml'] >= ra['sobra_ml'] - 1e-9:
                break
            ultimo = p
            p = cent(p + 0.01)
        saida.append((corte, ultimo, antes, ra['sobra_ml']))
    return saida


def vizinhas(t, a, preco):
    print('\nFaixas de preço vizinhas (a mesma conta, só mudando o preço; sobra do ML antes do custo e do imposto):')
    for corte, ultimo, antes, sobra_antes in faixas_mortas(t, a, preco):
        if ultimo is None:
            print(f"  {brl(antes)} → {brl(corte)}: sem faixa morta (subir para {brl(corte)} já deixa mais).")
        else:
            print(f"  FAIXA MORTA de {brl(corte)} a {brl(ultimo)}: a loja recebe menos que a {brl(antes)} "
                  f"({brl(sobra_antes)}); recupera em {brl(cent(ultimo + 0.01))}.")


def data_br(iso):
    if not iso:
        return '[CONFERIR]'
    a_, m_, d_ = iso.split('-')
    return f'{d_}/{m_}/{a_}'


def ficha(t, a, r, avisos, pe):
    """A ficha do canal para o MIDAS (seção 21 do prompt): o mesmo cabeçalho e os mesmos campos da do ORFEU
    (TikTok) e da do ARGOS (Shopee), um campo por linha, na mesma ordem."""
    f = t.get('ficha', {})
    nomes_mod = {'coleta': 'Coleta', 'agencia': 'Agência', 'full': 'Full', 'flex': 'Flex', 'proprio': 'envio próprio'}
    mod = nomes_mod[a.modalidade]
    tipo = 'Clássico' if a.tipo == 'classico' else 'Premium'
    cats = t['tarifa_venda']['categorias']
    cat = 'tarifa informada por você' if a.tarifa is not None else cats.get(a.categoria, {}).get('nome', a.categoria)
    print(f"## Ficha do canal — Mercado Livre · {a.loja or '[loja a conferir]'} · {a.produto or '[produto ou anúncio]'}"
          f" — conferida em {data_br(t.get('data_base'))}")
    print(f"- Tipo de venda: anúncio {tipo}, produto novo, {mod}, reputação {a.reputacao}")
    print(f"- Comissão {pct(r['tarifa_pct'])} sobre o preço ({cat}): {brl(r['tarifa'])} a {brl(r['preco'])}")
    if a.modalidade in ('flex', 'proprio'):
        print(f"- Tarifa fixa {brl(r['fixo'])} por unidade (Flex e envio próprio abaixo de R$ 79; nada a partir de R$ 79)")
    else:
        print('- Tarifa fixa: nenhuma em Coleta, Agência e Full desde 02/03/2026 (o custo fixo virou custo de envio por peso)')
    if a.modalidade in ('flex', 'proprio'):
        print(f"- Frete que o vendedor paga: a própria entrega menos o bônus = {brl(r['envio'])} por venda")
    else:
        print(f"- Frete que o vendedor paga: {brl(r['envio'])} por venda (peso cobrado {num(r['peso'], 3)} kg, faixa do preço, "
              f"reputação {a.reputacao})")
    if a.modalidade == 'full':
        dia = t['full']['armazenagem_dia'][a.tamanho]
        extra = f", {brl(r['armazenagem'])} em {a.full_dias} dias" if a.full_dias else ''
        print(f"- Logística: Full, armazenagem R$ {dia:.3f}".replace('.', ',') + f" por unidade por dia ({a.tamanho}){extra}; "
              "estoque antigo depois de 120 dias")
    else:
        print(f"- Logística: {mod}, sem armazenagem: R$ 0 de armazenagem")
    if 'roas_empate' in r:
        linhas = f"vermelha ACOS {pct(r['acos_empate'])} (ROAS {num(r['roas_empate'])})"
        if 'roas_min' in r:
            linhas += (f" · amarela ACOS {pct(r['acos_max'])} (ROAS {num(r['roas_min'])}) · verde ACOS "
                       f"{pct(r['acos_verde'])} (ROAS {num(r['roas_verde'])})")
        print(f"- Ads: sem gasto nesta conta; linhas {linhas} (c = sobra antes do Ads ÷ preço = {pct(r['c'])}; "
              "ACOS = gasto ÷ venda; ROAS = 1 ÷ ACOS)")
    else:
        print('- Ads: linhas INFINITAS (c ≤ 2%): a margem não comporta anúncio')
    rep = f.get('repasse', {})
    print(f"- Repasse: {rep.get(a.modalidade, rep.get('padrao', '[CONFERIR]'))}")
    print(f"- Devolução: {f.get('devolucao', '[CONFERIR]')}")
    imp = f"na conta, {a.imposto:g}% = {brl(r['imposto'])}" if a.imposto else 'na conta, sem imposto (fica otimista)'
    print(f"- Imposto: {f.get('imposto', '[CONFERIR]')}; {imp}")
    trava = []
    for corte, ultimo, antes, sobra_antes in faixas_mortas(t, a, r['preco'], todas=True):
        if ultimo is not None and corte - 1e-9 <= r['preco'] <= ultimo + 1e-9:
            trava.append(f"preço dentro da faixa morta de {brl(corte)} a {brl(ultimo)} (a {brl(antes)} a loja recebe "
                         f"{brl(sobra_antes)} do Mercado Livre; recupera em {brl(cent(ultimo + 0.01))})")
    if a.reputacao in ('laranja', 'vermelha'):
        trava.append('reputação laranja ou vermelha: sem promoções, sem Flex, sem Mercado Ads e envio sem desconto (A4.8)')
    if r['contrib'] < 0:
        trava.append('a venda dá prejuízo antes do Ads')
    conferir_ = [av for av in avisos if av.startswith('[CONFERIR]') or av.startswith('[ESTIMATIVA]')]
    print(f"- Regra que trava a venda: {'; '.join(trava) if trava else 'nenhuma achada na conta'}")
    print(f"- Sobra por venda no preço atual {brl(r['contrib'])} (antes do Ads, depois do custo de {brl(r['custo'])}"
          f"{' e do imposto' if a.imposto else ''}) e preço de empate {brl(pe) if pe else '[sem empate até R$ 5.000]'}")
    itens = f.get('itens', 'A1.2, A1.8, A2.3')
    print(f"- Fonte e força: base de {data_br(t.get('data_base'))}, itens {itens}, {t.get('forca_geral')}; "
          f"reconferir até {data_br(f.get('reconferir_ate'))}."
          + (f" A conferir: {' '.join(conferir_)}" if conferir_ else ''))


def empate(t, a):
    """Menor preço em que a sobra antes do Ads fica ≥ 0 (sem Ads), procurando de 1 centavo em 1 centavo."""
    p = 1.0
    while p < 5000:
        r = conta(t, a, p, [], False)
        if r is not None and r['contrib'] >= 0:
            return p
        p = cent(p + 0.01)
    return None


def conferir(t, caminho):
    erros = 0
    print(f'Conferindo a tabela da base {os.path.basename(caminho)} (data {t.get("data_base")})')
    n = len(t['faixas_preco'])
    for i, linha in enumerate(t['custo_envio_verde']['valores']):
        if len(linha) != n:
            print(f'  ERRO: linha {i} da tabela de envio tem {len(linha)} valores e há {n} faixas de preço.')
            erros += 1
    for ex in t['exemplos']:
        ns = argparse.Namespace(categoria=ex.get('categoria', 'casa_moveis_decoracao'), tipo=ex.get('tipo', 'classico'),
                                tarifa=None, peso=ex['peso'], dims=None, modalidade=ex.get('modalidade', 'coleta'),
                                reputacao=ex.get('reputacao', 'verde'), custo=0.0, imposto=0.0, lucro=15.0,
                                entrega=None, bonus=None, full_dias=0, tamanho='pequeno')
        r = conta(t, ns, ex['preco'], [], False)
        ok = r is not None and abs(r['sobra_ml'] - ex['sobra_ml']) < 0.005
        print(f"  {'ok  ' if ok else 'ERRO'} {brl(ex['preco'])} {ns.tipo} {ex['peso']} kg → sobra do ML "
              f"{brl(r['sobra_ml']) if r else '—'} (a base diz {brl(ex['sobra_ml'])}; {ex.get('fonte', '')})")
        erros += 0 if ok else 1
    print(f'{erros} erro(s)')
    return erros


def main():
    ap = argparse.ArgumentParser(description='A conta de uma venda no Mercado Livre (TALES, seção 9).')
    ap.add_argument('--base', help='arquivo da base (padrão: a de data mais recente da pasta TALES/)')
    ap.add_argument('--preco', type=float, help='preço de venda do item (R$)')
    ap.add_argument('--peso', type=float, help='peso real embalado (kg)')
    ap.add_argument('--dims', help='medidas da caixa em cm, CxLxA (para o peso cubado)')
    ap.add_argument('--tipo', choices=['classico', 'premium'], default='classico')
    ap.add_argument('--categoria', default='casa_moveis_decoracao', help='chave da categoria na base (parte G)')
    ap.add_argument('--tarifa', type=float, help='tarifa de venda em %% vista no painel (vence a da base)')
    ap.add_argument('--modalidade', choices=['coleta', 'agencia', 'full', 'flex', 'proprio'], default='coleta')
    ap.add_argument('--reputacao', choices=['verde', 'amarela', 'laranja', 'vermelha'], default='verde')
    ap.add_argument('--custo', type=float, help='custo do produto por unidade, com embalagem (R$)')
    ap.add_argument('--imposto', type=float, default=0.0, help='imposto em %% do preço (o regime da loja)')
    ap.add_argument('--lucro', type=float, default=15.0, help='lucro combinado em %% do preço (padrão 15)')
    ap.add_argument('--entrega', type=float, help='Flex ou envio próprio: quanto custa a sua entrega (R$)')
    ap.add_argument('--bonus', type=float, help='Flex: bônus que o Mercado Livre paga pela entrega (R$)')
    ap.add_argument('--full-dias', type=int, default=0, help='Full: dias que a unidade fica guardada até vender')
    ap.add_argument('--tamanho', choices=['pequeno', 'medio', 'grande', 'extragrande'], default='pequeno')
    ap.add_argument('--vizinhas', action='store_true', help='mostra as faixas mortas em volta do preço')
    ap.add_argument('--conferir', action='store_true', help='confere a tabela da base com os exemplos dela')
    ap.add_argument('--ficha', action='store_true', help='imprime a ficha do canal para o MIDAS (seção 21)')
    ap.add_argument('--loja', help='nome da loja, para a ficha do canal')
    ap.add_argument('--produto', help='produto ou anúncio (código MLB), para a ficha do canal')
    a = ap.parse_args()
    caminho = a.base or base_mais_nova()
    t = ler_tabela(caminho)
    if a.conferir:
        sys.exit(1 if conferir(t, caminho) else 0)
    if a.preco is None:
        ap.error('falta --preco')
    if a.lucro < 0 or a.lucro >= 100:
        ap.error('--lucro entre 0 e 99')
    avisos = []
    r = conta(t, a, a.preco, avisos)
    if r is None:
        print(f"Base: {os.path.basename(caminho)}")
        for av in avisos:
            print('AVISO: ' + av)
        sys.exit(1)
    fixo = argparse.Namespace(**vars(a))
    fixo.custo = r['custo']  # o empate procura o preço com o MESMO custo em reais, não 25% de cada preço
    pe = empate(t, fixo)
    if a.ficha:
        ficha(t, fixo, r, avisos, pe)
        return
    print(f"Base: {os.path.basename(caminho)} · tabela de {t.get('data_base')} · força geral {t.get('forca_geral')}")
    imprimir(r, a, avisos)
    if pe:
        print(f"  Preço de empate sem Ads (mesmo custo{', imposto' if a.imposto else ''} e peso): {brl(pe)}")
    if a.vizinhas:
        vizinhas(t, a, a.preco)


if __name__ == '__main__':
    main()
