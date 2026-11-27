"""Motor de referência das taxas da Shopee (conferido com 15 pedidos reais em 30/10/2026)."""
from decimal import Decimal as D, ROUND_HALF_UP

def r2(x):
    return float(D(repr(x)).quantize(D('0.01'), rounding=ROUND_HALF_UP)) if not isinstance(x, D) else float(x.quantize(D('0.01'), rounding=ROUND_HALF_UP))

def R(x):
    # arredonda ao centavo, meio para cima, sem erro de ponto flutuante
    return float(D(str(round(x, 10))).quantize(D('0.01'), rounding=ROUND_HALF_UP))

TRANS = 0.014
# (de, ate, comissao, fixo)
FAIXAS = [
    (0.00, 79.99, 0.20, 4.50),
    (80.00, 99.99, 0.14, 16.0),
    (100.00, 199.99, 0.14, 20.0),
    (200.00, 499.99, 0.14, 26.0),
    (500.00, 1e12, 0.14, 26.0),
]
LIMITE_METADE = 9.00
CPF_ADIC = 3.0
DEV_FACIL = 0.49

def faixa(preco_item):
    for i, (de, ate, c, f) in enumerate(FAIXAS):
        if preco_item <= ate + 1e-9:
            return i
    return len(FAIXAS) - 1

def calcula(P, custo=0.0, insumos=0.0, desc=0.0, cupom_rs=0.0, cupom_pct=0.0, imposto=0.0,
            adic=0.0, loja='cnpj', afiliado=0.0, ads=0.0, dev_facil=False, campanha=0.0, frete=0.0):
    desconto = R(P * desc)
    pd = R(P - desconto)
    cupom = R(pd * cupom_pct) + cupom_rs
    cupom = min(cupom, pd)
    b = R(pd - cupom)
    i = faixa(pd)
    de, ate, c, f = FAIXAS[i]
    if pd < LIMITE_METADE:
        f = R(pd / 2)
    cpf = CPF_ADIC if loja == 'cpf450' else 0.0
    bruta = R(b * (c - TRANS))
    trans = R(b * TRANS)
    serv = R(b * adic)
    afi = R(b * afiliado)
    camp = R(b * campanha)
    dev = DEV_FACIL if dev_facil else 0.0
    taxas = R(bruta + trans + f + cpf + serv + afi + camp + dev + frete)
    repasse = R(b - taxas)
    imp = R(pd * imposto)
    adsv = R(b * ads)
    lucro = R(repasse - imp - adsv - custo - insumos)
    return dict(P=P, pd=pd, desconto=desconto, cupom=cupom, b=b, faixa=i, c=c, fixo=f, cpf=cpf, bruta=bruta, trans=trans,
                serv=serv, afi=afi, camp=camp, dev=dev, frete=frete, taxas=taxas, repasse=repasse,
                imp=imp, ads=adsv, custo=custo, insumos=insumos, lucro=lucro)

def alvo(res, modo, m):
    if modo == 'custo':
        return R(m * (res['custo'] + res['insumos']))
    if modo == 'preco':
        return R(m * res['b'])
    return m

LOS = [0.0, 9.0, 80.0, 100.0, 200.0, 500.0]
HIS = [8.99, 79.99, 99.99, 199.99, 499.99, 1e12]
CS = [0.20, 0.20, 0.14, 0.14, 0.14, 0.14]
FS = [0.0, 4.5, 16.0, 20.0, 26.0, 26.0]
HS = [0.5, 0, 0, 0, 0, 0]

def preco_analitico(modo, m, custo=0.0, insumos=0.0, desc=0.0, cupom_rs=0.0, cupom_pct=0.0, imposto=0.0,
                    adic=0.0, loja='cnpj', afiliado=0.0, ads=0.0, dev_facil=False, campanha=0.0, frete=0.0, V=None):
    X = custo + insumos
    mb = m if modo == 'preco' else 0.0
    kc = m if modo == 'custo' else 0.0
    V0 = m if modo == 'rs' else 0.0
    cpf = CPF_ADIC if loja == 'cpf450' else 0.0
    dev = DEV_FACIL if dev_facil else 0.0
    best = None
    for lo, hi, c, F, h in zip(LOS, HIS, CS, FS, HS):
        A = 1 - c - adic - afiliado - campanha - ads
        den = (1 - cupom_pct) * (A - mb) - imposto - h
        num = V0 + kc * X + cupom_rs * (A - mb) + F + cpf + dev + frete + X
        if den <= 0:
            continue
        pdv = max(num / den, lo)
        if pdv <= hi and (best is None or pdv < best):
            best = pdv
    if best is None:
        return None
    import math
    return math.ceil(round(best / (1 - desc) * 100, 6)) / 100

def preco_minimo(modo, m, **kw):
    # varre de centavo em centavo: exato com arredondamento e saltos de faixa
    for cents in range(1, 5_000_000):
        P = cents / 100
        res = calcula(P, **kw)
        if res['b'] <= 0:
            continue
        if res['lucro'] >= alvo(res, modo, m) - 1e-9:
            return P, res
    return None, None

if __name__ == '__main__':
    # 15 pedidos: (loja, preco_itens, itens, cupom_loja, cupom_shopee, taxas_painel, renda_painel)
    pedidos = [
        ('ilum', 16.73, 1, 0, 0, 7.84, 8.89),
        ('ilum', 14.32, 1, 0, 0.71, 6.65, 6.96),
        ('ilum', 11.92, 1, 0, 0, 6.89, 5.03),
        ('ilum', 28.90, 1, 0, 0, 10.28, 18.62),
        ('ilum', 20.38, 1, 0, 0, 8.58, 11.80),
        ('ilum', 34.76, 1, 0, 0, 11.46, 23.30),
        ('deco', 45.80, 2, 1.00, 0, 20.20, 24.60),
        ('deco', 18.90, 1, 0, 0, 9.23, 9.67),
        ('deco', 19.74, 1, 0, 0, 9.44, 10.30),
        ('deco', 62.36, 2, 1.00, 0, 24.34, 37.02),
        ('deco', 12.40, 1, 0, 0, 7.60, 4.80),
        ('deco', 105.78, 2, 1.00, 0, 35.20, 69.58),
        ('deco', 50.64, 2, 1.00, 2.49, 18.91, 28.24),
        ('deco', 63.88, 1, 1.00, 0, 20.22, 42.66),
        ('deco', 45.54, 2, 0, 3.96, 16.43, 25.15),
    ]
    ok = 0
    for loja, p, n, cl, cs, tx, renda in pedidos:
        b = R(p - cl)
        adic = 0.05 if loja == 'deco' else 0.0
        taxas = R(R(b*0.186) + R(b*0.014) + 4.5*n + R(b*adic) - cs)
        rd = R(p - cs - cl - taxas)
        good = abs(taxas - tx) < 0.005 and abs(rd - renda) < 0.005
        ok += good
        print(loja, p, taxas, tx, rd, renda, 'OK' if good else 'DIFERENTE')
    print('bateram', ok, 'de', len(pedidos))
    # exemplo da Central
    kw = dict(custo=2.43, insumos=0.49, desc=0.05, cupom_rs=1.0, imposto=0.10)
    for adic in (0, 0.05):
        for modo, m in (('preco', 0.20), ('custo', 0.20)):
            P, res = preco_minimo(modo, m, adic=adic, **kw)
            print('adic', adic, modo, m, '->', P, res['lucro'], res['repasse'])
    print(calcula(20.90, adic=0, **kw))

def preco_com_ajuste(modo, m, maxk=60, **kw):
    P0 = preco_analitico(modo, m, **kw)
    if P0 is None:
        return None, None, None
    for k in range(maxk):
        P = round(P0 + k / 100, 2)
        res = calcula(P, **kw)
        if res['b'] > 0 and res['lucro'] >= alvo(res, modo, m) - 1e-9:
            return P, k, res
    return None, None, None
