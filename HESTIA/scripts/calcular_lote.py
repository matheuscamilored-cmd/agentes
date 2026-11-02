"""Calculadora de lote da HÉSTIA (seções 9.5, 12 e 14 do prompt): quanto pesar, quanto custa e o que conferir.

uso:  python3 calcular_lote.py receita.json            (ficha do lote, custo e alertas)
      python3 calcular_lote.py --exemplo               (mostra uma receita de exemplo em JSON)
      python3 calcular_lote.py pote --agua-g 200 --fator 0.86
            (cera que cabe no pote: pese a água até a linha de enchimento; o fator vem da ficha da cera
             ou de uma vela vertida e pesada; nunca de memória)
      python3 calcular_lote.py queima --inicial-g 182.4 --final-g 174.1 --horas 4 --cera-g 168
            (ritmo de queima medido e a estimativa do total; a promessa de horas no rótulo ou na
             descrição sai do teste de queima completo, nunca desta estimativa)
Python 3, sem instalar nada. ERRO trava o lote; AVISO é para olhar e decidir; [CONFERIR] é dado que falta.

Convenções (iguais às da seção 9.5 do prompt):
- Tudo em gramas e na balança. Percentual "sobre a cera" (base = "cera") é o costume das velas: 8% sobre
  1.000 g de cera = 80 g de fragrância, e a fragrância fica 7,41% do produto pronto. Percentual "sobre o
  total" (base = "total") é o costume dos cosméticos: 2% de 100 g = 2 g.
- O limite da IFRA vale sobre o PRODUTO PRONTO, então o script converte antes de comparar.
- Peso de enchimento = peso líquido declarado + sobra; a sobra existe para nenhuma unidade ficar abaixo do
  declarado (conferir a tolerância do Inmetro com o MURDOCK).
"""
import json
import sys

PELE = {'manteiga', 'oleo', 'balsamo', 'sabonete', 'desodorante', 'creme', 'locao'}
AMBIENTE = {'vela', 'difusor', 'spray', 'sache', 'wax_melt'}
COM_AGUA = {'creme', 'locao'}  # IN 474/2026, grupo 6: loções e cremes ficam fora do regime artesanal
CATEGORIA_IFRA = {  # categoria esperada por tipo (IFRA 51ª emenda, junho de 2023; base viva B2)
    'vela': {'12'}, 'wax_melt': {'12'}, 'difusor': {'10A'}, 'spray': {'10B', '11B'}, 'sache': {'12', '10A'},
    'manteiga': {'5A'}, 'oleo': {'5A'}, 'balsamo': {'5A', '5C'}, 'creme': {'5A', '5B', '5C'},
    'locao': {'5A', '5B', '5C'}, 'sabonete': {'9'}, 'desodorante': {'2'},
}
VALIDADE_MAX_ARTESANAL = 12  # meses, RDC 1.045/2026 (base viva A1.6)

EXEMPLO = {
    "produto": "Vela Caju Daqui 180 g (MACAJU, coleção Quintal)",
    "tipo": "vela",
    "regime": "artesanal",
    "peso_liquido_g": 180,
    "sobra_enchimento_g": 3,
    "unidades": 24,
    "perda_pct": 3,
    "validade_meses": 12,
    "fragrancia": {
        "nome": "Essência de caju para vela [CONFERIR fornecedor]",
        "pct": 8, "base": "cera",
        "max_fabricante_cera_pct": 10,
        "categoria_ifra": "12", "limite_ifra_pct": None,
        "preco_kg": 180.0
    },
    "componentes": [
        {"nome": "Cera de soja para pote [CONFERIR marca e ficha]", "pct": 100, "preco_kg": 32.0}
    ],
    "por_unidade": [
        {"nome": "Pote de vidro 250 mL com tampa [CONFERIR]", "custo": 6.50},
        {"nome": "Pavio de algodão com base metálica [CONFERIR série e tamanho]", "custo": 0.60},
        {"nome": "Adesivo para fixar o pavio", "custo": 0.08},
        {"nome": "Rótulo e etiqueta de cuidados", "custo": 0.55}
    ],
    "mao_de_obra": {"min_por_unidade": 6, "custo_hora": 25.0}
}


def num(v, nome, minimo=None):
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        raise SystemExit(f'ERRO: "{nome}" precisa ser número (veio {v!r}).')
    if minimo is not None and v < minimo:
        raise SystemExit(f'ERRO: "{nome}" não pode ser menor que {minimo} (veio {v}).')
    return float(v)


def br(v, casas=1):
    return f'{v:,.{casas}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def lote(r):
    erros, avisos, conferir = [], [], []
    tipo = str(r.get('tipo', '')).lower()
    regime = str(r.get('regime', 'artesanal')).lower()
    if tipo not in PELE | AMBIENTE:
        erros.append(f'tipo "{tipo}" desconhecido; use um de: {", ".join(sorted(PELE | AMBIENTE))}.')
    peso = num(r.get('peso_liquido_g'), 'peso_liquido_g', 1)
    sobra = num(r.get('sobra_enchimento_g', 0), 'sobra_enchimento_g', 0)
    n = int(num(r.get('unidades'), 'unidades', 1))
    perda = num(r.get('perda_pct', 0), 'perda_pct', 0) / 100
    enchimento = peso + sobra
    if sobra == 0:
        avisos.append('sobra de enchimento 0 g: com a balança e a perda do verter, alguma unidade sai abaixo do '
                      'peso do rótulo. Use 1% a 2% a mais e pese cada unidade [CONFERIR tolerância com o MURDOCK].')

    fr = r.get('fragrancia') or {}
    f_pct = num(fr.get('pct', 0), 'fragrancia.pct', 0) / 100
    base = str(fr.get('base', 'total')).lower()
    if base not in ('cera', 'total'):
        erros.append('fragrancia.base precisa ser "cera" (sobre a cera, costume das velas) ou "total" (sobre o produto pronto).')
    comps = r.get('componentes') or []
    soma = sum(num(c.get('pct'), f'componentes[{c.get("nome")}].pct', 0) for c in comps)
    if base == 'cera':
        if abs(soma - 100) > 0.01:
            erros.append(f'com a fragrância "sobre a cera", os componentes somam 100%; somaram {br(soma, 2)}%.')
        massa_base = enchimento / (1 + f_pct)
        frag_un = enchimento - massa_base
        comp_un = [(c, massa_base * c['pct'] / 100) for c in comps]
        f_pronto = f_pct / (1 + f_pct)
    else:
        if abs(soma + f_pct * 100 - 100) > 0.01:
            erros.append(f'com a fragrância "sobre o total", componentes + fragrância somam 100%; deu '
                         f'{br(soma + f_pct * 100, 2)}%.')
        frag_un = enchimento * f_pct
        comp_un = [(c, enchimento * c['pct'] / 100) for c in comps]
        f_pronto = f_pct

    # Regime e água (IN 474/2026, grupo 6; base viva A1.4)
    agua = tipo in COM_AGUA or bool(r.get('contem_agua')) or any(c.get('agua') for c in comps)
    if agua and regime == 'artesanal':
        erros.append('produto com água (creme, loção ou fase aquosa) NÃO entra no regime artesanal: a IN 474/2026 '
                     'exclui loções e cremes. Ou vira manteiga, óleo ou bálsamo sem água, ou segue a regularização '
                     'plena (notificação, AFE, responsável técnico, BPF) com o MURDOCK antes de qualquer venda.')
    if agua and not any(c.get('conservante') for c in comps):
        erros.append('produto com água sem conservante marcado ("conservante": true): água sem conservante é '
                      'contaminação certa. Conservante de amplo espectro, dose do fornecedor, e teste de desafio.')
    if regime == 'artesanal' and r.get('validade_meses') is not None and num(r['validade_meses'], 'validade_meses', 0) > VALIDADE_MAX_ARTESANAL:
        erros.append(f'validade de {r["validade_meses"]} meses: no regime artesanal o máximo é {VALIDADE_MAX_ARTESANAL} meses '
                     '(RDC 1.045/2026), e só com o teste de estabilidade que segure.')
    if r.get('validade_meses') is None:
        conferir.append('validade em meses (no regime artesanal, até 12, e só o que o teste de estabilidade segurar)')

    # Fragrância: máximo da cera e limite da IFRA (sobre o produto pronto)
    mx = fr.get('max_fabricante_cera_pct')
    if tipo in ('vela', 'wax_melt'):
        if mx is None:
            conferir.append('carga máxima de fragrância da ficha técnica da cera')
        elif f_pct * 100 > num(mx, 'max_fabricante_cera_pct', 0) + 1e-9:
            erros.append(f'fragrância {br(f_pct * 100)}% acima do máximo da cera ({br(num(mx, "max", 0))}%): sua, chama '
                         'alta e fuligem. Abaixe a carga e teste o pavio de novo.')
        elif f_pct * 100 > 0.9 * num(mx, 'max', 0):
            avisos.append(f'fragrância {br(f_pct * 100)}% perto do máximo da cera ({br(num(mx, "max", 0))}%): mais '
                          'carga nem sempre cheira mais; confira o cheiro com 6% e 8% antes de fixar.')
    cat = str(fr.get('categoria_ifra') or '').upper()
    esperadas = CATEGORIA_IFRA.get(tipo, set())
    if not cat:
        conferir.append(f'categoria IFRA usada (para {tipo}: {", ".join(sorted(esperadas))})')
    elif esperadas and cat not in esperadas:
        extra = (' Fragrância "para vela" (categoria 12) não serve para pele sem o valor da 5A no certificado.'
                 if tipo in PELE else '')
        erros.append(f'categoria IFRA {cat} errada para {tipo}: use a {" ou ".join(sorted(esperadas))} do certificado.{extra}')
    lim = fr.get('limite_ifra_pct')
    if lim is None:
        conferir.append(f'limite da categoria {cat or "?"} no certificado IFRA desta fragrância (vale sobre o produto pronto)')
    else:
        lim = num(lim, 'limite_ifra_pct', 0)
        if f_pronto * 100 > lim + 1e-9:
            erros.append(f'fragrância no produto pronto {br(f_pronto * 100, 2)}% acima do limite IFRA {cat} desta '
                         f'fragrância ({br(lim, 2)}%).')

    # Massas do lote
    fator = n * (1 + perda)
    linhas = [(c['nome'], m, m * fator, c.get('preco_kg')) for c, m in comp_un]
    linhas.append((fr.get('nome', 'Fragrância'), frag_un, frag_un * fator, fr.get('preco_kg')))

    # Custo
    custo_mp_un, sem_preco = 0.0, []
    for nome, un, tot, preco in linhas:
        if preco is None:
            sem_preco.append(nome)
        else:
            custo_mp_un += un / 1000 * num(preco, f'preco_kg de {nome}', 0) * (1 + perda)
    itens = r.get('por_unidade') or []
    custo_itens = sum(num(i.get('custo'), f'custo de {i.get("nome")}', 0) for i in itens)
    mo = r.get('mao_de_obra') or {}
    custo_mo = 0.0
    if mo:
        custo_mo = num(mo.get('min_por_unidade', 0), 'min_por_unidade', 0) / 60 * num(mo.get('custo_hora', 0), 'custo_hora', 0)
    else:
        conferir.append('tempo de mão de obra por unidade e o valor da hora (sem eles o custo sai sem trabalho)')
    if sem_preco:
        conferir.append('preço por kg de: ' + ', '.join(sem_preco))
    total_un = custo_mp_un + custo_itens + custo_mo
    return dict(tipo=tipo, regime=regime, peso=peso, sobra=sobra, enchimento=enchimento, n=n, perda=perda,
                linhas=linhas, f_pct=f_pct, f_pronto=f_pronto, base=base, cat=cat, custo_mp_un=custo_mp_un,
                itens=itens, custo_itens=custo_itens, custo_mo=custo_mo, total_un=total_un,
                erros=erros, avisos=avisos, conferir=conferir)


def imprimir(r, x):
    print(f'# Ficha do lote · {r.get("produto", "(sem nome)")}')
    print(f'Tipo: {x["tipo"]} · regime: {x["regime"]} · {x["n"]} unidades de {br(x["peso"], 0)} g '
          f'(encher com {br(x["enchimento"])} g) · perda prevista {br(x["perda"] * 100, 0)}%')
    print()
    print('| Componente | Por unidade (g) | No lote (g) |')
    print('| :-- | --: | --: |')
    tot_un = tot_lote = 0
    for nome, un, tot, _ in x['linhas']:
        print(f'| {nome} | {br(un)} | {br(tot, 0)} |')
        tot_un += un; tot_lote += tot
    print(f'| **Total** | **{br(tot_un)}** | **{br(tot_lote, 0)}** |')
    print()
    if x['base'] == 'cera':
        print(f'Fragrância: {br(x["f_pct"] * 100)}% sobre a cera = {br(x["f_pronto"] * 100, 2)}% do produto pronto '
              f'(é este o número que se compara com a IFRA {x["cat"] or "?"}).')
    else:
        print(f'Fragrância: {br(x["f_pronto"] * 100, 2)}% do produto pronto (IFRA {x["cat"] or "?"}).')
    print()
    print('Custo por unidade (R$), sem impostos, frete, taxa de canal e lucro (isso é do MIDAS):')
    print(f'- matéria-prima (com a perda): {br(x["custo_mp_un"], 2)}')
    for i in x['itens']:
        print(f'- {i["nome"]}: {br(float(i["custo"]), 2)}')
    print(f'- mão de obra: {br(x["custo_mo"], 2)}')
    print(f'- **total por unidade: {br(x["total_un"], 2)}** · lote de {x["n"]}: {br(x["total_un"] * x["n"], 2)}')
    print()
    for e in x['erros']:
        print(f'ERRO: {e}')
    for a in x['avisos']:
        print(f'AVISO: {a}')
    for c in x['conferir']:
        print(f'[CONFERIR] {c}')
    if not x['erros']:
        print('Sem erro. O lote só vai à venda depois da avaliação do produto final (seção 12) e, na vela, '
              'da cura e do teste de queima aprovado para este pote, pavio, cera e fragrância.')


def pote(args):
    a = dict(zip(args[::2], args[1::2]))
    try:
        agua, fator = float(a['--agua-g'].replace(',', '.')), float(a['--fator'].replace(',', '.'))
    except (KeyError, ValueError):
        raise SystemExit('uso: calcular_lote.py pote --agua-g 200 --fator 0.86  (fator da ficha da cera ou medido)')
    print(f'Cabem perto de {br(agua * fator)} g de cera com fragrância até a linha de enchimento '
          f'({br(agua, 0)} g de água x {br(fator, 3)}). Confirme vertendo uma vela e pesando: o número do rótulo é '
          'o pesado, não o calculado.')


def queima(args):
    a = dict(zip(args[::2], args[1::2]))
    try:
        ini, fim, h = (float(a[k].replace(',', '.')) for k in ('--inicial-g', '--final-g', '--horas'))
    except (KeyError, ValueError):
        raise SystemExit('uso: calcular_lote.py queima --inicial-g 182.4 --final-g 174.1 --horas 4 [--cera-g 168]')
    if h <= 0 or fim >= ini:
        raise SystemExit('ERRO: as horas precisam ser maiores que 0 e o peso final menor que o inicial.')
    ritmo = (ini - fim) / h
    print(f'Ritmo medido: {br(ritmo, 2)} g por hora ({br(ini - fim)} g em {br(h)} h).')
    if '--cera-g' in a:
        cera = float(a['--cera-g'].replace(',', '.'))
        print(f'Estimativa (não promessa): {br(cera / ritmo, 0)} h para {br(cera, 0)} g. O ritmo muda ao longo da '
              'vela; o número de horas que vai para o rótulo ou a descrição sai do teste completo de 3 velas, '
              'o menor dos três, em ciclos de até 4 h, parando com 1 cm de cera no fundo.')


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__); return 0
    if argv[0] == '--exemplo':
        print(json.dumps(EXEMPLO, ensure_ascii=False, indent=2)); return 0
    if argv[0] == 'pote':
        pote(argv[1:]); return 0
    if argv[0] == 'queima':
        queima(argv[1:]); return 0
    with open(argv[0], encoding='utf-8') as f:
        r = json.load(f)
    x = lote(r)
    imprimir(r, x)
    return 1 if x['erros'] else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
