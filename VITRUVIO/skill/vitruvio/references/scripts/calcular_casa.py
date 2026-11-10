#!/usr/bin/env python3
"""Contas da casa do VITRÚVIO (VITRÚVIO v1.0, seção 20).

Calcula o que dá para calcular numa casa, sempre mostrando os dados usados: áreas e perímetros, tomadas
mínimas da NBR 5410, BTU do ar-condicionado, lumens e watts de LED, área de janela contra 1/6 e 1/12 do
piso, área de parede para tinta, consumo e custo de energia de um aparelho, em quanto tempo um aparelho
novo se paga, litros e latas de tinta, metros e caixas de piso. Desenha a planta em SVG a partir do JSON
da casa (seção 8.3 do prompt). É esboço para conversar e conta de bolso: o profissional confere na obra.

Os números de referência vêm da parte G da base de data mais recente (VITRUVIO/VITRUVIO_base_AAAA_MM_DD.md,
entre os marcadores JSON_VITRUVIO_INICIO e JSON_VITRUVIO_FIM) ou da base indicada em --base; sem base,
usa os padrões deste arquivo (os da base de 10/11/2026) e avisa.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 VITRUVIO/scripts/calcular_casa.py planta VITRUVIO/exemplos/casa_exemplo.json --svg casa.svg
  python3 VITRUVIO/scripts/calcular_casa.py btu --area 9.6 --pessoas 2 --sol tarde
  python3 VITRUVIO/scripts/calcular_casa.py consumo --potencia 5500 --minutos-dia 40 --tarifa 1.05
  python3 VITRUVIO/scripts/calcular_casa.py consumo --kwh-mes 32 --tarifa 1.05
  python3 VITRUVIO/scripts/calcular_casa.py troca --kwh-velho 70 --kwh-novo 32 --preco 3800 --tarifa 1.05
  python3 VITRUVIO/scripts/calcular_casa.py tinta --area 42 --demaos 2 --rendimento 10
  python3 VITRUVIO/scripts/calcular_casa.py piso --area 12.5 --perda 10 --caixa 2.3
  python3 VITRUVIO/scripts/calcular_casa.py luz --area 12 --tipo sala
  python3 VITRUVIO/scripts/calcular_casa.py --testar
Erro de dado para com uma mensagem que diz o que corrigir (código de saída 2).
"""
import argparse
import glob
import json
import math
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.dirname(AQUI)

# Padrões (os mesmos da parte G da base de 10/11/2026). A base vence quando existe.
PADRAO = {
    "base_data": "2026-11-10",
    "tarifa_kwh": 1.00,
    "tarifa_nota": "estimativa: média nacional sem impostos perto de R$ 0,85/kWh (ANEEL, dez/2026) mais impostos e "
                   "bandeira; use o total da conta dividido pelos kWh do mês",
    "btu": {"por_m2": 600, "por_pessoa_extra": 600, "por_aparelho": 600, "sol_fator": 0.15,
            "sol_que_soma": ["tarde", "muito", "oeste"],
            "comerciais": [7000, 9000, 12000, 18000, 24000, 30000, 36000],
            "tipos": ["sala", "quarto", "escritorio", "atelie", "outro"]},
    "luz": {"lux": {"sala": 150, "quarto": 150, "cozinha": 300, "banheiro": 250, "servico": 250,
                    "escritorio": 400, "circulacao": 150, "varanda": 100, "atelie": 500, "outro": 150},
            "fator_aproveitamento": 0.6, "lm_por_w_led": 100},
    "tomadas": {"m_perimetro_sala_quarto": 5.0, "m_perimetro_cozinha_servico": 3.5, "min_bancada": 2,
                "area_pequena_m2": 2.25, "area_media_m2": 6.0},
    "janela": {"iluminar": 1 / 6, "ventilar": 1 / 12,
               "iluminar_tipos": ["sala", "quarto", "escritorio", "cozinha", "atelie"],
               "ventilar_tipos": ["sala", "quarto", "escritorio", "cozinha", "atelie", "banheiro", "servico"]},
    "tinta": {"rendimento_m2_l_demao": 10.0, "demaos": 2, "latas_l": [18.0, 3.6], "desconto_porta_m2": 1.68},
    "piso": {"perda_pct": 10.0},
    "pe_direito_padrao": 2.60,
}

TIPOS = ["sala", "quarto", "cozinha", "banheiro", "servico", "escritorio", "circulacao", "varanda", "atelie", "outro"]
SINONIMOS = {"ateliê": "atelie", "serviço": "servico", "escritório": "escritorio", "circulação": "circulacao",
             "lavanderia": "servico", "corredor": "circulacao", "hall": "circulacao", "dormitório": "quarto",
             "dormitorio": "quarto", "copa": "cozinha", "lavabo": "banheiro"}


class ErroDado(Exception):
    """Dado errado ou faltando: a mensagem diz o que corrigir."""


# ---------------------------------------------------------------- base e formatos

def base_mais_nova():
    arquivos = sorted(glob.glob(os.path.join(PASTA, 'VITRUVIO_base_*.md')))
    return arquivos[-1] if arquivos else None


def mesclar(padrao, novo):
    out = dict(padrao)
    for k, v in novo.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = mesclar(out[k], v)
        else:
            out[k] = v
    return out


def carregar_config(caminho=None):
    """Lê a parte G da base. Devolve (config, nome da base ou None)."""
    caminho = caminho or base_mais_nova()
    if caminho:
        if not os.path.exists(caminho):
            raise ErroDado(f'a base "{caminho}" não existe. Corrija o caminho em --base ou tire o --base.')
        t = open(caminho, encoding='utf-8').read()
        m = re.search(r'<!-- JSON_VITRUVIO_INICIO -->\s*```json\s*(.*?)```\s*<!-- JSON_VITRUVIO_FIM -->', t, re.S)
        if m:
            try:
                return mesclar(PADRAO, json.loads(m.group(1))), os.path.basename(caminho)
            except json.JSONDecodeError as e:
                raise ErroDado(f'a parte G da base {os.path.basename(caminho)} não é um JSON válido ({e}). '
                               'Corrija o bloco entre JSON_VITRUVIO_INICIO e JSON_VITRUVIO_FIM.')
    return PADRAO, None


def br(n, casas=2):
    """Número no jeito brasileiro: 1.234,56."""
    s = f'{n:,.{casas}f}'
    return s.replace(',', '§').replace('.', ',').replace('§', '.')


def num(n):
    """Número curto: até 2 casas, sem zero sobrando (9,6; 16,32; 10)."""
    s = br(n, 2)
    return s.rstrip('0').rstrip(',') if ',' in s else s


def plural(n, um, varios):
    return f'{n} {um if n == 1 else varios}'


def reais(n):
    return 'R$ ' + br(n, 2)


def positivo(nome, valor, zero_ok=False):
    if valor is None:
        raise ErroDado(f'falta {nome}.')
    try:
        v = float(valor)
    except (TypeError, ValueError):
        raise ErroDado(f'{nome} precisa ser um número (use ponto para decimal: 2.5), veio "{valor}".')
    if math.isnan(v) or math.isinf(v) or v < 0 or (v == 0 and not zero_ok):
        raise ErroDado(f'{nome} precisa ser maior que zero, veio {valor}.')
    return v


def normalizar_tipo(tipo):
    t = str(tipo or 'outro').strip().lower()
    t = SINONIMOS.get(t, t)
    if t not in TIPOS:
        raise ErroDado(f'tipo de cômodo "{tipo}" não existe. Use um destes: {", ".join(TIPOS)}.')
    return t


# ---------------------------------------------------------------- contas

def calc_btu(cfg, area, pessoas=1, sol='nenhum', aparelhos=0):
    b = cfg['btu']
    area = positivo('a área do cômodo (m²)', area)
    pessoas = int(positivo('o número de pessoas', pessoas))
    aparelhos = int(positivo('o número de aparelhos que esquentam', aparelhos, zero_ok=True))
    base = area * b['por_m2']
    extra_p = max(pessoas - 1, 0) * b['por_pessoa_extra']
    extra_a = aparelhos * b['por_aparelho']
    soma = base + extra_p + extra_a
    sol_txt = str(sol or 'nenhum').strip().lower()
    fator = b['sol_fator'] if sol_txt in b['sol_que_soma'] else 0.0
    total = soma * (1 + fator)
    comercial = next((c for c in b['comerciais'] if c >= total - 1e-9), None)
    return {"area": area, "pessoas": pessoas, "aparelhos": aparelhos, "sol": sol_txt, "base": base,
            "extra_pessoas": extra_p, "extra_aparelhos": extra_a, "soma": soma, "fator_sol": fator,
            "total": total, "comercial": comercial}


def texto_btu(r, cfg):
    b = cfg['btu']
    partes = [f'{num(r["area"])} m² × {b["por_m2"]} = {br(r["base"], 0)}']
    if r['extra_pessoas']:
        partes.append(f'+ {br(r["extra_pessoas"], 0)} ({plural(r["pessoas"] - 1, "pessoa", "pessoas")} além da primeira)')
    if r['extra_aparelhos']:
        partes.append(f'+ {br(r["extra_aparelhos"], 0)} ({plural(r["aparelhos"], "aparelho que esquenta", "aparelhos que esquentam")})')
    linha = ' '.join(partes)
    if r['extra_pessoas'] or r['extra_aparelhos']:
        linha += f' = {br(r["soma"], 0)} BTU'
    else:
        linha += ' BTU'
    if r['fator_sol']:
        linha += f'; com sol "{r["sol"]}", +{int(round(r["fator_sol"] * 100))}% = {br(r["total"], 0)}'
    if r['comercial']:
        linha += f' → {br(r["comercial"], 0)} BTU (tamanho comercial acima)'
    else:
        linha += (f' → acima de {br(b["comerciais"][-1], 0)} BTU: mais de um aparelho ou projeto de '
                  'climatização com o instalador')
    return linha


def calc_luz(cfg, area, tipo=None, lux=None):
    l = cfg['luz']
    area = positivo('a área do cômodo (m²)', area)
    if lux is None:
        if tipo is None:
            raise ErroDado('diga o tipo do cômodo (--tipo sala) ou o lux que quer (--lux 300).')
        tipo = normalizar_tipo(tipo)
        lux = l['lux'][tipo]
    lux = positivo('o lux', lux)
    lumens = area * lux / l['fator_aproveitamento']
    watts = math.ceil(round(lumens / l['lm_por_w_led'], 6))
    return {"area": area, "tipo": tipo, "lux": lux, "lumens": lumens, "watts": watts,
            "fator": l['fator_aproveitamento'], "lm_w": l['lm_por_w_led']}


def tomadas_minimas(cfg, tipo, area, perimetro):
    """Pontos de tomada de uso geral mínimos pela NBR 5410 (item 9.5.2.2, pela base, parte C)."""
    t = cfg['tomadas']
    if tipo in ('sala', 'quarto'):
        return math.ceil(round(perimetro / t['m_perimetro_sala_quarto'], 6)), \
            f'1 a cada {br(t["m_perimetro_sala_quarto"], 1)} m de perímetro'
    if tipo in ('cozinha', 'servico'):
        n = math.ceil(round(perimetro / t['m_perimetro_cozinha_servico'], 6))
        return max(n, t['min_bancada']), \
            f'1 a cada {br(t["m_perimetro_cozinha_servico"], 1)} m de perímetro, 2 na bancada da pia'
    if tipo == 'banheiro':
        return 1, '1 perto da pia, longe do box'
    if tipo == 'varanda':
        return 1, 'pelo menos 1'
    if area <= t['area_media_m2']:
        return 1, f'área até {br(t["area_media_m2"], 0)} m²'
    return math.ceil(round(perimetro / t['m_perimetro_sala_quarto'], 6)), \
        f'1 a cada {br(t["m_perimetro_sala_quarto"], 1)} m de perímetro (área acima de {br(t["area_media_m2"], 0)} m²)'


def calc_consumo(cfg, potencia=None, horas_dia=None, minutos_dia=None, kwh_mes=None, dias=30, tarifa=None):
    if tarifa is None:
        tarifa, estimada = cfg['tarifa_kwh'], True
    else:
        estimada = False
    tarifa = positivo('a tarifa (R$/kWh)', tarifa)
    if kwh_mes is not None:
        kwh = positivo('o consumo (kWh/mês)', kwh_mes)
        como = f'{br(kwh, 1)} kWh/mês (da etiqueta)'
    else:
        if potencia is None:
            raise ErroDado('diga a potência (--potencia, em watts) e o uso (--horas-dia ou --minutos-dia), '
                           'ou o consumo da etiqueta (--kwh-mes).')
        w = positivo('a potência (W)', potencia)
        if horas_dia is None and minutos_dia is None:
            raise ErroDado('diga quanto tempo fica ligado por dia: --horas-dia ou --minutos-dia.')
        h = positivo('as horas por dia', horas_dia) if horas_dia is not None \
            else positivo('os minutos por dia', minutos_dia) / 60.0
        if h > 24:
            raise ErroDado(f'um dia tem 24 horas; veio {br(h, 1)} horas por dia.')
        d = positivo('os dias de uso no mês', dias)
        kwh = w * h * d / 1000.0
        como = f'{br(w, 0)} W × {br(h, 2)} h/dia × {br(d, 0)} dias ÷ 1000 = {br(kwh, 1)} kWh/mês'
    return {"kwh": kwh, "tarifa": tarifa, "estimada": estimada, "mes": kwh * tarifa, "ano": kwh * tarifa * 12,
            "como": como}


def calc_troca(cfg, kwh_velho, kwh_novo, preco, tarifa=None):
    if tarifa is None:
        tarifa, estimada = cfg['tarifa_kwh'], True
    else:
        estimada = False
    tarifa = positivo('a tarifa (R$/kWh)', tarifa)
    v = positivo('o consumo do aparelho velho (kWh/mês)', kwh_velho)
    n = positivo('o consumo do aparelho novo (kWh/mês)', kwh_novo)
    p = positivo('o preço do aparelho novo (R$)', preco)
    economia = (v - n) * tarifa
    meses = p / economia if economia > 0 else None
    return {"velho": v, "novo": n, "preco": p, "tarifa": tarifa, "estimada": estimada,
            "economia_mes": economia, "economia_ano": economia * 12, "meses": meses}


def latas(litros, tamanhos):
    """Menos sobra possível com latas de 18 L e galões de 3,6 L (ou o que a base disser)."""
    grande, pequena = max(tamanhos), min(tamanhos)
    n_g = int(litros // grande)
    resto = litros - n_g * grande
    n_p = math.ceil(round(resto / pequena, 6)) if resto > 1e-9 else 0
    if n_p * pequena >= grande - 1e-9:
        n_g, n_p = n_g + 1, 0
    return n_g, n_p, n_g * grande + n_p * pequena


def calc_tinta(cfg, area, demaos=None, rendimento=None):
    t = cfg['tinta']
    area = positivo('a área a pintar (m²)', area)
    demaos = int(positivo('o número de demãos', demaos if demaos is not None else t['demaos']))
    rend = positivo('o rendimento (m² por litro por demão)', rendimento if rendimento is not None
                    else t['rendimento_m2_l_demao'])
    litros = area * demaos / rend
    n_g, n_p, total = latas(litros, t['latas_l'])
    so_p = math.ceil(round(litros / min(t['latas_l']), 6))
    return {"area": area, "demaos": demaos, "rendimento": rend, "rendimento_padrao": rendimento is None,
            "litros": litros, "latas_grandes": n_g, "latas_pequenas": n_p, "comprado": total,
            "so_pequenas": so_p, "tamanhos": t['latas_l']}


def calc_piso(cfg, area, perda=None, caixa=None):
    area = positivo('a área do piso (m²)', area)
    perda = positivo('a perda (%)', perda if perda is not None else cfg['piso']['perda_pct'], zero_ok=True)
    m2 = area * (1 + perda / 100.0)
    caixas = math.ceil(round(m2 / positivo('os m² por caixa', caixa), 6)) if caixa is not None else None
    return {"area": area, "perda": perda, "m2": m2, "caixa": caixa, "caixas": caixas}


# ---------------------------------------------------------------- planta

def ler_casa(caminho):
    if not os.path.exists(caminho):
        raise ErroDado(f'o arquivo "{caminho}" não existe.')
    try:
        casa = json.load(open(caminho, encoding='utf-8'))
    except json.JSONDecodeError as e:
        raise ErroDado(f'o arquivo da casa não é um JSON válido ({e}). Confira vírgulas e aspas (seção 8.3).')
    if not isinstance(casa, dict) or not isinstance(casa.get('comodos'), list) or not casa['comodos']:
        raise ErroDado('o JSON da casa precisa de uma lista "comodos" com pelo menos um cômodo (seção 8.3).')
    return casa


def calc_comodo(cfg, c, i):
    nome = str(c.get('nome') or f'Cômodo {i + 1}')
    tipo = normalizar_tipo(c.get('tipo'))
    larg = positivo(f'a largura de "{nome}" (m)', c.get('largura'))
    comp = positivo(f'o comprimento de "{nome}" (m)', c.get('comprimento'))
    pe_medido = c.get('pe_direito') is not None
    pe = positivo(f'o pé-direito de "{nome}" (m)', c.get('pe_direito', cfg['pe_direito_padrao']))
    area = larg * comp
    perim = 2 * (larg + comp)
    jan = c.get('janelas') or []
    if not isinstance(jan, list):
        raise ErroDado(f'"janelas" de "{nome}" precisa ser uma lista, como [{{"largura": 1.2, "altura": 1.0}}].')
    a_jan = 0.0
    a_vent = 0.0
    vent_informado = True
    for j in jan:
        a = positivo(f'a largura da janela de "{nome}"', j.get('largura')) * \
            positivo(f'a altura da janela de "{nome}"', j.get('altura'))
        a_jan += a
        if j.get('abre') is None:
            vent_informado = False
            a_vent += a
        else:
            fr = positivo(f'"abre" da janela de "{nome}" (0 a 1)', j.get('abre'), zero_ok=True)
            if fr > 1:
                raise ErroDado(f'"abre" da janela de "{nome}" é a fração que abre, de 0 a 1 (correr = 0.5).')
            a_vent += a * fr
    portas = int(positivo(f'o número de portas de "{nome}"', c.get('portas', 1), zero_ok=True))
    parede = max(perim * pe - a_jan - portas * cfg['tinta']['desconto_porta_m2'], 0.0)
    tom, tom_regra = tomadas_minimas(cfg, tipo, area, perim)
    luz = calc_luz(cfg, area, tipo=tipo)
    btu = None
    if tipo in cfg['btu']['tipos']:
        btu = calc_btu(cfg, area, c.get('pessoas', 1) or 1, c.get('sol', 'nenhum'), c.get('eletronicos', 0) or 0)
    jcfg = cfg['janela']
    janela = {}
    if tipo in jcfg['iluminar_tipos']:
        janela['iluminar'] = (a_jan, area * jcfg['iluminar'])
    if tipo in jcfg['ventilar_tipos']:
        janela['ventilar'] = (a_vent, area * jcfg['ventilar'])
    return {"nome": nome, "tipo": tipo, "largura": larg, "comprimento": comp, "pe_direito": pe,
            "pe_medido": pe_medido, "area": area, "perimetro": perim, "janela_area": a_jan,
            "janela_vent": a_vent, "vent_informado": vent_informado, "sem_janela": not jan, "portas": portas,
            "parede": parede, "teto": area, "tomadas": tom, "tomadas_regra": tom_regra, "luz": luz, "btu": btu,
            "janela": janela, "x": c.get('x'), "y": c.get('y')}


def calc_planta(cfg, casa):
    comodos = [calc_comodo(cfg, c, i) for i, c in enumerate(casa['comodos'])]
    return {"casa": casa.get('casa', ''), "norte": casa.get('norte'), "tensao": casa.get('tensao'),
            "comodos": comodos, "area_total": sum(c['area'] for c in comodos),
            "parede_total": sum(c['parede'] for c in comodos), "tomadas_total": sum(c['tomadas'] for c in comodos)}


def texto_planta(r, cfg):
    L = []
    L.append(f'Casa: {r["casa"] or "(sem descrição)"} · tensão {r["tensao"] or "[CONFERIR: 127 ou 220 V]"}'
             f' · norte: {r["norte"] or "[CONFERIR]"}')
    L.append('')
    L.append('Cômodo                 Medidas (m)     Área m²  Perím. m  Tomadas mín.  Luz (lm / W LED)  BTU')
    for c in r['comodos']:
        btu = br(c['btu']['comercial'], 0) if c['btu'] and c['btu']['comercial'] else ('acima' if c['btu'] else '—')
        L.append(f'{c["nome"][:22]:<22} {br(c["largura"]) + " × " + br(c["comprimento"]):<15} '
                 f'{br(c["area"]):>7}  {br(c["perimetro"]):>8}  {c["tomadas"]:>12}  '
                 f'{br(c["luz"]["lumens"], 0) + " / " + br(c["luz"]["watts"], 0):>16}  {btu}')
    L.append(f'{"Total":<22} {"":<15} {br(r["area_total"]):>7}  {"":>8}  {r["tomadas_total"]:>12}')
    L.append('')
    L.append('Contas por cômodo:')
    for c in r['comodos']:
        L.append(f'- {c["nome"]} ({c["tipo"]}): {br(c["largura"])} × {br(c["comprimento"])} = {br(c["area"])} m²;'
                 f' tomadas: {c["tomadas"]} ({c["tomadas_regra"]}, NBR 5410: mínimo, não o bom);'
                 f' luz: {num(c["area"])} m² × {br(c["luz"]["lux"], 0)} lux ÷ {br(c["luz"]["fator"], 1)}'
                 f' = {br(c["luz"]["lumens"], 0)} lm ≈ {br(c["luz"]["watts"], 0)} W de LED (estimativa).')
        if c['btu']:
            L.append(f'  BTU (estimativa; o instalador confere a carga térmica): {texto_btu(c["btu"], cfg)}.')
        for chave, (tem, pede) in c['janela'].items():
            frac = '1/6' if chave == 'iluminar' else '1/12'
            ok = 'ok' if tem >= pede - 1e-9 else 'ABAIXO'
            extra = ''
            if chave == 'ventilar' and not c['vent_informado'] and not c['sem_janela']:
                extra = ' (contando a janela inteira; janela de correr ventila só a metade: informe "abre")'
            L.append(f'  Janela para {chave}: {br(tem)} m² contra {br(pede)} m² ({frac} do piso) → {ok}{extra}'
                     ' [CONFERIR o código de obras da cidade].')
        if c['sem_janela'] and c['tipo'] in ('banheiro', 'cozinha', 'servico'):
            L.append('  Sem janela: precisa de exaustão mecânica com saída para fora (seção 9.4).')
        pe = br(c['pe_direito']) + (' m' if c['pe_medido'] else ' m [MEDIR: pé-direito não informado, usei o padrão]')
        L.append(f'  Parede para tinta: {br(c["perimetro"])} m × {pe} − janelas {br(c["janela_area"])} m²'
                 f' − {plural(c["portas"], "porta", "portas")} × {br(cfg["tinta"]["desconto_porta_m2"])} m² = {br(c["parede"])} m²;'
                 f' teto {br(c["teto"])} m².')
    L.append('')
    L.append(f'Parede total para tinta: {br(r["parede_total"])} m² (sem o teto). Medidas da planta: a que decide '
             'compra ou obra é conferida na trena [MEDIR].')
    return '\n'.join(L)


# ---------------------------------------------------------------- Baguá (Feng Shui, escola da porta)

BAGUA = [  # linha 0 = a da porta de entrada; coluna 0 = esquerda de quem entra
    [("Conhecimento", "terra"), ("Carreira", "água"), ("Pessoas prestativas e viagens", "metal")],
    [("Família", "madeira"), ("Centro (saúde)", "terra"), ("Filhos e criatividade", "metal")],
    [("Prosperidade", "madeira"), ("Fama e reputação", "fogo"), ("Relacionamento", "terra")],
]
LADOS = ("baixo", "cima", "esquerda", "direita")


def calc_bagua(r, porta):
    """Grade 3 × 3 do Baguá sobre o contorno da casa, com a parede da porta de entrada embaixo (escola BTB).
    Devolve as 9 áreas com a fração coberta por cômodos e os cômodos que caem em cada uma."""
    porta = str(porta or '').strip().lower()
    if porta not in LADOS:
        raise ErroDado('para o Baguá, diga em que lado do desenho fica a porta de entrada: "porta_entrada" no JSON '
                       f'(ou --bagua LADO) com um destes: {", ".join(LADOS)}.')
    com = r['comodos']
    if any(c['x'] is None or c['y'] is None for c in com):
        raise ErroDado('para o Baguá, todos os cômodos precisam de "x" e "y" (seção 8.3).')
    x0 = min(float(c['x']) for c in com)
    y0 = min(float(c['y']) for c in com)
    x1 = max(float(c['x']) + c['largura'] for c in com)
    y1 = max(float(c['y']) + c['comprimento'] for c in com)
    dx, dy = (x1 - x0) / 3, (y1 - y0) / 3
    celulas = []
    for i in range(3):          # i = coluna no desenho (x)
        for j in range(3):      # j = linha no desenho (y)
            if porta == 'baixo':
                lin, col = 2 - j, i
            elif porta == 'cima':
                lin, col = j, 2 - i
            elif porta == 'esquerda':
                lin, col = i, j
            else:
                lin, col = 2 - i, 2 - j
            cx0, cy0 = x0 + i * dx, y0 + j * dy
            cx1, cy1 = cx0 + dx, cy0 + dy
            dentro = []
            coberto = 0.0
            for c in com:
                ix = max(0.0, min(cx1, float(c['x']) + c['largura']) - max(cx0, float(c['x'])))
                iy = max(0.0, min(cy1, float(c['y']) + c['comprimento']) - max(cy0, float(c['y'])))
                if ix * iy > 1e-9:
                    coberto += ix * iy
                    dentro.append((ix * iy, c['nome']))
            nome, elem = BAGUA[lin][col]
            celulas.append({"area": nome, "elemento": elem, "lin": lin, "col": col,
                            "ret": (cx0, cy0, cx1, cy1), "cobertura": coberto / (dx * dy),
                            "comodos": [n for a, n in sorted(dentro, reverse=True) if a >= 0.5]})
    celulas.sort(key=lambda c: (c['lin'], c['col']))
    return {"porta": porta, "caixa": (x0, y0, x1, y1), "celulas": celulas}


def texto_bagua(b):
    L = [f'Baguá (Feng Shui, escola da porta de entrada; tradição, não ciência: seção 12.7). Porta de entrada '
         f'no lado "{b["porta"]}" do desenho; a grade 3 × 3 cobre o contorno da casa.']
    for c in b['celulas']:
        falta = ' · ÁREA FALTANDO pela tradição (menos da metade coberta)' if c['cobertura'] < 0.5 else ''
        com = ', '.join(c['comodos']) or 'nenhum cômodo'
        L.append(f'- {c["area"]} ({c["elemento"]}): {com}; {br(c["cobertura"] * 100, 0)}% coberta{falta}.')
    L.append('A linha da porta é a de baixo (Conhecimento, Carreira, Pessoas prestativas); a do fundo, Prosperidade, '
             'Fama e Relacionamento. Na escola da bússola o mapa segue o norte, não a porta: não misture as duas.')
    return '\n'.join(L)


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def svg_planta(r, bagua=None):
    """Esboço em SVG: retângulos na escala, nome e área de cada cômodo, seta do norte; com o Baguá, a grade."""
    esc_px = 60  # pixels por metro
    margem = 40
    comodos = r['comodos']
    sem_pos = [c for c in comodos if c['x'] is None or c['y'] is None]
    # Cômodo sem posição vai numa fila embaixo, com aviso.
    max_y = max([c['y'] + c['comprimento'] for c in comodos if c not in sem_pos] or [0])
    cursor = 0.0
    pos = {}
    for c in comodos:
        if c in sem_pos:
            pos[id(c)] = (cursor, max_y + (1.0 if max_y else 0))
            cursor += c['largura'] + 0.3
        else:
            pos[id(c)] = (float(c['x']), float(c['y']))
    larg_m = max(pos[id(c)][0] + c['largura'] for c in comodos)
    alt_m = max(pos[id(c)][1] + c['comprimento'] for c in comodos)
    titulo = str(r['casa'] or 'Planta')
    W = int(max(larg_m * esc_px + 2 * margem + 70, len(titulo) * 7.5 + 2 * margem, 460))
    H = int(alt_m * esc_px + 2 * margem + 60)
    cores = {"sala": "#FDE9D9", "quarto": "#E3F0F2", "cozinha": "#FFF4D6", "banheiro": "#DDEBF7",
             "servico": "#EDEDED", "escritorio": "#E9E4F5", "circulacao": "#F5F5F0", "varanda": "#E6F2E1",
             "atelie": "#FBE3EC", "outro": "#F0F0F0"}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'font-family="Arial, Helvetica, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
           f'<text x="{margem}" y="22" font-size="14" font-weight="bold" fill="#1F2937">{esc(titulo)}</text>',
           f'<text x="{margem}" y="40" font-size="12" fill="#4B5563">{br(r["area_total"])} m² · esboço do VITRÚVIO '
           'para conversar, não é projeto · medidas internas em metros</text>']
    for c in comodos:
        x0, y0 = pos[id(c)]
        x = margem + x0 * esc_px
        y = margem + 30 + y0 * esc_px
        w = c['largura'] * esc_px
        h = c['comprimento'] * esc_px
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{cores[c["tipo"]]}" '
                   'stroke="#374151" stroke-width="3"/>')
        cx, cy = x + w / 2, y + h / 2
        fs = 13 if w >= 110 else 11
        out.append(f'<text x="{cx:.1f}" y="{cy - 4:.1f}" font-size="{fs}" text-anchor="middle" fill="#111827" '
                   f'font-weight="bold">{esc(c["nome"])}</text>')
        out.append(f'<text x="{cx:.1f}" y="{cy + 12:.1f}" font-size="{fs - 1}" text-anchor="middle" fill="#374151">'
                   f'{br(c["largura"])} × {br(c["comprimento"])} · {br(c["area"], 1)} m²</text>')
        if c in sem_pos:
            out.append(f'<text x="{cx:.1f}" y="{cy + 26:.1f}" font-size="10" text-anchor="middle" fill="#B45309">'
                       'posição não informada</text>')
    # Seta do norte
    ang = {"cima": 0, "direita": 90, "baixo": 180, "esquerda": 270}
    norte = str(r['norte'] or '').strip().lower()
    try:
        graus = float(norte) if norte not in ang else ang[norte]
    except ValueError:
        graus = None
    nx, ny = W - 40, 70
    if graus is not None:
        out.append(f'<g transform="translate({nx},{ny}) rotate({graus:.0f})">'
                   '<line x1="0" y1="18" x2="0" y2="-18" stroke="#111827" stroke-width="3"/>'
                   '<path d="M0,-24 L-7,-10 L7,-10 Z" fill="#111827"/></g>')
        out.append(f'<text x="{nx}" y="{ny + 38}" font-size="12" text-anchor="middle" fill="#111827">N</text>')
    else:
        out.append(f'<text x="{nx}" y="{ny}" font-size="11" text-anchor="middle" fill="#B45309">N?</text>')
    if bagua:
        for c in bagua['celulas']:
            bx0, by0, bx1, by1 = c['ret']
            px, py = margem + bx0 * esc_px, margem + 30 + by0 * esc_px
            pw, ph = (bx1 - bx0) * esc_px, (by1 - by0) * esc_px
            out.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" fill="none" '
                       'stroke="#7C3AED" stroke-width="1.5" stroke-dasharray="6 4"/>')
            out.append(f'<text x="{px + 5:.1f}" y="{py + 13:.1f}" font-size="10" fill="#6D28D9" '
                       'stroke="#FFFFFF" stroke-width="3" paint-order="stroke">'
                       f'{esc(c["area"])} · {esc(c["elemento"])}</text>')
    # Escala de 1 m
    sx, sy = margem, H - 16
    out.append(f'<line x1="{sx}" y1="{sy}" x2="{sx + esc_px}" y2="{sy}" stroke="#111827" stroke-width="3"/>')
    out.append(f'<text x="{sx + esc_px + 8}" y="{sy + 4}" font-size="11" fill="#111827">1 m</text>')
    out.append('</svg>')
    return '\n'.join(out)


# ---------------------------------------------------------------- comandos

def cmd_planta(cfg, a):
    casa = ler_casa(a.arquivo)
    r = calc_planta(cfg, casa)
    print(texto_planta(r, cfg))
    bagua = None
    if a.bagua is not None:
        bagua = calc_bagua(r, a.bagua or casa.get('porta_entrada'))
        print('\n' + texto_bagua(bagua))
    if a.svg:
        with open(a.svg, 'w', encoding='utf-8') as f:
            f.write(svg_planta(r, bagua))
        print(f'\nDesenho salvo em {a.svg} (esboço para conversar, não é projeto executivo).')


def cmd_btu(cfg, a):
    r = calc_btu(cfg, a.area, a.pessoas, a.sol, a.aparelhos)
    print('BTU do ar-condicionado (estimativa; o instalador confere a carga térmica do lugar):')
    print(texto_btu(r, cfg) + '.')
    print('Ar inverter, na tensão da casa, em circuito exclusivo dimensionado pelo eletricista (seção 9.2).')


def cmd_consumo(cfg, a):
    r = calc_consumo(cfg, a.potencia, a.horas_dia, a.minutos_dia, a.kwh_mes, a.dias, a.tarifa)
    print(f'Consumo: {r["como"]}.')
    tar = f'{reais(r["tarifa"])}/kWh' + (f' ({cfg["tarifa_nota"]})' if r['estimada'] else ' (da conta)')
    print(f'Tarifa: {tar}.')
    print(f'Custo: {reais(r["mes"])} por mês e {reais(r["ano"])} por ano.')


def cmd_troca(cfg, a):
    r = calc_troca(cfg, a.kwh_velho, a.kwh_novo, a.preco, a.tarifa)
    tar = f'{reais(r["tarifa"])}/kWh' + (' (estimativa: use a da conta)' if r['estimada'] else ' (da conta)')
    print(f'Velho {br(r["velho"], 1)} kWh/mês, novo {br(r["novo"], 1)} kWh/mês, tarifa {tar}.')
    if r['meses'] is None:
        print('O aparelho novo não gasta menos: a troca não se paga pela energia. Decida por outro motivo '
              '(defeito, tamanho, segurança).')
        return
    anos = r['meses'] / 12
    print(f'Economia: ({br(r["velho"], 1)} − {br(r["novo"], 1)}) × {br(r["tarifa"])} = {reais(r["economia_mes"])}'
          f' por mês ({reais(r["economia_ano"])} por ano).')
    print(f'O novo, de {reais(r["preco"])}, se paga em {br(r["meses"], 0)} meses (perto de {br(anos, 1)} anos) '
          'só pela energia; conserto evitado e conforto não entram na conta.')


def cmd_tinta(cfg, a):
    r = calc_tinta(cfg, a.area, a.demaos, a.rendimento)
    g, p = max(r['tamanhos']), min(r['tamanhos'])
    rend = f'{br(r["rendimento"], 1)} m² por litro por demão' + (
        ' (estimativa; o rendimento da lata vence)' if r['rendimento_padrao'] else ' (da lata)')
    print(f'Tinta: {num(r["area"])} m² × {plural(r["demaos"], "demão", "demãos")} ÷ {rend} = '
          f'{br(r["litros"], 1)} litros.')
    partes = []
    if r['latas_grandes']:
        partes.append(f'{plural(r["latas_grandes"], "lata", "latas")} de {br(g, 0)} L')
    if r['latas_pequenas']:
        partes.append(f'{plural(r["latas_pequenas"], "galão", "galões")} de {br(p, 1)} L')
    alt = f' (ou {plural(r["so_pequenas"], "galão", "galões")} de {br(p, 1)} L)' if r['latas_grandes'] else ''
    print(f'Comprar: {" + ".join(partes) or "nada"} = {br(r["comprado"], 1)} L{alt}. Massa, selador e fundo à parte.')


def cmd_piso(cfg, a):
    r = calc_piso(cfg, a.area, a.perda, a.caixa)
    print(f'Piso: {num(r["area"])} m² + {num(r["perda"])}% de perda = {br(r["m2"])} m².')
    if r['caixas'] is not None:
        print(f'Caixas de {br(r["caixa"])} m²: {r["caixas"]} caixas ({br(r["caixas"] * r["caixa"])} m²), '
              'todas do mesmo lote (a tonalidade muda de lote para lote).')
    print('Perda maior (15% ou mais) para peça grande, assentamento na diagonal ou cômodo com muito recorte.')


def cmd_luz(cfg, a):
    r = calc_luz(cfg, a.area, a.tipo, a.lux)
    tipo = f' ({r["tipo"]})' if r['tipo'] else ''
    print(f'Luz geral{tipo}: {num(r["area"])} m² × {br(r["lux"], 0)} lux ÷ {br(r["fator"], 1)} (aproveitamento)'
          f' = {br(r["lumens"], 0)} lúmens ≈ {br(r["watts"], 0)} W de LED a {br(r["lm_w"], 0)} lm/W (estimativa).')
    print('Some a luz de tarefa (bancada, leitura, espelho) à parte; temperatura de cor e IRC na seção 12.1.')


# ---------------------------------------------------------------- testes

def testar():
    cfg = PADRAO
    falhas = []

    def ok(cond, msg):
        if not cond:
            falhas.append(msg)

    # Exemplo da seção 21: quarto 3,00 × 3,20, 2 pessoas, sol da tarde → 9.000 BTU
    r = calc_btu(cfg, 9.6, 2, 'tarde', 0)
    ok(abs(r['soma'] - 6360) < 1e-6, f'BTU soma {r["soma"]} != 6360')
    ok(abs(r['total'] - 7314) < 1e-6, f'BTU total {r["total"]} != 7314')
    ok(r['comercial'] == 9000, f'BTU comercial {r["comercial"]} != 9000')
    ok('9,6 m² × 600 = 5.760' in texto_btu(r, cfg) and '7.314' in texto_btu(r, cfg) and '9.000' in texto_btu(r, cfg),
       'texto do BTU igual ao da seção 21')
    ok(calc_btu(cfg, 10, 1, 'nenhum', 0)['comercial'] == 7000, 'BTU 10 m² sem sol deveria dar 7.000')
    ok(calc_btu(cfg, 80, 1, 'nenhum', 0)['comercial'] is None, '80 m² deveria passar do maior aparelho')
    # Tomadas
    ok(tomadas_minimas(cfg, 'sala', 16.32, 16.4)[0] == 4, 'sala perímetro 16,4 → 4 tomadas')
    ok(tomadas_minimas(cfg, 'quarto', 9.6, 12.4)[0] == 3, 'quarto perímetro 12,4 → 3 tomadas')
    ok(tomadas_minimas(cfg, 'quarto', 4.0, 10.0)[0] == 2, 'perímetro 10 exato → 2 tomadas (sem erro de ponto flutuante)')
    ok(tomadas_minimas(cfg, 'cozinha', 7.8, 11.2)[0] == 4, 'cozinha perímetro 11,2 → 4 tomadas')
    ok(tomadas_minimas(cfg, 'cozinha', 2.0, 5.0)[0] == 2, 'cozinha pequena → no mínimo 2 (bancada)')
    ok(tomadas_minimas(cfg, 'banheiro', 3.84, 8.0)[0] == 1, 'banheiro → 1')
    ok(tomadas_minimas(cfg, 'circulacao', 2.0, 6.0)[0] == 1, 'corredor até 6 m² → 1')
    ok(tomadas_minimas(cfg, 'circulacao', 6.6, 13.2)[0] == 3, 'hall acima de 6 m² → 1 a cada 5 m')
    # Luz
    l = calc_luz(cfg, 12, 'sala')
    ok(abs(l['lumens'] - 3000) < 1e-6 and l['watts'] == 30, f'luz sala 12 m² {l}')
    ok(calc_luz(cfg, 9, 'quarto')['watts'] == 23, 'watts arredondam para cima (22,5 → 23)')
    ok(abs(calc_luz(cfg, 10, lux=300)['lumens'] - 5000) < 1e-6, 'luz por lux')
    # Consumo
    c = calc_consumo(cfg, potencia=5500, minutos_dia=40, tarifa=1.05)
    ok(abs(c['kwh'] - 110) < 1e-6, f'chuveiro 5500 W 40 min → 110 kWh, veio {c["kwh"]}')
    ok(abs(c['mes'] - 115.5) < 1e-6, f'chuveiro R$ 115,50, veio {c["mes"]}')
    ok(calc_consumo(cfg, kwh_mes=32)['estimada'], 'sem tarifa deveria marcar estimativa')
    # Troca
    t = calc_troca(cfg, 70, 32, 3800, 1.05)
    ok(abs(t['economia_mes'] - 39.9) < 1e-6, f'troca economia {t["economia_mes"]}')
    ok(abs(t['meses'] - 3800 / 39.9) < 1e-6, 'troca meses')
    ok(calc_troca(cfg, 30, 40, 2000, 1.0)['meses'] is None, 'novo que gasta mais não se paga')
    # Tinta
    ti = calc_tinta(cfg, 42, 2, 10)
    ok(abs(ti['litros'] - 8.4) < 1e-6, f'tinta 8,4 L, veio {ti["litros"]}')
    ok((ti['latas_grandes'], ti['latas_pequenas']) == (0, 3), f'tinta 8,4 L → 3 galões, veio {ti}')
    ok(latas(16.0, [18.0, 3.6])[:2] == (1, 0), '16 L → 1 lata de 18 (5 galões dariam mais)')
    ok(latas(19.0, [18.0, 3.6])[:2] == (1, 1), '19 L → 1 lata + 1 galão')
    ok(latas(7.2, [18.0, 3.6])[:2] == (0, 2), '7,2 L → 2 galões exatos')
    # Piso
    p = calc_piso(cfg, 12.5, 10, 2.3)
    ok(abs(p['m2'] - 13.75) < 1e-6 and p['caixas'] == 6, f'piso 13,75 m² e 6 caixas, veio {p}')
    # Formato brasileiro
    ok(br(1234.5) == '1.234,50' and br(7314, 0) == '7.314', 'formato brasileiro')
    # Erros que param com mensagem
    for f, msg in [(lambda: calc_btu(cfg, -3), 'área negativa'), (lambda: normalizar_tipo('garagem2'), 'tipo'),
                   (lambda: calc_consumo(cfg, kwh_mes=10, tarifa=0), 'tarifa zero'),
                   (lambda: calc_consumo(cfg, potencia=100, horas_dia=30, tarifa=1), 'mais de 24 h'),
                   (lambda: calc_luz(cfg, 10), 'luz sem tipo nem lux')]:
        try:
            f()
            falhas.append(f'deveria dar erro: {msg}')
        except ErroDado:
            pass
    # Casa de exemplo
    exemplo = os.path.join(PASTA, 'exemplos', 'casa_exemplo.json')
    if os.path.exists(exemplo):
        r = calc_planta(cfg, ler_casa(exemplo))
        q = [c for c in r['comodos'] if c['nome'] == 'Quarto do casal']
        ok(q and q[0]['btu']['comercial'] == 9000, 'quarto do casal do exemplo → 9.000 BTU (seção 21)')
        s = svg_planta(r)
        ok(s.startswith('<svg') and s.rstrip().endswith('</svg>') and 'Quarto do casal' in s, 'SVG da planta')
        ok(abs(r['area_total'] - sum(c['area'] for c in r['comodos'])) < 1e-9, 'área total')
        bg = calc_bagua(r, 'baixo')
        cel = {c['area']: c for c in bg['celulas']}
        ok(len(bg['celulas']) == 9 and abs(sum(c['cobertura'] for c in bg['celulas']) / 9
                                               - r['area_total'] / ((bg['caixa'][2] - bg['caixa'][0]) *
                                                                    (bg['caixa'][3] - bg['caixa'][1]))) < 1e-9,
           'Baguá: 9 áreas e a cobertura soma a área da casa')
        ok(cel['Prosperidade']['comodos'][:1] == ['Sala'] and 'Quarto do casal' in cel['Conhecimento']['comodos'],
           'Baguá com a porta embaixo: Sala no fundo à esquerda, quarto do casal perto da porta à esquerda')
        bc = {c['area']: c for c in calc_bagua(r, 'cima')['celulas']}
        ok(bc['Pessoas prestativas e viagens']['comodos'][:1] == ['Sala'],
           'Baguá com a porta em cima: a sala (perto da porta, à direita de quem entra) cai em Pessoas prestativas')
        ok('Pessoas prestativas e viagens' in {c['area'] for c in bg['celulas'] if c['cobertura'] < 0.5} or
           cel['Pessoas prestativas e viagens']['cobertura'] < 1, 'casa em L: canto sem cômodo aparece')
        try:
            calc_bagua(r, 'frente')
            falhas.append('Baguá com lado errado deveria dar erro')
        except ErroDado:
            pass
    else:
        falhas.append('casa_exemplo.json não encontrada em VITRUVIO/exemplos/')
    # Base: a parte G precisa ler e bater com os padrões
    b = base_mais_nova()
    if b:
        cfg_b, nome = carregar_config(b)
        ok(nome is not None, f'a base {os.path.basename(b)} não tem o bloco JSON_VITRUVIO')
        ok(calc_btu(cfg_b, 9.6, 2, 'tarde')['comercial'] == 9000, 'com a base, o exemplo da seção 21 muda')
    n = 40
    if falhas:
        print(f'{len(falhas)} falha(s):')
        for f in falhas:
            print(' - ' + f)
        return 1
    print(f'Testes do calcular_casa.py: {n} conferências, 0 falhas.')
    return 0


def main(argv=None):
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument('--base', help='caminho da base (parte G); sem ele, usa a de data mais recente da pasta')
    p = argparse.ArgumentParser(description='Contas da casa do VITRÚVIO (seção 20).', parents=[comum])
    p.add_argument('--testar', action='store_true', help='roda os testes do script')
    sub = p.add_subparsers(dest='cmd')

    sp = sub.add_parser('planta', parents=[comum], help='contas de todos os cômodos do JSON da casa')
    sp.add_argument('arquivo')
    sp.add_argument('--svg', help='salva o desenho da planta neste arquivo .svg')
    sp.add_argument('--bagua', nargs='?', const='', default=None, metavar='LADO',
                    help='Baguá do Feng Shui (escola da porta); LADO da porta de entrada no desenho, ou o '
                         '"porta_entrada" do JSON: baixo, cima, esquerda, direita')

    sb = sub.add_parser('btu', parents=[comum], help='BTU do ar-condicionado')
    sb.add_argument('--area', type=float, required=True)
    sb.add_argument('--pessoas', type=int, default=1)
    sb.add_argument('--sol', default='nenhum', help='nenhum, manha, tarde, muito')
    sb.add_argument('--aparelhos', type=int, default=0, help='aparelhos que esquentam (TV, computador)')

    sc = sub.add_parser('consumo', parents=[comum], help='kWh e R$ de um aparelho')
    sc.add_argument('--potencia', type=float, help='watts')
    sc.add_argument('--horas-dia', type=float)
    sc.add_argument('--minutos-dia', type=float)
    sc.add_argument('--kwh-mes', type=float, help='consumo da etiqueta do Inmetro')
    sc.add_argument('--dias', type=float, default=30)
    sc.add_argument('--tarifa', type=float, help='R$ por kWh: total da conta ÷ kWh do mês')

    st = sub.add_parser('troca', parents=[comum], help='em quanto tempo o aparelho novo se paga')
    st.add_argument('--kwh-velho', type=float, required=True)
    st.add_argument('--kwh-novo', type=float, required=True)
    st.add_argument('--preco', type=float, required=True)
    st.add_argument('--tarifa', type=float)

    sn = sub.add_parser('tinta', parents=[comum], help='litros e latas de tinta')
    sn.add_argument('--area', type=float, required=True)
    sn.add_argument('--demaos', type=int)
    sn.add_argument('--rendimento', type=float, help='m² por litro por demão (o da lata)')

    sf = sub.add_parser('piso', parents=[comum], help='m² com perda e caixas')
    sf.add_argument('--area', type=float, required=True)
    sf.add_argument('--perda', type=float, help='% de perda (padrão 10)')
    sf.add_argument('--caixa', type=float, help='m² por caixa')

    sl = sub.add_parser('luz', parents=[comum], help='lúmens e watts de LED de um cômodo')
    sl.add_argument('--area', type=float, required=True)
    sl.add_argument('--tipo')
    sl.add_argument('--lux', type=float)

    a = p.parse_args(argv)
    if a.testar:
        return testar()
    if not a.cmd:
        p.print_help()
        return 0
    try:
        cfg, nome = carregar_config(a.base)
        print(f'Base: {nome} (parte G).' if nome else
              f'Base: não encontrada; usei os padrões do script (base de {PADRAO["base_data"]}).')
        {"planta": cmd_planta, "btu": cmd_btu, "consumo": cmd_consumo, "troca": cmd_troca, "tinta": cmd_tinta,
         "piso": cmd_piso, "luz": cmd_luz}[a.cmd](cfg, a)
    except ErroDado as e:
        print(f'Erro: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
