#!/usr/bin/env python3
"""SELDON · multidão: leva as reações de um painel para milhares de visitas e faz a conta do anúncio.

QUEM compra e por quê vem do painel (6 a 60 personas). O NÍVEL das taxas vem do arquivo de cenário, com fonte ou
marcado como suposição. Milhares de pessoas simuladas repetem as opiniões do painel: não são milhares de opiniões.

  python3 -I multidao.py rodar cenario.json [--visitas 50000] [--mundos 4000] [--semente 7]
  python3 -I multidao.py exemplo          mostra um cenario.json de exemplo (números inventados)
  python3 -I multidao.py --testar

cenario.json:
  personas   [{"id","intencao" 0-4,"trava","peso" (opcional: quantas pessoas reais ela representa)}]
  compra     [mín, provável, máx]  de cada visita que vira o primeiro pagamento (0 a 1)
  clique     [mín, provável, máx]  em reais (opcional: sem ele não há conta de anúncio)
  liquido    reais que sobram por cobrança, depois da taxa do pagamento, do imposto e da comissão
  renovacao  [[mín, provável, máx], ...]  chance de pagar a 2ª, a 3ª... cobrança (vazio = pagamento único)
  devolucao  [mín, provável, máx]  (opcional)
  consertos  {"nome do conserto": ["TRAVA", ...]}  (opcional)
Só biblioteca do Python, sem rede, sem gravar nada."""
import argparse, json, math, random, sys

PESO = [0.0, 0.1, 0.45, 1.5, 3.5]  # intenção -> chance relativa de comprar [SUPOSTO, sem calibragem]
RUIDO = 0.15                       # parte das pessoas que muda um ponto de intenção
MEIO_GANHO = 0.5                   # painel de IA é otimista: conserto vale metade do que ele promete

EXEMPLO = {
    "nome": "Assinatura de exemplo (números inventados)",
    "personas": [
        {"id": "P01", "intencao": 3, "trava": "MENSALIDADE"}, {"id": "P02", "intencao": 1, "trava": "PROVA"},
        {"id": "P03", "intencao": 0, "trava": "GRATIS"}, {"id": "P04", "intencao": 2, "trava": "CARTAO"},
        {"id": "P05", "intencao": 0, "trava": "SEM_NECESSIDADE"}, {"id": "P06", "intencao": 1, "trava": "PROVA"}],
    "compra": [0.003, 0.006, 0.012], "clique": [0.6, 1.0, 1.8], "liquido": 27.0,
    "renovacao": [[0.45, 0.57, 0.68], [0.62, 0.71, 0.78]], "devolucao": [0.02, 0.05, 0.1],
    "consertos": {"mostrar foto e comentário reais": ["PROVA"]}}


def faixa(v, nome, teto=1.0):
    if not (isinstance(v, list) and len(v) == 3 and all(isinstance(x, (int, float)) and math.isfinite(x) for x in v)):
        sys.exit(f'{nome}: use [mínimo, provável, máximo]')
    if not 0 <= v[0] <= v[1] <= v[2] or v[2] > teto:
        sys.exit(f'{nome}: precisa de 0 <= mínimo <= provável <= máximo <= {teto}')
    return v


def conferir(c):
    ps = c.get('personas') or []
    if not 6 <= len(ps) <= 60:
        sys.exit(f'personas: {len(ps)}; o painel vai de 6 a 60')
    for p in ps:
        if p.get('intencao') not in (0, 1, 2, 3, 4) or isinstance(p.get('intencao'), bool) or not p.get('trava'):
            sys.exit(f"persona {p.get('id')}: intencao de 0 a 4 e uma trava")
        if not (isinstance(p.get('peso', 1), (int, float)) and p.get('peso', 1) > 0):
            sys.exit(f"persona {p.get('id')}: peso maior que zero")
    if not any(p['intencao'] for p in ps):
        sys.exit('ninguém no painel compraria: não há multidão a fazer, volte para a oferta')
    faixa(c.get('compra'), 'compra')
    if c.get('clique') is not None:
        faixa(c['clique'], 'clique', 1e4)
        if c['clique'][0] <= 0:
            sys.exit('clique: o mínimo precisa ser maior que zero')
    for i, r in enumerate(c.get('renovacao') or []):
        faixa(r, f'renovacao {i + 2}')
    if c.get('devolucao') is not None:
        faixa(c['devolucao'], 'devolucao')
    if not (isinstance(c.get('liquido'), (int, float)) and c['liquido'] > 0):
        sys.exit('liquido: reais que sobram por cobrança, maior que zero')


def quantis(v, casas=2):
    s = sorted(v)
    return [round(s[min(len(s) - 1, int(q * len(s)))], casas) for q in (.1, .5, .9)]


def rodar(c, visitas=50000, mundos=4000, semente=7):
    conferir(c)
    R = random.Random(semente)
    tri = lambda f: R.triangular(f[0], f[2], f[1])
    ps = c['personas']
    quem = R.choices(ps, weights=[p.get('peso', 1) for p in ps], k=visitas)
    gente = []
    for p in quem:
        n = p['intencao']
        if R.random() < RUIDO:
            n = min(4, max(0, n + R.choice((-1, 1))))
        gente.append((n, p['trava']))
    base = sum(PESO[n] for n, _ in gente) / visitas
    duvida = [t for n, t in gente if n in (1, 2, 3)]
    travas = {t: round(100 * duvida.count(t) / len(duvida), 1) for t in set(duvida)} if duvida else {}
    por_id = {}
    for p in ps:
        por_id.setdefault(p['intencao'], []).append(p['id'])
    saida = {
        'nome': c.get('nome', ''), 'visitas': visitas, 'painel': len(ps), 'semente': semente,
        'intencao_pct': {i: round(100 * sum(n == i for n, _ in gente) / visitas, 1) for i in range(5)},
        'travas_de_quem_ficou_em_duvida_pct': dict(sorted(travas.items(), key=lambda x: -x[1])),
        'quem_mais_compraria': por_id.get(4, []) + por_id.get(3, [])}
    conv, recebe, cac, volta = [], [], [], []
    vivos = [[] for _ in c.get('renovacao') or []]
    for _ in range(mundos):
        x = tri(c['compra'])
        fica = 1 - (tri(c['devolucao']) if c.get('devolucao') else 0)
        soma = viva = 1.0
        for i, r in enumerate(c.get('renovacao') or []):
            viva *= tri(r)
            soma += viva
            vivos[i].append(100 * viva)
        ltv = c['liquido'] * soma * fica
        conv.append(100 * x)
        recebe.append(ltv)
        if c.get('clique'):
            k = tri(c['clique']) / max(x, 1e-9)
            cac.append(k)
            volta.append(ltv / k)
    saida['visita_vira_compra_pct'] = quantis(conv)
    saida['recebe_por_comprador'] = quantis(recebe)
    if vivos:
        saida['continua_pagando_pct'] = {f'cobranca {i + 2}': quantis(v, 0) for i, v in enumerate(vivos)}
    if c.get('clique'):
        saida['custo_por_comprador'] = quantis(cac, 0)
        saida['volta_por_1_real_de_anuncio'] = quantis(volta)
        saida['cenarios_com_lucro_pct'] = round(100 * sum(v > 1 for v in volta) / mundos, 1)
        saida['visitas_que_precisam_comprar_para_empatar_pct'] = round(100 * c['clique'][1] / quantis(recebe)[1], 2)
    if c.get('consertos'):
        saida['consertos_vezes'] = {}
        for nome, ts in c['consertos'].items():
            novo = sum(PESO[min(4, n + 1) if t in ts and n > 0 else n] for n, t in gente) / visitas
            saida['consertos_vezes'][nome] = round(1 + MEIO_GANHO * (novo / base - 1), 2)
    saida['ler_assim'] = ('Estimativa, não previsão. [10%, meio, 90%] dos cenários sorteados. As taxas são as do '
                          'cenario.json; o que o painel dá é quem, por quê e a ordem das travas. Termine no teste real.')
    return saida


def testar():
    ok, falhas = 0, []

    def ve(cond, nome):
        nonlocal ok
        if cond:
            ok += 1
        else:
            falhas.append(nome)

    def recusa(c):
        try:
            conferir(c)
        except SystemExit:
            return True
        return False
    a = rodar(EXEMPLO, 8000, 1500)
    ve(a == rodar(EXEMPLO, 8000, 1500), 'mesma semente, mesmo resultado')
    ve(a != rodar(EXEMPLO, 8000, 1500, 8), 'semente diferente muda')
    ve(abs(sum(a['intencao_pct'].values()) - 100) < .5, 'intenções somam 100')
    ve(all(v[0] <= v[1] <= v[2] for v in (a['visita_vira_compra_pct'], a['custo_por_comprador'], a['recebe_por_comprador'])), 'faixas em ordem')
    ve(.3 <= a['visita_vira_compra_pct'][0] and a['visita_vira_compra_pct'][2] <= 1.2, 'conversão dentro da faixa dada')
    ve(a['continua_pagando_pct']['cobranca 3'][1] < a['continua_pagando_pct']['cobranca 2'][1], 'retenção só cai')
    ve(1 < a['consertos_vezes']['mostrar foto e comentário reais'] < 2, 'conserto ajuda com metade do ganho')
    fixo = dict(EXEMPLO, compra=[.01] * 3, clique=[1.0] * 3, liquido=50, renovacao=[], devolucao=[.1] * 3)
    f = rodar(fixo, 2000, 50)
    ve(f['custo_por_comprador'][1] == 100, 'R$ 1 e 1% dão R$ 100 por comprador')
    ve(f['volta_por_1_real_de_anuncio'][1] == .45, 'R$ 45 sobre R$ 100 volta 0,45')
    ve(f['visitas_que_precisam_comprar_para_empatar_pct'] == 2.22, 'empate em 2,22%')
    ve(f['cenarios_com_lucro_pct'] == 0, 'sem lucro quando a conta não fecha')
    pesado = json.loads(json.dumps(EXEMPLO))
    pesado['personas'][2]['peso'] = 50
    ve(rodar(pesado, 4000, 50)['intencao_pct'][0] > a['intencao_pct'][0], 'peso da persona vale')
    sem = {k: v for k, v in EXEMPLO.items() if k != 'clique'}
    ve('custo_por_comprador' not in rodar(sem, 2000, 50), 'sem clique, sem conta de anúncio')
    ve(recusa(dict(EXEMPLO, personas=EXEMPLO['personas'][:5])), 'menos de 6 personas recusado')
    ve(recusa(dict(EXEMPLO, compra=[.02, .01, .03])), 'faixa fora de ordem recusada')
    ve(recusa(dict(EXEMPLO, compra=[.1, .5, 1.5])), 'taxa acima de 1 recusada')
    ve(recusa(dict(EXEMPLO, liquido=0)), 'líquido zero recusado')
    ve(recusa(dict(EXEMPLO, personas=[dict(p, intencao=0) for p in EXEMPLO['personas']])), 'painel sem interesse recusado')
    print(f'{ok} de {ok + len(falhas)} conferências passaram' + (': falhou ' + '; '.join(falhas) if falhas else ''))
    return 1 if falhas else 0


def main():
    if '--testar' in sys.argv[1:]:
        sys.exit(testar())
    p = argparse.ArgumentParser(description='SELDON: do painel para a multidão, com a conta do anúncio')
    s = p.add_subparsers(dest='acao', required=True)
    s.add_parser('exemplo')
    r = s.add_parser('rodar')
    r.add_argument('cenario')
    r.add_argument('--visitas', type=int, default=50000)
    r.add_argument('--mundos', type=int, default=4000)
    r.add_argument('--semente', type=int, default=7)
    a = p.parse_args()
    if a.acao == 'exemplo':
        print(json.dumps(EXEMPLO, ensure_ascii=False, indent=1))
        return
    if not (1000 <= a.visitas <= 200000 and 100 <= a.mundos <= 20000):
        sys.exit('visitas de 1.000 a 200.000 e mundos de 100 a 20.000')
    with open(a.cenario, encoding='utf-8') as f:
        c = json.load(f)
    print(json.dumps(rodar(c, a.visitas, a.mundos, a.semente), ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
