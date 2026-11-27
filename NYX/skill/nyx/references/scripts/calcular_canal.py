#!/usr/bin/env python3
"""Calculadora da NYX (canais dark no YouTube, Instagram e TikTok). Sem rede, sem dependência de fora.

Uso (da raiz do repositório agentes):
  python3 NYX/scripts/calcular_canal.py ypp     --inscritos 350 --horas 1200 [--shorts-90d 0] [--data 2026-11-26]
                                               [--ja-no-ypp] [--horas-dia 40] [--inscritos-dia 6] [--shorts-dia 0]
  python3 NYX/scripts/calcular_canal.py horas   --views 120000 --duracao-media 4.5
  python3 NYX/scripts/calcular_canal.py receita --views 300000 --rpm 4.5 [--rpm-min 2] [--rpm-max 8]
                                               [--shorts-views 0] [--rpm-shorts 0.3] [--shorts-90d 0] [--data ...] [--moeda R$]
  python3 NYX/scripts/calcular_canal.py custo   --videos-mes 20 --custo-video 35 [--fixo 150] --rpm 4.5
                                               [--views-mes 0] [--meses-ate-ypp 0]
  python3 NYX/scripts/calcular_canal.py risco   --plataforma youtube|instagram|tiktok|todas --marcas voz-ia,banco-de-imagens,...
  python3 NYX/scripts/calcular_canal.py risco   --listar
  python3 NYX/scripts/calcular_canal.py --testar

As regras de número (limiares do YPP, data de 01/02/2027, fundo de Shorts) vêm das páginas oficiais lidas em 26/11/2026
(base NYX_base_2026_11_26.md, parte A). Mudou a regra: base nova com data e este script no mesmo dia.
O RPM é sempre o do YouTube Studio do canal (ou de canal parecido, marcado como estimativa); o script não inventa RPM.
"""
import argparse, datetime as dt, math, sys

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

VIRADA = dt.date(2027, 2, 1)          # regras novas do YPP (answer/12843009)
REGRA_ANTIGA = {'horas': 4000, 'shorts': 10_000_000, 'inscritos': 1000, 'janela_horas': '12 meses'}
REGRA_NOVA = {'horas': 8000, 'shorts': 20_000_000, 'inscritos': 1000, 'janela_horas': '365 dias'}
FAIXA_CEDO = {'horas': 3000, 'shorts': 3_000_000, 'inscritos': 500}   # fan funding, sem mudança em 2027
FUNDO_SHORTS_2027 = 10_000_000       # views de Shorts em 90 dias para receber do fundo, a partir de 01/02/2027
ATIVO_2027 = {'horas': 1000, 'shorts': 1_000_000, 'longos': 2, 'shorts_envios': 5}

def data(s):
    if isinstance(s, dt.date): return s
    return dt.date.fromisoformat(s) if s else dt.date.today()

# Entradas da linha de comando: só número finito, zero ou maior (nan, inf e negativo dariam conta errada sem aviso)
def _numero(tipo, minimo_exclusivo=False):
    def ler(texto):
        try:
            v = tipo(texto)
        except ValueError:
            raise argparse.ArgumentTypeError(f'número inválido: {texto}')
        if not math.isfinite(v) or v < 0 or (minimo_exclusivo and v == 0):
            raise argparse.ArgumentTypeError(f'use um número finito {"maior que zero" if minimo_exclusivo else "zero ou maior"}: {texto}')
        return v
    return ler
NI, NF, POS = _numero(int), _numero(float), _numero(float, True)

def _data(texto):
    try:
        return dt.date.fromisoformat(texto)
    except ValueError:
        raise argparse.ArgumentTypeError(f'data inválida (use AAAA-MM-DD): {texto}')

def br(n, casas=0):
    s = f'{n:,.{casas}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')

# ---------------------------------------------------------------- YPP
def ypp(inscritos, horas, shorts90=0, hoje=None, ja_no_ypp=False, horas_dia=0.0, inscritos_dia=0.0, shorts_dia=0.0):
    hoje = hoje or dt.date.today()
    regra = REGRA_ANTIGA if hoje < VIRADA else REGRA_NOVA
    r = {'data': hoje.isoformat(), 'regra': 'antiga (até 31/01/2027)' if regra is REGRA_ANTIGA else 'nova (desde 01/02/2027)',
         'alvo_horas': regra['horas'], 'alvo_shorts': regra['shorts'], 'janela': regra['janela_horas']}
    r['falta_inscritos'] = max(0, regra['inscritos'] - inscritos)
    r['falta_horas'] = max(0, regra['horas'] - horas)
    r['falta_shorts'] = max(0, regra['shorts'] - shorts90)
    r['entra_por_horas'] = r['falta_inscritos'] == 0 and r['falta_horas'] == 0
    r['entra_por_shorts'] = r['falta_inscritos'] == 0 and r['falta_shorts'] == 0
    r['faixa_cedo'] = inscritos >= FAIXA_CEDO['inscritos'] and (horas >= FAIXA_CEDO['horas'] or shorts90 >= FAIXA_CEDO['shorts'])
    r['ja_no_ypp'] = ja_no_ypp
    # projeção (só soma: canal novo não perde horas antigas na janela)
    def dias(falta, ritmo):
        if falta <= 0: return 0
        return math.ceil(falta / ritmo) if ritmo > 0 else None
    def dias_horas(falta, alvo):
        # a janela das horas é de 12 meses: hora mais velha que 365 dias sai da conta,
        # então um ritmo que precisa de mais de 365 dias nunca chega à meta
        d = dias(falta, horas_dia)
        if d is not None and d > 365:
            return None, math.ceil(alvo / 365)
        return d, None
    d_ins = dias(r['falta_inscritos'], inscritos_dia)
    d_h, minimo = dias_horas(r['falta_horas'], regra['horas'])
    if minimo and not ja_no_ypp:
        r['ritmo_curto'] = (f"Com {br(horas_dia, 1)} horas por dia, o canal nunca junta {br(regra['horas'])} horas numa janela "
                            f"de 12 meses (hora com mais de 365 dias sai da conta): precisa de pelo menos {br(minimo)} horas por dia.")
        if regra is REGRA_ANTIGA:
            r['aviso_virada'] = ('Pelo ritmo, o canal não fecha as 4.000 horas antes de 01/02/2027; depois disso, canal novo precisa '
                                 f"de 8.000 horas em 365 dias (pelo menos {br(math.ceil(REGRA_NOVA['horas'] / 365))} horas por dia).")
    r['dias_por_horas'] = None if d_ins is None or d_h is None else max(d_ins, d_h)
    if r['dias_por_horas'] is not None and regra is REGRA_ANTIGA and not ja_no_ypp:
        chega = hoje + dt.timedelta(days=r['dias_por_horas'])
        r['chega_em'] = chega.isoformat()
        if chega >= VIRADA:
            # passou da virada: a meta vira 8.000 horas
            d_h2, minimo2 = dias_horas(max(0, REGRA_NOVA['horas'] - horas), REGRA_NOVA['horas'])
            r['dias_regra_nova'] = None if d_h2 is None else max(d_ins, d_h2)
            if minimo2:
                r['ritmo_curto_nova'] = (f"Com esse ritmo, as 8.000 horas nunca fecham numa janela de 12 meses: "
                                         f"precisa de pelo menos {br(minimo2)} horas por dia.")
            r['aviso_virada'] = ('Pelo ritmo, o canal não fecha as 4.000 horas antes de 01/02/2027; '
                                 'depois disso, canal novo precisa de 8.000 horas em 365 dias.')
    elif r['dias_por_horas'] is not None:
        r['chega_em'] = (hoje + dt.timedelta(days=r['dias_por_horas'])).isoformat()
    return r

def mostrar_ypp(r):
    print(f"YPP em {r['data']} · regra {r['regra']}")
    if r['ja_no_ypp']:
        print('O canal já está no YPP: os limiares de entrada não se aplicam.')
        print(f"Para continuar ativo (desde 01/02/2027): {br(ATIVO_2027['horas'])} horas em 365 dias, ou {br(ATIVO_2027['shorts'])} views de Shorts em 90 dias,"
              f" ou {ATIVO_2027['longos']} vídeos longos ou {ATIVO_2027['shorts_envios']} Shorts a cada 90 dias.")
        return
    print(f"Meta longa: {br(REGRA_ANTIGA['inscritos'])} inscritos + {br(r['alvo_horas'])} horas válidas em {r['janela']}.")
    print(f"Meta Shorts: {br(REGRA_ANTIGA['inscritos'])} inscritos + {br(r['alvo_shorts'])} views válidas de Shorts em 90 dias.")
    print(f"Falta: {br(r['falta_inscritos'])} inscritos · {br(r['falta_horas'])} horas · {br(r['falta_shorts'])} views de Shorts.")
    if r['entra_por_horas'] or r['entra_por_shorts']:
        print('Já pode pedir o YPP (a análise leva cerca de 1 mês).')
    if r['faixa_cedo']:
        print('Já cabe na faixa cedo (fan funding: membros, Super Thanks, Shopping), sem anúncio. [CONFERIR: 3 envios públicos em 90 dias]')
    if r.get('ritmo_curto'):
        print('AVISO: ' + r['ritmo_curto'])
    elif r.get('dias_por_horas') is None:
        print('Projeção: dê o ritmo por dia (--horas-dia e --inscritos-dia) para estimar a data.')
    else:
        print(f"Projeção pelo ritmo dado: {r['dias_por_horas']} dias (por volta de {r.get('chega_em')}).")
    if r.get('aviso_virada'):
        print('AVISO: ' + r['aviso_virada'])
        if r.get('dias_regra_nova') is not None:
            print(f"Com a meta de 8.000 horas, pelo mesmo ritmo: {r['dias_regra_nova']} dias.")
        if r.get('ritmo_curto_nova'):
            print('AVISO: ' + r['ritmo_curto_nova'])
    print('Horas do feed de Shorts não contam para a meta de horas.')

# ---------------------------------------------------------------- horas
def horas_de(views, duracao_media_min):
    return views * duracao_media_min / 60.0

def views_para(horas, duracao_media_min):
    return math.ceil(horas * 60.0 / duracao_media_min) if duracao_media_min > 0 else None

# ---------------------------------------------------------------- receita
def receita(views, rpm, rpm_min=None, rpm_max=None, shorts_views=0, rpm_shorts=0.0, shorts90=0, hoje=None):
    hoje = hoje or dt.date.today()
    cen = {}
    for nome, x in (('pessimista', rpm_min), ('base', rpm), ('otimista', rpm_max)):
        if x is None: continue
        cen[nome] = views / 1000.0 * x
    shorts = shorts_views / 1000.0 * rpm_shorts
    bloqueio = None
    if hoje >= VIRADA and shorts90 < FUNDO_SHORTS_2027 and shorts_views > 0:
        bloqueio = (f'Desde 01/02/2027, o fundo de Shorts só paga no mês em que o canal tem {br(FUNDO_SHORTS_2027)} views '
                    'válidas de Shorts nos últimos 90 dias; abaixo disso, a receita de Shorts do fundo é zero.')
        shorts = 0.0
    return {'longo': cen, 'shorts': shorts, 'bloqueio_shorts': bloqueio}

def mostrar_receita(r, moeda):
    print('Receita estimada no mês (RPM = o que o canal recebe por mil views, já depois da parte do YouTube):')
    for k, v in r['longo'].items():
        print(f'  Longos, {k}: {moeda} {br(v, 2)}')
    print(f"  Shorts: {moeda} {br(r['shorts'], 2)}")
    if r['bloqueio_shorts']: print('  AVISO: ' + r['bloqueio_shorts'])
    print('Estimativa, não promessa: o RPM muda por idioma, país do público, assunto, época do ano e duração do vídeo.')

# ---------------------------------------------------------------- custo
def custo(videos_mes, custo_video, fixo=0.0, rpm=None, views_mes=0, meses_ate_ypp=0):
    total = videos_mes * custo_video + fixo
    r = {'custo_mes': total, 'custo_por_video': (total / videos_mes) if videos_mes else None}
    if rpm:
        r['views_para_empatar'] = math.ceil(total / (rpm / 1000.0))
        if views_mes:
            r['lucro_mes'] = views_mes / 1000.0 * rpm - total
    if meses_ate_ypp:
        r['investimento_ate_ypp'] = total * meses_ate_ypp
    return r

def mostrar_custo(r, moeda):
    print(f"Custo do mês: {moeda} {br(r['custo_mes'], 2)} (por vídeo, com o fixo rateado: {moeda} {br(r['custo_por_video'] or 0, 2)})")
    if 'views_para_empatar' in r:
        print(f"Views por mês para empatar com esse RPM: {br(r['views_para_empatar'])}")
    if 'lucro_mes' in r:
        print(f"Resultado do mês com as views dadas: {moeda} {br(r['lucro_mes'], 2)}")
    if 'investimento_ate_ypp' in r:
        print(f"Dinheiro até monetizar (sem receita de anúncio nesse tempo): {moeda} {br(r['investimento_ate_ypp'], 2)} (MONETA decide se cabe no caixa)")

# ---------------------------------------------------------------- risco
# nível por plataforma: 'V' vermelho (perde monetização, recomendação ou o canal), 'A' amarelo (depende do resto), '-' não se aplica
MARCAS = {
    'reupload':            ('VVV', 'Vídeo de outra pessoa ou de outro site postado de novo sem mudança que conte',
                            'YT reutilizado (answer/1311392); Shorts: view inelegível (12504220); IG: originalidade, agregador sai das recomendações; TikTok: original [CONFERIR]',
                            'Fazer conteúdo próprio, ou comentar e transformar de verdade (com o MURDOCK sobre o uso)'),
    'compilacao':          ('VVV', 'Compilação de clipes de terceiros com pouca narrativa ou comentário',
                            'YT reutilizado e Shorts inelegível; IG: originalidade', 'Roteiro próprio com comentário que muda o sentido; clipes só com licença'),
    'leitura-de-terceiros':('VAA', 'Só ler texto que não é seu (artigo, livro, post do Reddit, notícia)',
                            'YT: "readings of other materials you did not originally create" (1311392)', 'Pesquisar em várias fontes e escrever o próprio roteiro, com análise'),
    'slideshow':           ('VAA', 'Sequência de imagens ou texto rolando, com pouca ou nenhuma narração, comentário ou valor educativo',
                            'YT inautêntico (1311392)', 'Narração com roteiro próprio, edição que acompanha a história'),
    'template-ia':         ('VAA', 'IA com modelo genérico: vídeos que parecem feitos em série, trocando só palavras ou imagens',
                            'YT inautêntico: "giving the impression of mass production" (1311392)', 'Cada vídeo com ideia, pesquisa e estrutura próprias; série com variação real'),
    'volume-alto':         ('VAA', 'Muitos vídeos parecidos por dia, gerados com pouca mudança',
                            'YT spam: "churn out high volumes of similar content" (2801973)', 'Cadência que a equipe dá conta com qualidade; o que manda é a retenção'),
    'mesma-musica-imagens':('AAA', 'A mesma música de fundo e as mesmas imagens de IA repetidas em muitos vídeos',
                            'YT spam, exemplo citado (2801973)', 'Variar trilha e visual por vídeo; licença de cada música (MURDOCK)'),
    'rede-coordenada':     ('VAA', 'Vários canais iguais postando o mesmo conteúdo (rede para inflar)',
                            'YT spam: redes coordenadas (2801973)', 'Cada canal com público, idioma ou assunto próprio, e conteúdo próprio'),
    'titulo-enganoso':     ('VVV', 'Título ou capa que promete o que o vídeo não mostra',
                            'YT spam: metadados enganosos (2801973); derruba a retenção', 'Curiosidade sim, mentira não: a capa mostra o que o vídeo entrega'),
    'pessoa-real-ia':      ('VVV', 'Pessoa real, lugar ou fato real alterado por IA de jeito realista, sem rótulo',
                            'YT divulgação de IA (14328491); TikTok exige rótulo de IA realista (newsroom 24/11/2025); IG [CONFERIR]',
                            'Rotular sempre; voz ou rosto de pessoa real só com a MÍSTICA; nunca para enganar'),
    'persona-especialista':('VVV', 'Persona de IA de médico, advogado ou consultor financeiro em tema sensível',
                            'YT (1311392); TikTok Shop BR proíbe persona profissional falsa (20/09/2026)', 'Narrador sem fingir profissão; fonte citada; tema de saúde e dinheiro com cuidado'),
    'musica-sem-licenca':  ('VVV', 'Música, trecho de filme ou de série sem licença',
                            'Direito autoral (Lei 9.610/1998) e Content ID; Shorts com conteúdo reivindicado acima de 1 min é bloqueado (12504220)',
                            'Biblioteca de áudio da plataforma ou licença clara (MURDOCK)'),
    'remover-marca-dagua': ('VVV', 'Apagar a marca d\'água de vídeo de outra pessoa para postar',
                            'Direito autoral e originalidade (IG: edição fraca não conta)', 'Não fazer'),
    'edicao-fraca':        ('AVA', 'Só borda, marca d\'água, velocidade, legenda nova ou crédito em vídeo de outro',
                            'IG: "não conta" como original (original-content-guidelines)', 'Conteúdo próprio; para curadoria, repost ou Stories'),
    'infantil':            ('AAA', 'Conteúdo feito para crianças',
                            'YT: marcar "para crianças" (anúncio sem personalização, menos recursos) [CONFERIR answer/9713557]; QUÍRON para a idade',
                            'Marcar certo; QUÍRON confere o que serve para a idade; nada de personagem famoso sem licença'),
    'voz-ia':              ('AAA', 'Narração por voz sintética (não é proibida em si)',
                            'YT não proíbe; o que pesa é o resto (roteiro, valor, variedade). Voz clonada da própria pessoa não precisa de rótulo no YT (14328491)',
                            'Roteiro original, pausa e entonação conferidas; voz de pessoa real só com a MÍSTICA'),
    'banco-de-imagens':    ('AAA', 'Imagens e vídeos de banco como base visual',
                            'Licença de cada banco; canal "intercambiável de vídeo para vídeo" não monetiza (1311392)', 'Licença guardada; visual que acompanha o roteiro, não enfeite'),
    'traducao-de-outro':   ('VAA', 'Traduzir e dublar vídeo de outro canal',
                            'YT reutilizado (conteúdo de outra fonte) e direito autoral', 'Roteiro próprio no outro idioma; dublagem só do próprio vídeo (dublagem automática do YT)'),
}
MITIGA = {'roteiro-original': 'roteiro próprio, com pesquisa', 'comentario': 'comentário ou análise que muda o sentido',
          'edicao-propria': 'edição feita para cada vídeo', 'variedade': 'visual e trilha que variam por vídeo',
          'rotulo-ia': 'rótulo de IA ligado quando realista'}
PLAT = {'youtube': 0, 'instagram': 1, 'tiktok': 2}

def risco(plataforma, marcas):
    plats = list(PLAT) if plataforma == 'todas' else [plataforma]
    desconhecidas = [m for m in marcas if m not in MARCAS and m not in MITIGA]
    if desconhecidas:
        raise SystemExit('Marca desconhecida: ' + ', '.join(desconhecidas) + ' (use --listar)')
    mit = [m for m in marcas if m in MITIGA]
    out = {}
    for p in plats:
        itens, pior = [], 'VERDE'
        for m in marcas:
            if m not in MARCAS: continue
            nivel = MARCAS[m][0][PLAT[p]]
            if nivel == '-': continue
            cor = 'VERMELHO' if nivel == 'V' else 'AMARELO'
            if m == 'pessoa-real-ia' and 'rotulo-ia' in mit:
                cor = 'AMARELO'
            itens.append((cor, m))
        ama = [m for c, m in itens if c == 'AMARELO']
        if any(c == 'VERMELHO' for c, _ in itens):
            pior = 'VERMELHO'
        elif ama:
            fortes = {'roteiro-original', 'edicao-propria'} - set(mit)
            pior = 'AMARELO' if (len(ama) >= 2 and fortes) else 'AMARELO (baixo)'
        out[p] = (pior, itens)
    return out, mit

def mostrar_risco(out, mit):
    for p, (pior, itens) in out.items():
        print(f'{p.upper()}: {pior}')
        for cor, m in itens:
            _, o_que, regra, saida = MARCAS[m]
            print(f'  [{cor}] {m}: {o_que}. Regra: {regra}. Saída: {saida}.')
    if mit:
        print('A favor: ' + '; '.join(MITIGA[m] for m in mit) + '.')
    print('O semáforo aponta risco pela regra escrita; quem decide é a plataforma. Vermelho: não publicar assim.')

# ---------------------------------------------------------------- testes
def testar():
    falhas, n = [], 0
    def ok(cond, nome):
        nonlocal n
        n += 1
        if not cond: falhas.append(nome)
    r = ypp(350, 1200, hoje=dt.date(2026, 11, 26))
    ok(r['alvo_horas'] == 4000 and r['falta_inscritos'] == 650 and r['falta_horas'] == 2800, 'ypp regra antiga')
    r = ypp(1200, 5000, hoje=dt.date(2027, 3, 1))
    ok(r['alvo_horas'] == 8000 and not r['entra_por_horas'] and r['falta_horas'] == 3000, 'ypp regra nova')
    r = ypp(1000, 4000, hoje=dt.date(2027, 1, 31))
    ok(r['entra_por_horas'], 'ypp entra no último dia da regra antiga')
    r = ypp(1000, 4000, hoje=dt.date(2027, 2, 1))
    ok(not r['entra_por_horas'] and r['falta_horas'] == 4000, 'ypp mesma conta no dia da virada')
    r = ypp(0, 0, hoje=dt.date(2026, 11, 26), horas_dia=30, inscritos_dia=10)
    ok(r['dias_por_horas'] == 134 and 'aviso_virada' in r and r['dias_regra_nova'] == 267, 'ypp projeção cruza a virada')
    r = ypp(600, 3100, hoje=dt.date(2026, 11, 26))
    ok(r['faixa_cedo'], 'faixa cedo')
    r = ypp(1500, 0, shorts90=10_000_000, hoje=dt.date(2026, 12, 1))
    ok(r['entra_por_shorts'], 'entra por Shorts antes da virada')
    r = ypp(1500, 0, shorts90=10_000_000, hoje=dt.date(2027, 2, 2))
    ok(not r['entra_por_shorts'] and r['falta_shorts'] == 10_000_000, 'Shorts depois da virada pede 20 mi')
    r = ypp(0, 0, hoje=dt.date(2026, 11, 26), horas_dia=10, inscritos_dia=5)
    ok(r['dias_por_horas'] is None and 'ritmo_curto' in r and 'aviso_virada' in r, 'ritmo que não fecha a janela de 12 meses')
    r = ypp(0, 0, hoje=dt.date(2026, 11, 26), horas_dia=15, inscritos_dia=5)
    ok(r['dias_por_horas'] == 267 and r['dias_regra_nova'] is None and 'ritmo_curto_nova' in r, 'fecha 4.000 mas não 8.000')
    r = ypp(10, 10, hoje=dt.date(2026, 11, 26), horas_dia=0, inscritos_dia=5)
    ok(r['dias_por_horas'] is None, 'sem ritmo de horas, sem projeção')
    ok(abs(horas_de(120000, 4.0) - 8000) < 1e-9, 'horas de views')
    ok(views_para(8000, 4.0) == 120000, 'views para horas')
    rc = receita(300000, 4.5, 2, 8)
    ok(abs(rc['longo']['base'] - 1350) < 1e-9 and abs(rc['longo']['pessimista'] - 600) < 1e-9, 'receita longos')
    rc = receita(0, 4, shorts_views=1_000_000, rpm_shorts=0.3, shorts90=2_000_000, hoje=dt.date(2026, 12, 1))
    ok(abs(rc['shorts'] - 300) < 1e-9 and rc['bloqueio_shorts'] is None, 'shorts antes da virada')
    rc = receita(0, 4, shorts_views=1_000_000, rpm_shorts=0.3, shorts90=2_000_000, hoje=dt.date(2027, 3, 1))
    ok(rc['shorts'] == 0 and rc['bloqueio_shorts'], 'shorts abaixo de 10 mi depois da virada')
    cu = custo(20, 35, 150, rpm=4.5, views_mes=300000, meses_ate_ypp=6)
    ok(cu['custo_mes'] == 850 and cu['views_para_empatar'] == 188889 and abs(cu['lucro_mes'] - 500) < 1e-9
       and cu['investimento_ate_ypp'] == 5100, 'custo')
    o, _ = risco('youtube', ['voz-ia', 'banco-de-imagens', 'roteiro-original', 'edicao-propria'])
    ok(o['youtube'][0] == 'AMARELO (baixo)', 'voz IA com roteiro próprio')
    o, _ = risco('youtube', ['voz-ia', 'banco-de-imagens'])
    ok(o['youtube'][0] == 'AMARELO', 'voz IA e banco sem roteiro próprio')
    o, _ = risco('todas', ['reupload'])
    ok(all(v[0] == 'VERMELHO' for v in o.values()), 'reupload vermelho em todas')
    o, _ = risco('instagram', ['edicao-fraca'])
    ok(o['instagram'][0] == 'VERMELHO', 'edição fraca vermelha no Instagram')
    o, _ = risco('youtube', ['pessoa-real-ia', 'rotulo-ia', 'roteiro-original', 'edicao-propria'])
    ok(o['youtube'][0].startswith('AMARELO'), 'pessoa real com rótulo vira amarelo')
    o, _ = risco('youtube', ['roteiro-original'])
    ok(o['youtube'][0] == 'VERDE', 'sem marca de risco')
    try:
        risco('youtube', ['inventada']); ok(False, 'marca desconhecida recusada')
    except SystemExit:
        ok(True, 'marca desconhecida recusada')
    for ruim in (['ypp', '--inscritos', '-5', '--horas', '0'], ['ypp', '--inscritos', '1', '--horas', 'nan'],
                 ['horas', '--duracao-media', '0', '--meta-horas', '8000'], ['ypp', '--inscritos', '1', '--horas', '1', '--data', '2027-13-01']):
        try:
            import io, contextlib
            with contextlib.redirect_stderr(io.StringIO()):
                main(ruim)
            ok(False, 'entrada inválida recusada: ' + ' '.join(ruim))
        except SystemExit as e:
            ok(e.code == 2, 'entrada inválida recusada: ' + ' '.join(ruim))
    print(f'{n} conferências, {len(falhas)} falha(s)')
    for f in falhas: print('  FALHOU:', f)
    return 1 if falhas else 0

# ---------------------------------------------------------------- linha de comando
def main(argv=None):
    if argv is None: argv = sys.argv[1:]
    if argv and argv[0] == '--testar':
        return testar()
    p = argparse.ArgumentParser(description='Calculadora da NYX (canais dark)')
    s = p.add_subparsers(dest='cmd', required=True)
    a = s.add_parser('ypp'); a.add_argument('--inscritos', type=NI, required=True); a.add_argument('--horas', type=NF, required=True)
    a.add_argument('--shorts-90d', type=NI, default=0); a.add_argument('--data', type=_data); a.add_argument('--ja-no-ypp', action='store_true')
    a.add_argument('--horas-dia', type=NF, default=0); a.add_argument('--inscritos-dia', type=NF, default=0); a.add_argument('--shorts-dia', type=NF, default=0)
    b = s.add_parser('horas'); b.add_argument('--views', type=NI); b.add_argument('--duracao-media', type=POS, required=True); b.add_argument('--meta-horas', type=NF)
    c = s.add_parser('receita'); c.add_argument('--views', type=NI, default=0); c.add_argument('--rpm', type=NF, required=True)
    c.add_argument('--rpm-min', type=NF); c.add_argument('--rpm-max', type=NF); c.add_argument('--shorts-views', type=NI, default=0)
    c.add_argument('--rpm-shorts', type=NF, default=0); c.add_argument('--shorts-90d', type=NI, default=0); c.add_argument('--data', type=_data); c.add_argument('--moeda', default='R$')
    d = s.add_parser('custo'); d.add_argument('--videos-mes', type=NI, required=True); d.add_argument('--custo-video', type=NF, required=True)
    d.add_argument('--fixo', type=NF, default=0); d.add_argument('--rpm', type=NF); d.add_argument('--views-mes', type=NI, default=0)
    d.add_argument('--meses-ate-ypp', type=NI, default=0); d.add_argument('--moeda', default='R$')
    e = s.add_parser('risco'); e.add_argument('--plataforma', default='todas', choices=['youtube', 'instagram', 'tiktok', 'todas'])
    e.add_argument('--marcas', default=''); e.add_argument('--listar', action='store_true')
    x = p.parse_args(argv)
    if x.cmd == 'ypp':
        mostrar_ypp(ypp(x.inscritos, x.horas, x.shorts_90d, data(x.data), x.ja_no_ypp, x.horas_dia, x.inscritos_dia, x.shorts_dia))
    elif x.cmd == 'horas':
        if x.views is not None:
            print(f'{br(x.views)} views × {br(x.duracao_media, 1)} min de duração média = {br(horas_de(x.views, x.duracao_media), 1)} horas de exibição')
        if x.meta_horas:
            print(f'Para {br(x.meta_horas)} horas com {br(x.duracao_media, 1)} min de duração média: {br(views_para(x.meta_horas, x.duracao_media))} views de vídeos longos')
    elif x.cmd == 'receita':
        mostrar_receita(receita(x.views, x.rpm, x.rpm_min, x.rpm_max, x.shorts_views, x.rpm_shorts, x.shorts_90d, data(x.data)), x.moeda)
    elif x.cmd == 'custo':
        mostrar_custo(custo(x.videos_mes, x.custo_video, x.fixo, x.rpm, x.views_mes, x.meses_ate_ypp), x.moeda)
    elif x.cmd == 'risco':
        if x.listar:
            for m, (niv, o_que, _, _) in MARCAS.items():
                print(f'{m}: {o_que} (YouTube {niv[0]}, Instagram {niv[1]}, TikTok {niv[2]})')
            print('A favor: ' + ', '.join(f'{k} ({v})' for k, v in MITIGA.items()))
            return 0
        out, mit = risco(x.plataforma, [m.strip() for m in x.marcas.split(',') if m.strip()])
        mostrar_risco(out, mit)
    return 0

if __name__ == '__main__':
    sys.exit(main())
