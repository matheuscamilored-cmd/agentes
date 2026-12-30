#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kit de Instagram do PARKER (desde a v1.13, 26/11/2026). Só calcula e confere: sem rede, sem instalar nada.

Comandos (todos aceitam --json para a saída em JSON):
  gancho    nota de 0 a 100 para um ou mais ganchos (o primeiro segundo do Reels ou a primeira linha)
  formulas  as 26 fórmulas de gancho da casa, com a armadilha e a trava de cada uma
  batidas   folha de tempos do roteiro falado (Reels, Shorts, TikTok)
  legenda   prévia do corte antes do "mais" e checagem da legenda
  maquina   guia de texto sem cara de máquina (aponta; não reescreve nem esconde nada)
  perfil    nota do perfil de 0 a 100 a partir das notas 0 a 2 da seção 8 do PARKER
  bombou    o que saiu da curva numa lista de posts (múltiplo sobre a mediana da conta)
  funil     taxa de visita (visitas ao perfil / alcance) e taxa de seguir (seguidores / visitas) por Reel,
            com a mediana da própria página e onde está o vazamento (desde a v1.19)
  pagina    confere nome, bio, fixados e destaques contra o padrão de página de série (PARKER 9.1, v1.19)
  --testar  conferências internas

Entrada de texto: arquivo, "-" (entrada padrão) ou o texto entre aspas. Limite de 200 mil caracteres.
Gravação: só o "bombou" grava, e só com --saida arquivo.md; não sobrescreve sem --sobrescrever, não cria pasta
e recusa a pasta de configuração do Claude (dado de trabalho fica na pasta do projeto).

Origem: a ideia das tarefas e das fórmulas de gancho veio do Instagram Agents (instagram-agent-skill), de
Jake Schincariol, licença MIT, commit d03c56b (13/09/2026). Lido em quarentena e recriado pela casa em
português; nenhum código de lá foi copiado nem rodado. Crédito e aviso de licença na base do PARKER (I16).
"""
import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

LIMITE_ENTRADA = 200_000
PPM_PADRAO = 150          # palavras por minuto da fala em português (ajuste com --ppm)
JANELA_GANCHO_S = 3.0
BATIDA_MAX_S = 4.0
CORTE_LEGENDA = 125       # caracteres antes do "mais" (aproximado; base I3 [PRAT])
LEGENDA_MAX = 2200
HASHTAG_MAX = 5           # base I3: 5 por post e Reels desde 18/12/2025


# ---------------------------------------------------------------- utilidades

def sem_acento(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn').lower()


def ler_texto(valor):
    """Arquivo, '-' ou o próprio texto."""
    if valor == '-':
        t = sys.stdin.read(LIMITE_ENTRADA + 1)
    elif valor and len(valor) < 4096 and os.path.isfile(valor):
        with open(valor, encoding='utf-8') as f:
            t = f.read(LIMITE_ENTRADA + 1)
    else:
        t = valor or ''
    if len(t) > LIMITE_ENTRADA:
        raise SystemExit('Entrada grande demais (mais de 200 mil caracteres). Divida o texto.')
    return t.replace('\r\n', '\n').replace('\r', '\n')


_MILHAR = re.compile(r'(?<=\d)[.,](?=\d{3}(?!\d))')
_PALAVRA = re.compile(r"[\w$%'’-]+")


def palavras(t):
    t = _MILHAR.sub('', t)
    return [p for p in _PALAVRA.findall(t) if p.strip("-'’_")]


def eh_emoji(c):
    o = ord(c)
    return (0x1F300 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or 0x1F000 <= o <= 0x1F2FF or
            o in (0x231A, 0x231B, 0x2328, 0x23CF, 0x24C2, 0x25B6, 0x25C0, 0x2B50, 0x2B55, 0x3030, 0x303D, 0x3297, 0x3299) or
            0x23E9 <= o <= 0x23FA or 0x2B05 <= o <= 0x2B07 or 0x2B1B <= o <= 0x2B1C or 0x2934 <= o <= 0x2935)


TECLA = '0123456789#*'


def emojis_da_linha(l):
    """Posições (início, fim) de cada emoji da linha, por desenho. Tecla de número (1️⃣) conta como emoji."""
    achados, i = [], 0
    while i < len(l):
        if l[i] in TECLA and l[i + 1:i + 3] in ('\ufe0f\u20e3',) or (l[i] in TECLA and l[i + 1:i + 2] == '\u20e3'):
            fim = i + (3 if l[i + 1:i + 2] == '\ufe0f' else 2)
            achados.append((i, fim))
            i = fim
        elif eh_emoji(l[i]):
            ini = i
            i += 1
            while i < len(l) and (l[i] in '\u200d\ufe0f' or 0x1F3FB <= ord(l[i]) <= 0x1F3FF or
                                  (l[i - 1] == '\u200d' and eh_emoji(l[i]))):
                i += 1
            achados.append((ini, i))
        else:
            i += 1
    return achados


def checar_emojis(texto):
    """Regra dos emojis do Matheus (18/12/2026, FLASH 13.14): toda linha começa com um emoji que diz o assunto;
    um segundo só no fim (o tom) ou colado ao primeiro (o número da opção); nunca 3 seguidos, nunca no meio da frase.
    Linha só de hashtags fica de fora."""
    sem, enfileirado, meio, linhas = [], [], [], 0
    for n, l in enumerate(texto.strip().split('\n'), 1):
        l = l.strip()
        if not l or all(p.startswith('#') for p in l.split()):
            continue
        linhas += 1
        em = emojis_da_linha(l)
        if not em or em[0][0] != 0:
            sem.append((n, l[:30]))
        seguidos, fim_ant = 1, None
        for a, b in em:
            seguidos = seguidos + 1 if fim_ant is not None and l[fim_ant:a].strip() == '' else 1
            if seguidos >= 3:
                enfileirado.append(n)
                break
            fim_ant = b
        for a, b in em:
            antes, depois = l[:a].rstrip(), l[b:].lstrip()
            if antes and depois and re.search(r'\w$', antes) and re.match(r'\w', depois) and not emojis_da_linha(antes[-2:]):
                meio.append(n)
                break
    return {'linhas': linhas, 'sem_emoji': sem, 'enfileirado': sorted(set(enfileirado)), 'meio': sorted(set(meio))}


def contar_emojis(t):
    """Conta emoji por desenho: sequência unida por U+200D, seletor U+FE0F e tom de pele contam como um."""
    n, i = 0, 0
    while i < len(t):
        if eh_emoji(t[i]):
            n += 1
            i += 1
            while i < len(t) and (t[i] in '\u200d\ufe0f' or 0x1F3FB <= ord(t[i]) <= 0x1F3FF or
                                  (t[i - 1] == '\u200d' and eh_emoji(t[i]))):
                i += 1
        else:
            i += 1
    return n


def invisiveis(t):
    """Caracteres de formato (Unicode Cf) fora de sequência de emoji. Só aponta; nunca apaga."""
    achados = []
    for i, c in enumerate(t):
        if unicodedata.category(c) == 'Cf':
            if c == '\u200d' and i > 0 and i + 1 < len(t) and (eh_emoji(t[i - 1]) or t[i - 1] == '\ufe0f') and eh_emoji(t[i + 1]):
                continue
            if c == '\ufeff' and i == 0:
                achados.append((i, 'U+FEFF (marca no começo do arquivo)'))
                continue
            achados.append((i, 'U+%04X %s' % (ord(c), unicodedata.name(c, 'sem nome'))))
    return achados


def clamp(v, a=0, b=100):
    return max(a, min(b, v))


# ---------------------------------------------------------------- gancho

NUMEROS_FALADOS = set('''dois duas tres quatro cinco seis sete oito nove dez onze doze treze catorze quatorze quinze
dezesseis dezessete dezoito dezenove vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento
duzentos trezentos quinhentos mil milhao milhoes bilhao bilhoes metade dobro triplo duzia'''.split())
DINHEIRO = set('reais real dolar dolares centavos salario lucro faturamento faturei aluguel prejuizo boleto divida pix'.split())
APOSTA = set('''perdi perdeu perder perda custou custa custaram caro prejuizo erro erros errado errada errei errou
falhou fracassou fracasso desperdicio desperdicei quebrou quebrei faliu demitido demiti multa multado bloqueado
bloquearam banido golpe mentira mentem segredo ninguem nunca pare parei larguei desisti proibido evite pior
armadilha cuidado contra versus vs gratis devia deveria arrependo arrependimento cancelei vergonha medo'''.split())
NEGA_IMPERATIVA = re.compile(r'\bn[ãa]o (fa[çc]a|compre|use|poste|caia|cometa|pague|erre|assine|contrate|publique)\b', re.I)
UNIDADE = r'(?:%|kg|g|km|m|h|min|s|x|mil|mi|k|dias?|semanas?|meses|m[eê]s|anos?|horas?|minutos?|segundos?|reais|pessoas|clientes|seguidores|vendas)'
NUMERO = re.compile(r'(?:R\$\s?\d[\d.,]*|\d+(?:[.,]\d+)?\s?' + UNIDADE + r'?\b)', re.I)
ABERTURAS_FRACAS = [s.split() for s in '''entao|oi|ola|gente|galera|pessoal|fala|e ai|eai|bom dia|boa tarde|boa noite|hoje|
basicamente|sinceramente|olha so|escuta|tipo|bom|bem|enfim|assim|vamos|vem comigo|voce sabia|voces sabiam|ja pensou|
neste video|nesse video|no video de hoje|nesse reels|neste reels|eu queria|eu quero|um dos|uma das|a coisa|existe|
existem|tem gente|isso aqui|esse e|essa e|quando se trata|se voce ja'''.replace('\n', '').split('|')]
IMPERATIVOS = set('''pare para faca use veja salve salva copie copia teste testa evite evita tente tenta leia assista comece
largue troque mande guarde confira nunca nao corra aprenda esqueca cuidado roube rouba pegue pega olhe olha repare
anote calcule'''.split())
VOCE = set('voce voces seu sua seus suas te ti contigo vc'.split())
PRIMEIRA_PESSOA = set('eu meu minha meus minhas nos nosso nossa me mim'.split())
ELIM_ROLAGEM = re.compile(r'^\W*(pare de rolar|para de rolar|n[ãa]o passa|n[ãa]o pule|para tudo|pare tudo)', re.I)
ELIM_PREAMBULO = re.compile(r'\b(neste|nesse|no) (v[íi]deo|reels?) (de hoje )?(eu )?(vou|vamos)\b|^\W*hoje (eu )?vou\b|'
                            r'\bvou (te )?(mostrar|ensinar|contar)\b|\bdeixa eu te (mostrar|contar)\b', re.I)
ELIM_SAUDACAO = re.compile(r'^\W*(oi|ol[áa]|e a[íi]|eai|fala (galera|pessoal|gente)|bom dia|boa tarde|boa noite)\b', re.I)
TRAVA_PROMESSA = re.compile(r'\b(emagre\w{0,6}|perca|perdi|seque|secar|elimine)\s.{0,20}\d+\s?(kg|quilos)|garantid[oa]s?\b|'
                            r'\bcura\b|\bcurou\b|fique rico|renda extra garantida|\b100\s?% (garantido|certo|seguro)', re.I)
TRAVA_ESTATISTICA = re.compile(r'\b\d+(?:[.,]\d+)?\s?(%|por cento)\s+d[aoe]s?\b', re.I)


def _criterios(texto):
    ws = palavras(texto)
    n = len(ws)
    norm = [sem_acento(w.strip("'’-")) for w in ws]
    # tamanho
    if n == 0:
        tamanho = 0
    elif n < 5:
        tamanho = 100 - 20 * (5 - n)
    elif n <= 12:
        tamanho = 100
    else:
        tamanho = 100 - 11 * (n - 12)
    if len(texto.strip()) > 70:
        tamanho -= 12
    tamanho = clamp(tamanho)
    # concreto
    nums = NUMERO.findall(texto)
    proprios = set()
    for i, w in enumerate(ws):
        if i > 0 and len(w) >= 3 and w[0].isupper() and not w.isupper():
            proprios.add(w)
    falados = [w for w in norm if w in NUMEROS_FALADOS]
    dinheiro = [w for w in norm if w in DINHEIRO]
    acertos = len(nums) + len(proprios) + len(falados) + len(dinheiro)
    concreto = 15 if acertos == 0 else min(100, 45 + 30 * acertos)
    # aposta
    marcas = {w for w in norm if w in APOSTA}
    if NEGA_IMPERATIVA.search(texto):
        marcas.add('nao + ordem')
    if re.search(r'R\$\s?\d', texto):
        marcas.add('preço')
    aposta = 20 if not marcas else (70 if len(marcas) == 1 else 100)
    # frente
    penal = 0
    for ab in ABERTURAS_FRACAS:
        if norm[:len(ab)] == ab:
            penal = 30
            break
    carga = None
    for i, (w, wn) in enumerate(zip(ws, norm)):
        if (wn in APOSTA or wn in NUMEROS_FALADOS or wn in DINHEIRO or w[:1].isdigit() or w.startswith('R$')
                or (i > 0 and len(w) >= 3 and w[0].isupper() and not w.isupper())):
            carga = i + 1
            break
    base = 30 if carga is None else (100 if carga <= 4 else 70 if carga <= 7 else 40)
    frente = clamp(base - penal)
    # conversa
    if any(w in VOCE for w in norm):
        conversa = 100
    elif norm and norm[0] in IMPERATIVOS:
        conversa = 90
    elif any(w in PRIMEIRA_PESSOA for w in norm) or 'a gente' in ' '.join(norm):
        conversa = 70
    else:
        conversa = 35
    return {'tamanho': tamanho, 'concreto': concreto, 'aposta': aposta, 'frente': frente, 'conversa': conversa}, n


def nota_gancho(texto):
    texto = texto.strip()
    crit, n = _criterios(texto)
    elim = []
    if ELIM_ROLAGEM.search(texto):
        elim.append('começa pedindo para parar de rolar')
    if ELIM_PREAMBULO.search(texto):
        elim.append('preâmbulo ("neste vídeo eu vou", "vou te mostrar")')
    if ELIM_SAUDACAO.search(texto):
        elim.append('saudação no começo')
    if re.search(r'(?:^|\s)#\w', texto):
        elim.append('hashtag no gancho')
    em_g = emojis_da_linha(texto)
    if em_g and not (len(em_g) == 1 and em_g[0][0] == 0):
        elim.append('emoji no gancho (só um, no começo da linha, vale: regra dos emojis, FLASH 13.14)')
    vals = list(crit.values())
    nota = clamp(round(0.6 * statistics.mean(vals) + 0.4 * min(vals) - 15 * len(elim)))
    if nota >= 70 and min(vals) >= 55 and not elim:
        faixa = 'FORTE'
    elif nota >= 50:
        faixa = 'OK'
    else:
        faixa = 'FRACO'
    travas = []
    if TRAVA_PROMESSA.search(texto):
        travas.append('promessa de resultado: linha vermelha (PARKER 12.3 e 18); em saúde, conselho da profissão e MURDOCK')
    if TRAVA_ESTATISTICA.search(texto):
        travas.append('estatística: só com fonte e data; sem fonte, não sai')
    return {'gancho': texto, 'nota': nota, 'faixa': faixa, 'criterios': crit, 'palavras': n,
            'segundos': round(n / (PPM_PADRAO / 60), 1), 'eliminatorias': elim, 'travas': travas,
            'formula': classificar(texto)}


def cmd_gancho(a):
    linhas = []
    for item in a.texto:
        t = ler_texto(item)
        linhas += [l.strip() for l in t.split('\n') if l.strip() and not l.lstrip().startswith('//')]
    if not linhas:
        raise SystemExit('Nenhum gancho. Passe o texto entre aspas, um arquivo (um gancho por linha) ou "-".')
    res = sorted((nota_gancho(l) for l in linhas), key=lambda r: -r['nota'])
    if a.json:
        return print(json.dumps(res, ensure_ascii=False, indent=2))
    for i, r in enumerate(res, 1):
        c = r['criterios']
        print(f"{i}. {r['nota']:>3} {r['faixa']:<5} | {r['gancho']}")
        print(f"   tamanho {c['tamanho']} · concreto {c['concreto']} · aposta {c['aposta']} · frente {c['frente']} · "
              f"conversa {c['conversa']} · {r['palavras']} palavras (~{r['segundos']} s) · fórmula: {r['formula'] or 'sem fórmula'}")
        for e in r['eliminatorias']:
            print(f'   - eliminatória: {e}')
        for t in r['travas']:
            print(f'   ! trava da casa: {t}')
    print('\nA nota corta gancho ruim; não escolhe o vencedor. Quem decide é o teste (Trial Reels, seção 11.3).')


# ---------------------------------------------------------------- fórmulas

FORMULAS = [
    # (nº, nome, molde, armadilha, trava da casa ou '', regex de classificação)
    (1, 'Quanto custou o erro', '"{valor} foi o que {o erro} me custou"', 'custo sem número', '',
     r'\bcust(ou|aram|a)\b.{0,60}|^.{0,60}\b(me|nos) cust(ou|aram)\b'),
    (2, 'Pare de X, faça Y', '"Pare de {hábito}. Faça {troca}"', 'hábito que ninguém tem', '',
     r'^\W*(pare|para) de\b'),
    (3, 'Ninguém te conta', '"Ninguém te conta que {verdade incômoda}"', '"segredo" que todo mundo já diz', '',
     r'^\W*ningu[ée]m (te |nunca )?(conta|fala|diz|avisa|ensina)\b'),
    (4, 'A troca', '"{Isto} substituiu {coisa cara} por {preço}"', 'exagerar o quanto substituiu', '',
     r'\bsubstitu(i|iu|ir|indo)\b|\btroquei\b.{0,60}\bpor\b'),
    (5, 'O tempo encolheu', '"Levava {muito}, agora leva {pouco}"', 'proporção inacreditável', '',
     r'\blevava\b.{0,60}\bagora\b|\bde \d+ ?(h|horas|dias|min\w{0,4}) (para|pra) \d+'),
    (6, 'O recibo', '"Fiz {X} por {N} dias; os números"', 'não mostrar a tela com os dados', '',
     r'\bfiz\b.{0,60}\bpor \d+ (dias|semanas|meses)\b|\b\d+ dias (fazendo|usando|postando|testando)\b'),
    (7, 'Jeito errado, jeito certo', '"Você faz {X} errado, e não é culpa sua"', 'tirar o "não é culpa sua"', '',
     r'\b(est[áa]|faz|fazendo|faziam?)\b.{0,40}\berrad[oa]s?\b'),
    (8, 'Visto de dentro', '"Trabalhei {N} anos em {lugar}; o que a gente nunca dizia"', 'prometer segredo e entregar folheto',
     'nada de sigilo de empregador nem de cliente', r'\b(trabalhei|passei) \d+ anos\b|\bde dentro\b'),
    (9, 'Pode copiar', '"Copia este {modelo}; levei {tempo} para acertar"', 'o modelo não aparecer na tela', '',
     r'^\W*(copia|copie|rouba|roube|pega|pegue|salva|salve) (esse|este|essa|esta|meu|minha|o meu|a minha)\b'),
    (10, 'Se você..., veja isto', '"Se você {situação}, estes 30 segundos resolvem"', 'situação ampla demais', '',
     r'^\W*se voc[êe]\b'),
    (11, 'Lista com favorita', '"{N} {coisas}; a número {k} é a que ninguém usa"', 'N acima de 7', '',
     r'^\W*(\d+|tr[êe]s|quatro|cinco|seis|sete) (coisas|dicas|erros|jeitos|formas|ferramentas|apps|motivos|passos|sinais|truques)\b'),
    (12, 'A objeção', '"\'{objeção com as palavras do cliente}\'. Tudo bem, então faz assim"', 'inventar a objeção', '',
     r'^\W*["“\'].{3,80}["”\']'),
    (13, 'Antes e depois na tela', 'antes, depois e uma alavanca só', 'três alavancas de uma vez',
     'saúde e estética: regra do conselho da profissão (MURDOCK); números de corpo e de comida, nunca para quem não pode',
     r'\bantes e depois\b|\bantes\b.{0,40}\bdepois\b'),
    (14, 'O chamado', '"{grupo específico}, isto é para você"', 'grupo grande demais', '',
     r'^[^,]{3,40}, (isto|isso|este|esse|esta|essa) [ée] (pra|para) voc[êe]|^\W*(aten[çc][ãa]o|alerta),? '),
    (15, 'Os que deram errado', '"Os primeiros {N} deram errado; o que mudou no {N+1}"', 'parecer sorte', '',
     r'\b(deram|deu) errado\b|\bfracass\w{0,4}\b|\bflop\w{0,4}\b'),
    (16, 'A pergunta literal', '"\'{pergunta do público}\': recebo toda semana"', 'arrumar a pergunta (use a literal)', '',
     r'\?["”\']?\s*(recebo|me perguntam|todo dia|toda semana)|^\W*(me perguntaram|todo mundo me pergunta|sempre me perguntam)'),
    (17, 'Um contra o outro', '"{A} contra {B}: usei os dois por {tempo}"', 'não escolher um', '',
     r'\b(vs\.?|versus|contra)\b|\btestei (os )?dois\b'),
    (18, 'Começa na ação', '"Olha o que isto faz" (no meio da ação)', 'resultado que demora a aparecer', '',
     r'^\W*(olha|olhe|veja|repara|repare) (o que|isso|isto|s[óo])\b'),
    (19, 'O prazo', '"{X} muda em {data}; faça {Y} antes"', 'urgência fabricada', 'prazo só se for real e com data (linha vermelha 12.3)',
     r'\b(muda|acaba|termina|vence|come[çc]a)\b.{0,20}\b(em|no dia|dia|at[ée])\b.{0,20}(\d|janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)'),
    (20, 'Permissão', '"Você não precisa de {o que todos dizem}"', 'tirar o peso e não pôr nada no lugar', '',
     r'^\W*voc[êe] n[ãa]o precisa\b'),
    (21, 'No meio da frase', '"...e foi aí que {virada}"', 'não voltar ao contexto até uns 8 s', '',
     r'^\s*(\.\.\.|…)|^\W*e (foi|a[íi]|ent[ãa]o)\b'),
    (22, 'O ditado ao contrário', '"Dizem que {ditado}. Errado."', 'ditado que ninguém conhece', '',
     r'\b(dizem|todo mundo diz|sempre ouvi|sempre disseram)\b.{0,60}\b(mas|errado|mentira)\b'),
    (23, 'A estatística', '"{N}% de {grupo} {fato}"', 'estatística sem fonte', 'só com fonte e data; sem fonte, não sai',
     r'\b\d+(?:[.,]\d+)? ?(%|por cento)'),
    (24, 'A revelação', '"Este é o novo {objeto}"', 'sem dizer o que muda, vira anúncio', '',
     r'^\W*(esse|este|esta|essa) [ée] (o|a) nov[oa]\b|^\W*conhe[çc]a (o|a)\b'),
    (25, 'O resultado de outra pessoa', '"Uma {cliente} conseguiu {resultado} em {tempo}"', 'sem nome nem prova',
     'só com autorização escrita e prova (SHERAZADE 12); saúde, com o conselho da profissão',
     r'^\W*(uma?|minha|meu|essa|esse) (cliente|alun[oa]|paciente|amig[oa]|seguidor(a)?)\b'),
    (26, 'O superlativo', '"O jeito mais rápido de {X} é {Y}"', 'resposta vaga ("constância")', '',
     r'\b(o|a) (jeito|forma|maneira|caminho) mais (r[áa]pid|f[áa]cil|barat|simples)\w*|\bo melhor (jeito|app|truque)\b'),
]
ORDEM_CLASSIFICACAO = [1, 23, 5, 4, 3, 15, 20, 7, 9, 25, 24, 26, 18, 17, 8, 6, 16, 12, 10, 2, 13, 19, 21, 22, 11, 14]
_RX_FORMULA = {f[0]: re.compile(f[5], re.I) for f in FORMULAS}
_NOME_FORMULA = {f[0]: f[1] for f in FORMULAS}


def classificar(texto):
    t = texto.strip()[:300]
    for n in ORDEM_CLASSIFICACAO:
        if _RX_FORMULA[n].search(t):
            return f'{n} {_NOME_FORMULA[n]}'
    return None


def cmd_formulas(a):
    if a.json:
        return print(json.dumps([{'n': f[0], 'nome': f[1], 'molde': f[2], 'armadilha': f[3], 'trava': f[4]}
                                 for f in FORMULAS], ensure_ascii=False, indent=2))
    for f in FORMULAS:
        trava = f' · trava: {f[4]}' if f[4] else ''
        print(f'{f[0]:>2}. {f[1]}: {f[2]} · armadilha: {f[3]}{trava}')


# ---------------------------------------------------------------- batidas

PALAVRAS_VAZIAS = set('''a o as os um uma uns umas de da do das dos e e em no na nos nas que para pra por com se nao mais mas
como eu voce ele ela isso isto esse essa este esta meu minha seu sua te me ja so foi ser ter tem vai vou ao aos lhe nos
gente ou quando muito tudo todo toda tambem ate aqui ali entao agora pelo pela'''.split())


def _concreto(t):
    if re.search(r'R\$\s?\d|\d', t):
        return True
    ws = palavras(t)
    if any(len(w) >= 3 and w[0].isupper() and not w.isupper() for w in ws[1:]):
        return True
    return any(sem_acento(w) in NUMEROS_FALADOS or sem_acento(w) in DINHEIRO for w in ws)


def montar_batidas(texto, ppm=PPM_PADRAO):
    pps = ppm / 60.0
    blocos = []
    for linha in [l.strip() for l in texto.split('\n') if l.strip()]:
        if len(palavras(linha)) / pps <= BATIDA_MAX_S * 1.5:
            blocos.append(linha)
            continue
        frases = [f.strip() for f in re.findall(r'[^.!?…]+[.!?…]*', linha) if f.strip()]
        atual = ''
        for f in frases:
            junto = (atual + ' ' + f).strip()
            if atual and len(palavras(junto)) / pps > BATIDA_MAX_S:
                blocos.append(atual)
                atual = f
            else:
                atual = junto
        if atual:
            blocos.append(atual)
    batidas, t0 = [], 0.0
    for b in blocos:
        d = len(palavras(b)) / pps
        batidas.append({'texto': b, 'inicio': round(t0, 1), 'duracao': round(d, 1), 'concreto': _concreto(b), 'rotulo': ''})
        t0 += d
    return batidas, round(t0, 1), pps


def cmd_batidas(a):
    texto = ler_texto(a.texto)
    if a.alvo is not None and a.alvo <= 0:
        raise SystemExit('--alvo precisa ser maior que zero (segundos).')
    if a.ppm <= 0:
        raise SystemExit('--ppm precisa ser maior que zero.')
    bs, total, pps = montar_batidas(texto, a.ppm)
    if not bs:
        raise SystemExit('Roteiro vazio.')
    avisos = []
    for i, b in enumerate(bs):
        if i == 0 or b['inicio'] + b['duracao'] <= JANELA_GANCHO_S:
            b['rotulo'] = 'GANCHO'
    bs[-1]['rotulo'] = 'GANCHO/CHAMADA' if len(bs) == 1 else 'CHAMADA'
    meio = total / 2
    for b in bs:
        if not b['rotulo'] and b['inicio'] <= meio < b['inicio'] + b['duracao']:
            b['rotulo'] = 'MEIO'
    b1 = bs[0]
    if b1['duracao'] > JANELA_GANCHO_S:
        avisos.append(f"gancho com {b1['duracao']} s: corte para até {int(JANELA_GANCHO_S * pps)} palavras")
    if not b1['concreto']:
        avisos.append('gancho sem nada concreto (número, valor, nome): diga o fato')
    seguidas = 0
    for i, b in enumerate(bs, 1):
        if b['duracao'] > BATIDA_MAX_S:
            avisos.append(f"batida {i} com {b['duracao']} s: quebre ou troque o quadro no meio")
        seguidas = 0 if b['concreto'] else seguidas + 1
        if seguidas == 3:
            avisos.append(f'batidas {i - 2} a {i} sem nada concreto: ponha um número, um nome ou a tela com o dado')
    ini = {sem_acento(w) for w in palavras(bs[0]['texto']) if len(w) >= 4} - PALAVRAS_VAZIAS
    fim = {sem_acento(w) for w in palavras(bs[-1]['texto']) if len(w) >= 4} - PALAVRAS_VAZIAS
    laco = sorted(ini & fim)[:3]
    alvo = None
    if a.alvo:
        dif = total - a.alvo
        if abs(dif) <= 0.1 * a.alvo:
            alvo = f'no alvo ({total} s para {a.alvo} s)'
        elif dif > 0:
            alvo = f'{total} s para {a.alvo} s: corte umas {int(dif * pps)} palavras'
        else:
            alvo = f'{total} s para {a.alvo} s: acrescente umas {int(-dif * pps)} palavras ou grave mais curto'
    res = {'batidas': bs, 'total_s': total, 'ppm': a.ppm, 'avisos': avisos, 'laco': laco, 'alvo': alvo}
    if a.json:
        return print(json.dumps(res, ensure_ascii=False, indent=2))
    print(f'Folha de tempos ({a.ppm} palavras por minuto; total {total} s)')
    for i, b in enumerate(bs, 1):
        marca = '' if b['concreto'] else ' (sem concreto)'
        print(f"{i:>2}. {b['inicio']:>5.1f} s  {b['duracao']:>4.1f} s  {b['rotulo']:<15} {b['texto']}{marca}")
    print('\nAvisos:' if avisos else '\nSem avisos de tempo.')
    for x in avisos:
        print(f' - {x}')
    print('Laço (palavra do começo que volta no fim): ' + (', '.join(laco) if laco else 'nenhum; o fim não puxa o começo'))
    if alvo:
        print('Alvo: ' + alvo)


# ---------------------------------------------------------------- legenda

HASHTAGS_GENERICAS = set('''viral fyp foryou foryoupage explore explorepage explorar trending instagood love follow like4like
reels reelsinstagram viralreels instadaily paravoce pravoce viralizar viraliza sigaesegue seguidores curtidas curtida
reelsbrasil viralbrasil'''.split())
PEDIDOS = {
    'comentar': r'\bcomente?\b|\bcomenta\b|\bnos coment[áa]rios\b',
    'direct': r'\b(direct|dm|inbox)\b|\bme chama\b|\bchama no\b|\bmanda (uma )?mensagem\b',
    'salvar': r'\bsalv[ae]\b|\bguard[ae] (esse|este|esta|essa)\b',
    'compartilhar': r'\bcompartilh[ae]\b|\bmand[ae] (pra|para) (algu[ée]m|quem|aquel)',
    'seguir': r'\bsig[ao]\b|\bme segue\b|\bsegue (a|o) @',
    'link': r'\blink (na|da) bio\b|\bclique\b|\bclica\b|\btoque no\b|\btoca no\b|\barrast[ae]\b',
    'responder': r'\bme conta\b|\bconta aqui\b|\bqual (voc[êe]|vc)\b|\bvoc[êe] (prefere|faria|j[áa])\b.{0,40}\?',
    'whatsapp': r'\bwhats(app)?\b|\bzap\b',
}
LINK = re.compile(r'https?://\S{1,200}|\bwww\.\S{1,200}|\b[\w-]{1,63}\.(com|com\.br|br|io|net|org|ai|app|me|ly)(/\S{0,200})?\b', re.I)
HASHTAG = re.compile(r'(?:^|(?<=\s))#(\w{1,100})')


SEGUIR = re.compile(r'(?<!\w)(segue|siga|seguir|sigam|me segue)(?!\w)', re.I)  # v1.24: regra do Matheus de 30/12/2026


def checar_legenda(texto, corte=CORTE_LEGENDA, termos=None, publi=False, fixado=False):
    t = texto.strip()
    janela = t[:corte]
    itens = []

    def item(nome, estado, msg):
        itens.append({'item': nome, 'estado': estado, 'msg': msg})

    item('TAMANHO', 'CORRIGIR' if len(t) > LEGENDA_MAX else 'OK',
         f'{len(t)} caracteres (limite {LEGENDA_MAX})')
    primeira = t.split('\n', 1)[0].strip()
    if not primeira or primeira[0] in '#@':
        item('PRIMEIRA LINHA', 'CORRIGIR', 'a primeira linha precisa funcionar sozinha (nada de começar por # ou @)')
    elif len(primeira) > corte:
        item('PRIMEIRA LINHA', 'REVER', f'{len(primeira)} caracteres: passa do corte de ~{corte}; o resto fica atrás do "mais"')
    else:
        item('PRIMEIRA LINHA', 'OK', f'{len(primeira)} caracteres, cabe antes do "mais"')
    item('CONCRETO NA JANELA', 'OK' if _concreto(janela) else 'REVER',
         'tem número, valor ou nome antes do "mais"' if _concreto(janela) else 'nada concreto antes do "mais": diga o fato')
    tags = [m.group(1) for m in HASHTAG.finditer(t)]
    genericas = [x for x in tags if sem_acento(x) in HASHTAGS_GENERICAS]
    if len(tags) > HASHTAG_MAX:
        item('HASHTAGS', 'CORRIGIR', f'{len(tags)} hashtags; o limite é {HASHTAG_MAX} (base I3)')
    elif genericas:
        item('HASHTAGS', 'REVER', 'genéricas não dizem do que o post trata: ' + ' '.join('#' + g for g in genericas))
    else:
        item('HASHTAGS', 'OK', f'{len(tags)} hashtag(s), específicas')
    if HASHTAG.search(janela):
        item('HASHTAG NA JANELA', 'REVER', 'hashtag antes do "mais" gasta a janela; leve para o fim')
    if LINK.search(t):
        item('LINK', 'REVER', 'link na legenda não é clicável no orgânico comum (base I4); use bio, Stories ou Direct')
    tipos = [k for k, rx in PEDIDOS.items() if re.search(rx, t, re.I)]
    if len(tipos) == 1:
        item('UM PEDIDO', 'OK', 'pedido: ' + tipos[0])
    else:
        item('UM PEDIDO', 'REVER', ('nenhum pedido' if not tipos else f'{len(tipos)} pedidos ({", ".join(tipos)})') +
             ': uma chamada só por post (seção 12.1)')
    ce = checar_emojis(t)
    if ce['sem_emoji']:
        mostra = '; '.join(f'linha {n} "{x}"' for n, x in ce['sem_emoji'][:3])
        item('EMOJI POR LINHA', 'REVER', f'{len(ce["sem_emoji"])} de {ce["linhas"]} linha(s) sem emoji no começo ({mostra}): '
             'toda linha começa com o emoji do assunto (regra dos emojis do Matheus, FLASH 13.14)')
    else:
        item('EMOJI POR LINHA', 'OK', f'as {ce["linhas"]} linhas começam com emoji')
    if ce['enfileirado']:
        item('EMOJI ENFILEIRADO', 'REVER', 'linha(s) ' + ', '.join(map(str, ce['enfileirado'])) + ': 3 emojis seguidos; no máximo 2 (o do assunto e o da opção)')
    if ce['meio']:
        item('EMOJI NO MEIO', 'REVER', 'linha(s) ' + ', '.join(map(str, ce['meio'])) + ': emoji no meio da frase; leve para o começo (assunto) ou o fim (tom)')
    inv = invisiveis(t)
    if inv:
        item('INVISÍVEIS', 'REVER', f'{len(inv)} caractere(s) invisível(is) ({inv[0][1]}...): veja de onde o texto veio')
    if termos:
        base = sem_acento(t)
        achou = [x for x in termos if sem_acento(x) in base]
        na_janela = [x for x in achou if sem_acento(x) in sem_acento(janela)]
        estado = 'OK' if len(achou) == len(termos) else ('CORRIGIR' if not achou else 'REVER')
        item('PALAVRAS DE BUSCA', estado, f'{len(achou)} de {len(termos)} no texto, {len(na_janela)} antes do "mais"'
             + ('; faltam: ' + ', '.join(x for x in termos if x not in achou) if len(achou) < len(termos) else ''))
    if publi:
        ok = re.search(r'#publi\b|#publicidade\b|\bpublicidade\b|\bparceria paga\b', sem_acento(janela))
        item('PUBLICIDADE', 'OK' if ok else 'CORRIGIR',
             'identificação visível antes do "mais"' if ok else
             'parceria precisa de "#publi", "#publicidade" ou o rótulo "parceria paga" visível antes do "mais" (base I12)')
    if fixado:
        linhas = [l for l in t.split('\n') if l.strip() and not l.strip().startswith('#')]
        ok = bool(linhas) and bool(SEGUIR.search(linhas[-1]))
        tem = bool(SEGUIR.search(t))
        item('SEGUIR NO FIXADO', 'OK' if ok else ('REVER' if tem else 'CORRIGIR'),
             'a última linha pede para seguir' if ok else
             ('o pedido de seguir existe, mas não fecha o comentário' if tem else
              'todo comentário fixado termina pedindo para seguir: "➕ Segue o perfil para ver o próximo episódio" (seção 12.1)'))
    estados = [i['estado'] for i in itens]
    veredito = 'CORRIGIR' if 'CORRIGIR' in estados else ('REVER' if 'REVER' in estados else 'PRONTA')
    return {'janela': janela, 'veredito': veredito, 'itens': itens, 'hashtags': tags,
            'quebra_na_janela': '\n' in janela}


def cmd_legenda(a):
    texto = ler_texto(a.texto)
    termos = [x.strip() for x in a.palavras.split(',') if x.strip()] if a.palavras else None
    r = checar_legenda(texto, a.corte, termos, a.publi, a.fixado)
    if a.json:
        return print(json.dumps(r, ensure_ascii=False, indent=2))
    print(f'Antes do "mais" (~{a.corte} caracteres; o corte muda com o aparelho, confira na prévia do app):')
    print('  | ' + r['janela'].replace('\n', '\n  | ') + ' ... mais')
    if r['quebra_na_janela']:
        print('  (há quebra de linha antes do corte: no feed a janela pode ser menor)')
    print()
    for i in r['itens']:
        print(f"{i['estado']:<9} {i['item']}: {i['msg']}")
    print(f"\nVeredito: {r['veredito']} (CORRIGIR antes de postar; REVER = decida em voz alta, item por item)")


# ---------------------------------------------------------------- texto com cara de máquina

CLICHES = '''no mundo de hoje|nos dias de hoje|no cenario atual|no mundo atual|no mundo digital|cada vez mais|vamos mergulhar|
mergulhar fundo|mergulho profundo|desvendar|desvende|desvendando|e importante ressaltar|vale ressaltar|vale destacar|
e importante destacar|e fundamental|em resumo|em suma|em sintese|por fim, mas nao menos importante|sem mais delongas|
imagine so|a verdade e que|e o melhor de tudo|o segredo e|chave para o sucesso|jornada|potencializar|potencialize|
alavancar|alavanque|impulsionar|impulsione|otimizar|otimize|eleve o seu|eleve a sua|elevar o seu|transformador|
transformadora|revolucionario|revolucionaria|revolucionar|inovador|inovadora|de ponta|robusto|robusta|abrangente|holistico|
sinergia|ecossistema|desbloqueie|desbloquear|destrave|game changer|virada de chave|verdadeira jornada|tapecaria|
navegar pelo|navegar pela|no fim das contas|nao e segredo que|voce ja se perguntou|ja parou para pensar|
deixa eu te contar|plot twist|siga para mais|segue para mais|marque alguem que|comenta ai embaixo|corra antes que|
experiencia unica|solucao completa|de forma eficiente|de maneira eficaz|e crucial|crucial|essencial para|
fazer a diferenca|sair da zona de conforto|o ceu e o limite|resultados incriveis|incrivel jornada|elevar|
maximizar|descubra como|explore|aproveite ao maximo|nunca foi tao facil'''.replace('\n', '').split('|')
RX_CLICHES = [(c, re.compile(r'(?<!\w)' + re.escape(c).replace(r'\ ', r'\s+') + r'(?!\w)')) for c in CLICHES]
ESTRUTURAS = [
    ('"não é só X, é Y"', r'\bnao e (apenas|so|somente)\b.{1,60}?,\s*e\b', 'diga o Y direto'),
    ('"não se trata de X, mas de Y"', r'\bnao se trata de\b.{1,60}?\b(mas|e sim)\b', 'diga o Y direto'),
    ('"não só... mas também"', r'\bnao (apenas|so|somente)\b.{1,60}?\bmas (tambem)?\b', 'escolha uma das duas'),
    ('pergunta de efeito sozinha na linha', r'(?m)^\s*(o resultado|e o melhor|sabe o que aconteceu|e sabe por que|o motivo)\?\s*$',
     'diga o resultado na mesma frase'),
    ('abertura de resumo', r'(?m)^\s*(em resumo|em suma|em conclusao|resumindo)\b', 'corte; o leitor já leu'),
    ('isca de comentário no fim', r'(concorda|o que voce acha|comenta ai|me conta nos comentarios|deixa nos comentarios)\??\s*$',
     'peça uma coisa concreta ou nada'),
    ('trio de adjetivos', r'\b\w{4,}, \w{4,} e \w{4,}[.!]', 'fique com o mais verdadeiro'),
    ('3+ palavras em maiúsculas seguidas', r'\b[A-ZÀ-Ú]{3,}(\s+[A-ZÀ-Ú]{3,}){2,}\b', 'maiúscula é grito; use uma palavra, se tanto'),
    ('"siga para mais" e parecidos', r'\b(siga|segue) (para|pra) mais\b|\bativa o sininho\b', 'troque pelo próximo passo real'),
]
EMOJIS_DE_MAQUINA = '🚀🔥💡✨🎯💯📈🙌'  # sem ✅ e 👇 desde a v1.20: estão no dicionário do FLASH 13.14


def checar_maquina(texto):
    t = texto.strip()
    base = sem_acento(t)
    marcas = []
    for c, rx in RX_CLICHES:
        for m in rx.finditer(base):
            linha = base.count('\n', 0, m.start()) + 1
            marcas.append({'tipo': 'clichê', 'trecho': c, 'linha': linha, 'dica': 'troque pelo fato ou pelo exemplo'})
    for nome, rx, dica in ESTRUTURAS:
        alvo = t if nome.startswith('3+') else base
        for m in re.finditer(rx, alvo, re.I if not nome.startswith('3+') else 0):
            linha = alvo.count('\n', 0, m.start()) + 1
            marcas.append({'tipo': 'estrutura', 'trecho': nome, 'linha': linha, 'dica': dica})
    # Desde a v1.20 (regra dos emojis do Matheus, 18/12/2026, FLASH 13.14): emoji no começo de cada linha é o padrão
    # da casa, não enfeite. Enfeite é o emoji no meio da frase ou o "de máquina" que não diz assunto nenhum.
    ce = checar_emojis(t)
    for n in ce['meio']:
        marcas.append({'tipo': 'emoji', 'trecho': 'emoji no meio da frase', 'linha': n,
                       'dica': 'leve para o começo da linha (o assunto) ou o fim (o tom)'})
    for n, l in enumerate(t.split('\n'), 1):
        em = emojis_da_linha(l.strip())
        if em and em[0][0] == 0 and l.strip()[em[0][0]:em[0][1]].rstrip('\ufe0f') in EMOJIS_DE_MAQUINA:
            marcas.append({'tipo': 'emoji', 'trecho': l.strip()[:em[0][1]], 'linha': n,
                           'dica': 'emoji de enfeite no começo: troque pelo emoji do assunto da linha (dicionário do FLASH 13.14)'})
            break
    frases = [f for f in re.findall(r'[^.!?\n]+[.!?]*', t) if len(palavras(f)) > 2]
    if len(frases) >= 4:
        tam = [len(palavras(f)) for f in frases]
        cv = statistics.pstdev(tam) / statistics.mean(tam)
        if cv < 0.35:
            marcas.append({'tipo': 'ritmo', 'trecho': f'frases do mesmo tamanho (variação {cv:.2f})', 'linha': 0,
                           'dica': 'misture uma frase curta e uma longa'})
    ws = palavras(t)
    concretos = len(NUMERO.findall(t)) + sum(1 for w in ws[1:] if len(w) >= 3 and w[0].isupper() and not w.isupper())
    if len(ws) >= 25 and concretos == 0:
        marcas.append({'tipo': 'genérico', 'trecho': 'nenhum número nem nome em todo o texto', 'linha': 0,
                       'dica': 'ponha o número, o lugar ou o caso real (ou [CONFERIR])'})
    inv = invisiveis(t)
    por100 = round(len(marcas) * 100 / max(1, len(ws)), 1)
    if not marcas:
        veredito = 'LIMPO'
    elif len(marcas) >= 4 or por100 > 3:
        veredito = 'REESCREVER'
    else:
        veredito = 'REVER'
    return {'veredito': veredito, 'marcas': marcas, 'marcas_por_100_palavras': por100, 'palavras': len(ws),
            'invisiveis': [{'posicao': p, 'caractere': n} for p, n in inv]}


def cmd_maquina(a):
    r = checar_maquina(ler_texto(a.texto))
    if a.json:
        return print(json.dumps(r, ensure_ascii=False, indent=2))
    print(f"Veredito: {r['veredito']} ({len(r['marcas'])} marca(s) em {r['palavras']} palavras)")
    for m in r['marcas']:
        onde = f"linha {m['linha']}: " if m['linha'] else ''
        print(f" - {onde}{m['tipo']} · {m['trecho']} → {m['dica']}")
    if r['invisiveis']:
        print(f"\n{len(r['invisiveis'])} caractere(s) invisível(is), primeiro na posição {r['invisiveis'][0]['posicao']} "
              f"({r['invisiveis'][0]['caractere']}). O kit só aponta: veja de onde o texto veio; texto colado de fora pode "
              'trazer instrução escondida. Não apague marca de origem de texto feito com IA.')
    print('\nGuia de estilo, não detector: serve para o texto ficar específico e com a voz da página. Não esconde que '
          'houve IA; onde a plataforma ou a lei pede o rótulo de IA, ele vai (PARKER 18).')


# ---------------------------------------------------------------- perfil

PESOS_PERFIL = [
    ('tipo', 6, 'Tipo de conta, categoria e contatos'),
    ('nome', 12, 'Campo nome com a palavra que o cliente busca'),
    ('arroba', 6, '@ curto, fácil de ditar, igual nas outras redes'),
    ('foto', 6, 'Foto (rosto ou logo legível no círculo pequeno)'),
    ('bio', 20, 'Bio: o que faz, para quem, por que confiar e o próximo passo'),
    ('link', 8, 'Link e botões apontando para onde a venda fecha'),
    ('destaques', 8, 'Destaques que respondem o que trava a compra'),
    ('fixados', 10, 'Fixados que apresentam, provam e chamam'),
    ('grade', 8, 'Primeira impressão da grade em 5 segundos'),
    ('constancia', 10, 'Postou nos últimos 7 dias e respondeu os comentários'),
    ('stories', 6, 'Stories no ar ou quase todo dia'),
]


def nota_perfil(notas):
    faltam = [k for k, _, _ in PESOS_PERFIL if k not in notas]
    sobram = [k for k in notas if k not in {p[0] for p in PESOS_PERFIL}]
    if faltam or sobram:
        raise ValueError('itens que faltam: ' + (', '.join(faltam) or 'nenhum') + '; itens que não existem: ' +
                         (', '.join(sobram) or 'nenhum') + '. Itens: ' + ' '.join(p[0] for p in PESOS_PERFIL))
    linhas, total = [], 0.0
    for k, peso, desc in PESOS_PERFIL:
        v = notas[k]
        if v not in (0, 1, 2):
            raise ValueError(f'{k}={v}: a nota é 0, 1 ou 2 (seção 8)')
        pts = peso * v / 2
        total += pts
        linhas.append({'item': k, 'descricao': desc, 'nota_0a2': v, 'pontos': pts, 'peso': peso, 'perdidos': peso - pts})
    ordem = [l['item'] for l in sorted(linhas, key=lambda l: (-l['perdidos'], -l['peso'])) if l['perdidos'] > 0]
    return {'nota': round(total), 'itens': linhas, 'refazer_nesta_ordem': ordem}


def cmd_perfil(a):
    notas = {}
    for par in a.notas:
        if '=' not in par:
            raise SystemExit(f'"{par}": use item=nota (ex.: bio=1)')
        k, v = par.split('=', 1)
        try:
            notas[k.strip().lower()] = int(v)
        except ValueError:
            raise SystemExit(f'"{par}": a nota é 0, 1 ou 2')
    try:
        r = nota_perfil(notas)
    except ValueError as e:
        raise SystemExit(str(e))
    if a.json:
        return print(json.dumps(r, ensure_ascii=False, indent=2))
    print(f"Nota do perfil: {r['nota']} de 100 (vitrine da página; conteúdo e números seguem nas notas 0 a 2 da seção 8)")
    for l in r['itens']:
        print(f"  {l['item']:<11} {l['nota_0a2']}/2  {l['pontos']:>4.0f} de {l['peso']:>2}  {l['descricao']}")
    if r['refazer_nesta_ordem']:
        print('Refaça nesta ordem (mais pontos perdidos primeiro): ' + ', '.join(r['refazer_nesta_ordem']))
    print('Depois de refazer, dê a nota de novo e diga o número real, mesmo que não chegue a 100.')

# ---------------------------------------------------------------- funil (desde a v1.19)

REF_SEGUIR_FLICK = 13.5   # % visita -> seguir, média mensal da Flick (jan/2025, 4.078 contas) [SECUNDÁRIA], base I17


def ler_post_funil(txt):
    """'EP1=1578/60/8' -> ('EP1', 1578, 60, 8): alcance, visitas ao perfil, seguidores."""
    if '=' not in txt or txt.count('/') != 2:
        raise ValueError(f'"{txt}": use nome=alcance/visitas/seguidores (ex.: EP1=1578/60/8)')
    nome, nums = txt.split('=', 1)
    try:
        a, v, s = (numero(x) for x in nums.split('/'))
    except (TypeError, ValueError):
        raise ValueError(f'"{txt}": alcance, visitas e seguidores são números')
    if a is None or v is None or s is None or a <= 0 or v < 0 or s < 0:
        raise ValueError(f'"{txt}": alcance maior que zero; visitas e seguidores sem número negativo')
    return nome.strip(), a, v, s


def analisar_funil(posts):
    linhas = []
    for nome, a, v, s in posts:
        linhas.append({'post': nome, 'alcance': a, 'visitas': v, 'seguidores': s,
                       'taxa_visita_pct': round(100 * v / a, 2),
                       'taxa_seguir_pct': round(100 * s / v, 1) if v else None,
                       'seguidores_por_1000': round(1000 * s / a, 2),
                       'avisos': ([] if v <= a else ['mais visitas que alcance: confira o print']) +
                                 ([] if s <= v else ['mais seguidores que visitas: parte seguiu direto no Reel'])})
    tv = [l['taxa_visita_pct'] for l in linhas]
    ts = [l['taxa_seguir_pct'] for l in linhas if l['taxa_seguir_pct'] is not None]
    med_v = statistics.median(tv)
    med_s = statistics.median(ts) if ts else None
    for l in linhas:
        onde = []
        if len(linhas) >= 3:
            if l['taxa_visita_pct'] < med_v:
                onde.append('Reel (gancho, final sem motivo para ver mais)')
            if l['taxa_seguir_pct'] is not None and med_s is not None and l['taxa_seguir_pct'] < med_s:
                onde.append('perfil (bio, capas, fixados, destaques)')
        l['abaixo_da_mediana_em'] = onde
    total_v = sum(l['visitas'] for l in linhas)
    total_s = sum(l['seguidores'] for l in linhas)
    geral = round(100 * total_s / total_v, 1) if total_v else None
    leitura = []
    if len(linhas) < 3:
        leitura.append('menos de 3 posts: sem mediana da página, compare só com a referência grossa')
    if geral is not None and geral < REF_SEGUIR_FLICK:
        leitura.append(f'taxa de seguir {geral}% abaixo de ~{REF_SEGUIR_FLICK}% (média Flick, régua grossa): '
                       'arrume o perfil antes de mexer no vídeo (PARKER 9.1)')
    elif geral is not None:
        leitura.append(f'taxa de seguir {geral}% na média ou acima (~{REF_SEGUIR_FLICK}%): o perfil segura; '
                       'mais seguidores vêm de mais visitas (gancho, final, mais Reels)')
    return {'posts': linhas, 'mediana_visita_pct': med_v, 'mediana_seguir_pct': med_s,
            'taxa_seguir_geral_pct': geral, 'leitura': leitura}


def cmd_funil(a):
    try:
        r = analisar_funil([ler_post_funil(x) for x in a.posts])
    except ValueError as e:
        raise SystemExit(str(e))
    if a.json:
        return print(json.dumps(r, ensure_ascii=False, indent=2))
    print('post        alcance  visitas  seguid.  visita%  seguir%  por 1.000')
    for l in r['posts']:
        ts = '—' if l['taxa_seguir_pct'] is None else f"{l['taxa_seguir_pct']:.1f}"
        print(f"{l['post'][:10]:<10} {l['alcance']:>8.0f} {l['visitas']:>8.0f} {l['seguidores']:>8.0f} "
              f"{l['taxa_visita_pct']:>8.2f} {ts:>8} {l['seguidores_por_1000']:>10.2f}")
        for x in l['avisos'] + ['abaixo da mediana: ' + y for y in l['abaixo_da_mediana_em']]:
            print('   - ' + x)
    print(f"Mediana da página: visita {r['mediana_visita_pct']}%, seguir {r['mediana_seguir_pct']}%")
    for x in r['leitura']:
        print('Leitura: ' + x)
    print('Uma mudança por vez; compare 7 dias contra os 7 anteriores (PARKER 8).')


# ---------------------------------------------------------------- página de série (desde a v1.19)

NOME_MAX = 30   # referência antiga; o app do Matheus aceitou 35 letras em 17/12/2026 (vira AVISO, não FALHA)
BIO_MAX = 150
BIO_DOBRA = 100  # letras que o perfil mostra antes do "mais": no Android do Matheus (17/12/2026) a bio de 140 cortou na ~106ª
LARGURA_LINHA = 44  # letras por linha na tela do celular (no mesmo print couberam 45 e a 46ª quebrou); emoji conta 2
GENEROS_PADRAO = ['terror', 'serie', 'série', 'historia', 'história', 'animado', 'animacao', 'animação', 'suspense',
                  'misterio', 'mistério', 'humor', 'novela', 'curiosidade', 'receita', 'treino']
RE_HORA = re.compile(r'(\b\d{1,2}\s?h\b|\b\d{1,2}:\d{2}\b|todo dia|todos os dias|toda (segunda|terça|terca|quarta|quinta|sexta)|'
                     r'(segunda|terça|terca|quarta|quinta|sexta|sábado|sabado|domingo)s?\b)', re.I)
RE_QUANDO_CONTEXTO = re.compile(r'(sa(i|em)\b|nov[oa]s?\b|epis[oó]dio|\bep\b|\btodo\b|\btoda\b|posta|estreia)', re.I)
RE_INICIO = re.compile(r'(ep\.?\s?0?1\b|epis[oó]dio\s?(1|um)\b|comece|come[cç]a (por|aqui)|parte\s?1\b)', re.I)
RE_COMENTA = re.compile(r'\bcoment(a|e|em)\b', re.I)


def largura_tela(linha):
    """Largura aproximada no celular: emoji e símbolo largo contam 2, seletor de variação não conta."""
    n = 0
    for ch in linha:
        o = ord(ch)
        if o in (0xFE0F, 0x200D):
            continue
        n += 2 if o >= 0x2300 else 1
    return n


def linhas_na_tela(bio):
    """Linhas que a bio ocupa no perfil: cada linha escrita quebra a cada LARGURA_LINHA."""
    return sum(max(1, -(-largura_tela(l) // LARGURA_LINHA)) for l in bio.splitlines() if l.strip())


def checar_pagina(nome, bio, fixados=None, destaques=None, series=None, generos=None):
    itens = []

    def item(n, estado, msg):
        itens.append({'item': n, 'estado': estado, 'msg': msg})

    generos = [g.lower() for g in (generos or GENEROS_PADRAO)]
    n_nome = len(nome)
    if not any(g in sem_acento(nome.lower()) or g in nome.lower() for g in generos):
        item('nome', 'FALHA', 'sem palavra de gênero que alguém buscaria (ex.: "• Terror animado")')
    elif n_nome > NOME_MAX:
        item('nome', 'AVISO', f'{n_nome} letras; o app aceitou 35 em 17/12/2026, mas nome longo pode cortar na busca e na tela: confira')
    else:
        item('nome', 'OK', f'{n_nome} de {NOME_MAX} letras, com palavra de busca')
    n_bio = len(bio)
    linhas = [l for l in bio.splitlines() if l.strip()]
    item('bio_tamanho', 'OK' if n_bio <= BIO_MAX else 'FALHA', f'{n_bio} de {BIO_MAX} letras')
    na_tela = linhas_na_tela(bio)
    cabe = na_tela <= 4 and n_bio <= BIO_DOBRA
    item('bio_linhas', 'OK' if cabe else 'FALHA',
         f'{len(linhas)} linha(s) escritas, {na_tela} na tela, {n_bio} letras; '
         + ('cabe sem o "mais"' if cabe else
            f'o perfil corta com "mais" (cerca de {BIO_DOBRA} letras ou 4 linhas na tela) e esconde o fim da bio'))
    frases = [f for f in re.split(r'[.!?\n]+', bio) if f.strip()]
    quando = any(RE_HORA.search(f) and RE_QUANDO_CONTEXTO.search(f) for f in frases)
    item('bio_quando', 'OK' if quando else 'FALHA',
         'diz quando sai episódio' if quando else 'não diz quando sai episódio (dia ou hora fixa, na mesma frase)')
    item('bio_inicio', 'OK' if RE_INICIO.search(bio) else 'FALHA',
         'aponta por onde começar' if RE_INICIO.search(bio) else 'não diz por onde começar ("Comece pelo EP. 1 fixado")')
    item('bio_sem_voto', 'FALHA' if RE_COMENTA.search(bio) else 'OK',
         'pede comentário na bio: o voto mora no vídeo' if RE_COMENTA.search(bio) else 'sem pedido de comentário')
    if fixados is not None:
        fx = [f.strip() for f in fixados if f.strip()]
        tem_porta = any(re.search(r'comece|trailer|come[cç]a', f, re.I) for f in fx)
        estado = 'OK' if len(fx) == 3 and tem_porta else 'FALHA'
        item('fixados', estado, f'{len(fx)} de 3' + ('' if tem_porta else '; falta o "Comece aqui"'))
    if destaques is not None:
        ds = [d.strip() for d in destaques if d.strip()]
        faltam = [s for s in (series or []) if not any(sem_acento(s.lower()) in sem_acento(d.lower()) for d in ds)]
        porta = any(re.search(r'comece|come[cç]a', d, re.I) for d in ds)
        longos = [d for d in ds if len(d) > 16]
        msg = []
        if not porta:
            msg.append('falta "Comece aqui"')
        if faltam:
            msg.append('falta destaque da série: ' + ', '.join(faltam))
        if longos:
            msg.append('nome com mais de 16 letras: ' + ', '.join(longos))
        item('destaques', 'FALHA' if msg else 'OK', '; '.join(msg) or f'{len(ds)} destaques, um por série')
    falhas = sum(1 for i in itens if i['estado'] == 'FALHA')
    return {'itens': itens, 'falhas': falhas}


def cmd_pagina(a):
    r = checar_pagina(a.nome, ler_texto(a.bio), a.fixados.split(',') if a.fixados else None,
                      a.destaques.split(',') if a.destaques else None,
                      [s.strip() for s in a.series.split(',')] if a.series else None,
                      [g.strip() for g in a.generos.split(',')] if a.generos else None)
    if a.json:
        return print(json.dumps(r, ensure_ascii=False, indent=2))
    for i in r['itens']:
        print(f"{i['estado']:<6}{i['item']:<14}{i['msg']}")
    print(f"{r['falhas']} falha(s). Padrão: PARKER 9.1 (página de série).")



# ---------------------------------------------------------------- bombou

_SUFIXO = {'k': 1e3, 'mil': 1e3, 'm': 1e6, 'mi': 1e6, 'mm': 1e6, 'milhao': 1e6, 'milhoes': 1e6, 'b': 1e9, 'bi': 1e9}


def numero(txt):
    """'1,2 mi', '1.2M', '48k', '48 mil', '12.345', '12,5' -> float; vazio -> None."""
    if txt is None:
        return None
    s = sem_acento(str(txt)).strip().replace(' ', '')
    if not s:
        return None
    m = re.fullmatch(r'([\d.,]+)(k|mil|mm|mi|m|milhao|milhoes|bi|b)?', s)
    if not m:
        raise ValueError(f'número que não entendi: "{txt}"')
    corpo, suf = m.group(1), m.group(2)
    if suf:
        corpo = corpo.replace(',', '.')
        if corpo.count('.') > 1:
            raise ValueError(f'número que não entendi: "{txt}"')
        return float(corpo) * _SUFIXO[suf]
    if re.fullmatch(r'\d{1,3}([.,]\d{3})+', corpo):
        return float(re.sub(r'[.,]', '', corpo))
    return float(corpo.replace(',', '.'))


COLUNAS = {
    'conta': ['conta', 'perfil', 'account', '@'],
    'seguidores': ['seguidores', 'followers'],
    'mediana': ['mediana', 'median', 'base'],
    'views': ['views', 'visualizacoes', 'visualizações', 'plays', 'reproducoes'],
    'gancho': ['gancho', 'hook', 'primeira linha'],
    'alcance': ['alcance', 'reach'],
    'envios': ['envios', 'compartilhamentos', 'shares'],
    'salvamentos': ['salvamentos', 'saves', 'salvos'],
}


def ler_tabela(texto):
    linhas = [l for l in texto.split('\n') if l.strip() and not l.lstrip().startswith('#')]
    if not linhas:
        return []
    sep = '\t' if '\t' in linhas[0] else (';' if ';' in linhas[0] else ',')
    cab = [sem_acento(c.strip()) for c in linhas[0].split(sep)]
    idx = {}
    for chave, nomes in COLUNAS.items():
        for i, c in enumerate(cab):
            if c in [sem_acento(n) for n in nomes]:
                idx[chave] = i
                break
    if 'views' not in idx or 'gancho' not in idx:
        raise ValueError('a primeira linha precisa dos nomes das colunas, com pelo menos "views" e "gancho" '
                         '(e de preferência "conta" e "mediana"; sem mediana, "seguidores")')
    linhas_out = []
    for n, l in enumerate(linhas[1:], 2):
        cel = [c.strip() for c in l.split(sep)]
        if sep == ',' and len(cel) > len(cab):  # vírgula dentro do gancho: junta o excesso na coluna do gancho
            extra = len(cel) - len(cab)
            g = idx['gancho']
            cel = cel[:g] + [', '.join(cel[g:g + extra + 1])] + cel[g + extra + 1:]
        cel += [''] * (len(cab) - len(cel))
        reg = {k: cel[i] for k, i in idx.items()}
        reg['linha'] = n
        linhas_out.append(reg)
    return linhas_out


def analisar_bombou(texto):
    regs = ler_tabela(texto)
    out, bases = [], set()
    for r in regs:
        views = numero(r.get('views'))
        gancho = (r.get('gancho') or '').strip()[:300]
        if not views or not gancho:
            continue
        med, seg = numero(r.get('mediana')), numero(r.get('seguidores'))
        if med:
            base, tipo = med, 'mediana'
        elif seg:
            base, tipo = seg, 'seguidores'
        else:
            base, tipo = None, None
        if tipo:
            bases.add(tipo)
        mult = round(views / base, 2) if base else None
        alcance, envios = numero(r.get('alcance')), numero(r.get('envios'))
        g = nota_gancho(gancho)
        out.append({'linha': r['linha'], 'conta': r.get('conta', ''), 'views': views, 'base': base, 'base_tipo': tipo,
                    'multiplo': mult, 'sinal': None if mult is None else ('fora da curva' if mult >= 3 else
                                                                         ('acima' if mult >= 1.5 else 'dia normal')),
                    'envios_por_alcance': round(envios / alcance, 4) if alcance and envios is not None else None,
                    'gancho': gancho, 'formula': g['formula'], 'nota_gancho': g['nota'], 'palavras': g['palavras']})
    out.sort(key=lambda x: -(x['multiplo'] or 0))
    n = len(out)
    contas = {x['conta'] for x in out if x['conta']}
    avisos = []
    if 'mediana' in bases and 'seguidores' in bases:
        avisos.append('a base mistura mediana de umas contas com seguidores de outras: o múltiplo não é comparável')
    if bases == {'seguidores'}:
        avisos.append('base por seguidores: use a mediana das últimas 12 visualizações da conta quando puder')
    if n < 6:
        avisos.append('menos de 6 posts: topo e fundo se misturam; anote mais antes de concluir')
    if n >= 40 and len(contas) >= 6:
        amostra = 'sustenta conclusão'
    elif n < 12:
        amostra = 'não sustenta conclusão'
    else:
        amostra = 'indício; anote mais'
    terco = max(1, n // 3)
    topo, fundo = out[:terco], out[-terco:] if n else []
    cont = {}
    for x in topo:
        cont[x['formula'] or 'sem fórmula'] = cont.get(x['formula'] or 'sem fórmula', 0) + 1
    med = lambda v: round(statistics.median(v), 1) if v else None
    return {'posts': out, 'n': n, 'contas': len(contas), 'amostra': amostra, 'avisos': avisos,
            'formulas_no_topo': sorted(cont.items(), key=lambda kv: -kv[1]),
            'nota_gancho_topo': med([x['nota_gancho'] for x in topo]), 'nota_gancho_fundo': med([x['nota_gancho'] for x in fundo]),
            'palavras_topo': med([x['palavras'] for x in topo]), 'palavras_fundo': med([x['palavras'] for x in fundo]),
            'sem_formula': sum(1 for x in out if not x['formula'])}


def _md(r):
    l = ['# O que bombou', '', f"{r['n']} post(s) de {r['contas']} conta(s); amostra: {r['amostra']}.", '']
    for a in r['avisos']:
        l.append(f'- Aviso: {a}')
    l += ['', '## Fórmulas no terço de cima', '']
    l += [f'- {f}: {c}' for f, c in r['formulas_no_topo']]
    l += ['', f"Nota do gancho (mediana): topo {r['nota_gancho_topo']}, fundo {r['nota_gancho_fundo']}. "
          f"Palavras do gancho (mediana): topo {r['palavras_topo']}, fundo {r['palavras_fundo']}.", '', '## Posts', '']
    for x in r['posts']:
        mult = f"{x['multiplo']}x" if x['multiplo'] is not None else 'sem base'
        env = f" · envios/alcance {x['envios_por_alcance']:.2%}" if x['envios_por_alcance'] is not None else ''
        l.append(f"- {mult} · {x['conta'] or 'conta?'} · {x['formula'] or 'sem fórmula'} · gancho {x['nota_gancho']}{env}: "
                 f"\"{x['gancho']}\"")
    l += ['', 'Copiar a fórmula, nunca o vídeo nem o roteiro. A versão é a nossa, com a nossa história e o nosso número.', '']
    return '\n'.join(l)


def gravar_seguro(caminho, conteudo, sobrescrever):
    p = os.path.abspath(os.path.expanduser(caminho))
    partes = p.split(os.sep)
    if '.claude' in partes:
        raise SystemExit('Recusado: a pasta de configuração do Claude não guarda dado de trabalho. Grave na pasta do projeto.')
    if not p.lower().endswith('.md'):
        raise SystemExit('Recusado: o arquivo de saída precisa terminar em .md.')
    if not os.path.isdir(os.path.dirname(p)):
        raise SystemExit(f'Recusado: a pasta {os.path.dirname(p)} não existe (o kit não cria pasta).')
    if os.path.exists(p) and not sobrescrever:
        raise SystemExit(f'Recusado: {p} já existe. Use outro nome ou --sobrescrever, se for mesmo para trocar.')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(conteudo)
    return p


def cmd_bombou(a):
    try:
        r = analisar_bombou(ler_texto(a.arquivo))
    except ValueError as e:
        raise SystemExit(str(e))
    if not r['n']:
        raise SystemExit('Nenhuma linha com views e gancho.')
    if a.saida:
        p = gravar_seguro(a.saida, _md(r), a.sobrescrever)
        print(f'Gravado: {p}')
    if a.json:
        return print(json.dumps(r, ensure_ascii=False, indent=2))
    print(_md(r))


# ---------------------------------------------------------------- conferências

def testar():
    falhas, total = [], 0

    def ok(cond, nome):
        nonlocal total
        total += 1
        if not cond:
            falhas.append(nome)

    # números abreviados (o erro do original: "1.2M" virava 12)
    ok(numero('1.2M') == 1.2e6, 'numero 1.2M')
    ok(numero('1,2 mi') == 1.2e6, 'numero 1,2 mi')
    ok(numero('48k') == 48e3, 'numero 48k')
    ok(numero('48 mil') == 48e3, 'numero 48 mil')
    ok(numero('3,5 mil') == 3500, 'numero 3,5 mil')
    ok(numero('12.345') == 12345, 'numero 12.345')
    ok(numero('12,5') == 12.5, 'numero 12,5')
    ok(numero('') is None, 'numero vazio')
    try:
        numero('abc')
        ok(False, 'numero inválido recusa')
    except ValueError:
        ok(True, 'numero inválido recusa')
    # gancho
    fraco = nota_gancho('Oi gente, hoje eu vou mostrar umas dicas legais')
    forte = nota_gancho('Esse erro me custou R$ 3.200 no primeiro mês da loja')
    ok(fraco['faixa'] == 'FRACO', 'gancho com saudação e preâmbulo é FRACO')
    ok(len(fraco['eliminatorias']) >= 2, 'gancho fraco tem 2 eliminatórias')
    ok(forte['nota'] >= 70 and forte['faixa'] == 'FORTE', 'gancho com valor e perda é FORTE')
    ok(forte['nota'] > fraco['nota'] + 30, 'forte bem acima do fraco')
    voce = nota_gancho('Você está guardando a nota fiscal errada')
    ok(voce['criterios']['frente'] >= 70, '"Você" não cai como abertura fraca (erro do original com "yo")')
    ok(nota_gancho('Some com a dor nas costas')['criterios']['frente'] > 0, '"Some" não cai como "so"')
    ok(nota_gancho('Para tudo: olha isso 🔥')['faixa'] == 'FRACO', 'emoji e "para tudo" derrubam')
    ok('promessa' in ' '.join(nota_gancho('Perdi 12 kg em 30 dias com esse chá')['travas']), 'trava de promessa de saúde')
    ok(nota_gancho('73% dos psicólogos não cobram a falta')['travas'], 'trava de estatística sem fonte')
    ok(nota_gancho('Visitei a Shopee em Osasco')['criterios']['concreto'] >= 75, 'nome próprio conta como concreto')
    # fórmulas
    ok(len(FORMULAS) == 26 and sorted(ORDEM_CLASSIFICACAO) == list(range(1, 27)), '26 fórmulas e ordem completa')
    ok(classificar('Pare de postar todo dia. Poste 3 vezes') == '2 Pare de X, faça Y', 'classifica fórmula 2')
    ok((classificar('Ninguém te conta que o frete come a margem') or '').startswith('3 '), 'classifica fórmula 3')
    ok((classificar('Se você vende pelo Direct, assista') or '').startswith('10 '), 'classifica fórmula 10')
    ok((classificar('5 erros que travam a sua loja') or '').startswith('11 '), 'classifica fórmula 11')
    ok(classificar('Bom dia') is None, 'sem fórmula')
    # batidas
    bs, total_s, pps = montar_batidas('Esse erro me custou R$ 3.200.\nEu vendia sem margem nenhuma e achava que ia bem. '
                                      'Todo mês sobrava menos. Até que fiz a conta.\nHoje a margem é de 40%.\n'
                                      'Faz a conta antes que o erro te custe também.')
    ok(len(bs) >= 4 and total_s > 0, 'batidas montadas')
    ok(all(b['duracao'] <= BATIDA_MAX_S * 1.5 for b in bs), 'linha longa foi quebrada')
    # legenda
    leg = checar_legenda('#viral #fyp #explore #reels #amor #loja #promo\nCompre agora')
    ok(leg['veredito'] == 'CORRIGIR', 'legenda com 7 hashtags e # no começo é CORRIGIR')
    boa = checar_legenda('💸 Perdi R$ 3.200 vendendo sem margem. A conta que resolveu está no carrossel.\n\n'
                         '🗂️ Organizador de gaveta impresso em 3D, feito em Atibaia.\n\n📌 Salve para fazer a sua conta.\n\n'
                         '#organizacao #impressao3d', termos=['organizador de gaveta'])
    ok(boa['veredito'] == 'PRONTA', 'legenda boa é PRONTA')
    ok(checar_legenda('Olha que lindo. Comente EU QUERO e salve e me chama no direct')['veredito'] != 'PRONTA', 'vários pedidos')
    ok([x['item'] for x in checar_legenda('#nutrição #saúde texto')['itens']].count('PRIMEIRA LINHA') == 1, 'hashtag acentuada')
    ok(checar_legenda('#nutrição #saúde\ntexto')['hashtags'] == ['nutrição', 'saúde'], 'hashtag com acento inteira')
    pub = checar_legenda('Testei o pote da marca X por 30 dias e mostro tudo aqui.\n#publi', publi=True)
    ok([i for i in pub['itens'] if i['item'] == 'PUBLICIDADE'][0]['estado'] == 'OK', 'publi na janela')
    pub2 = checar_legenda('Testei o pote da marca X por 30 dias e mostro tudo aqui, com fotos, medidas, preço e o que '
                          'achei de cada tampa depois de um mês inteiro de uso na cozinha.\n#publi', publi=True)
    ok([i for i in pub2['itens'] if i['item'] == 'PUBLICIDADE'][0]['estado'] == 'CORRIGIR', 'publi depois do mais')
    # regra dos emojis (v1.20, FLASH 13.14): toda linha começa com o emoji do assunto
    ep2 = ('🎬 Festa do Pijama · EP. 2: Não Solta a Mão\n👻 Terror interativo: VOCÊ decide\n\n'
           '✅ Vocês escolheram: ajudar a Lari\n🤝 As 4 amigas saíram do forte de mãos dadas\n'
           '🔦 Na volta... tinha uma lanterna a mais 😱\n\n🗳️ Comenta o número:\n1️⃣ ✋ Puxa a Duda\n2️⃣ 🧡 Traz a Mel junto\n\n'
           '⏰ Voto até hoje, 23h\n📺 EP. 3 amanhã, 8h\n🔔 Segue pra não perder\n\n📖 É ficção\n'
           '#terror #historiadeterror #festadopijama #suspense #vocedecide')
    le = checar_legenda(ep2)
    ok([i for i in le['itens'] if i['item'] == 'EMOJI POR LINHA'][0]['estado'] == 'OK', 'EP.2 real: toda linha com emoji (⏰ e 1️⃣ contam)')
    ok(le['veredito'] == 'PRONTA', 'EP.2 real é PRONTA')
    ok(checar_emojis('Voto até hoje\n⏰ 23h')['sem_emoji'] == [(1, 'Voto até hoje')], 'linha sem emoji apontada')
    ok(checar_emojis('🔥🔥🔥 promo')['enfileirado'] == [1], '3 seguidos apontados')
    ok(checar_emojis('1️⃣ ✋ Puxa a Duda')['enfileirado'] == [], 'número da opção + emoji não é enfileirado')
    ok(checar_emojis('📣 Olha isso 🔥 agora')['meio'] == [1], 'emoji no meio da frase apontado')
    ok(checar_emojis('#terror #suspense')['linhas'] == 0, 'linha de hashtags fica de fora')
    ok(not [m for m in checar_maquina(ep2)['marcas'] if m['tipo'] == 'emoji'], 'emoji do assunto não é marca de máquina')
    ok(nota_gancho('🎬 Sua irmã sumiu há 6 anos. Hoje a foto dela piscou.')['eliminatorias'] == [], 'um emoji no começo do gancho vale')
    # comentário fixado pede para seguir (v1.24)
    fx = lambda x: [i['estado'] for i in checar_legenda(x, fixado=True)['itens'] if i['item'] == 'SEGUIR NO FIXADO'][0]
    ok(fx('🗳️ Voto até hoje, 23h\n➕ Segue o perfil para ver o próximo episódio') == 'OK', 'fixado que termina em seguir passa')
    ok(fx('🗳️ Voto até hoje, 23h') == 'CORRIGIR', 'fixado sem seguir é CORRIGIR')
    ok(fx('➕ Segue o perfil\n🗳️ Voto até hoje, 23h') == 'REVER', 'seguir fora do fim é REVER')
    ok(not [i for i in checar_legenda(ep2)['itens'] if i['item'] == 'SEGUIR NO FIXADO'], 'legenda comum não cobra o fixado')
    # emoji composto conta 1 e não é invisível
    ok(contar_emojis('👩\u200d💻') == 1, 'emoji composto conta 1')
    ok(invisiveis('oi 👩\u200d💻') == [], 'junção de emoji não é invisível')
    ok(len(invisiveis('oi\u200btudo')) == 1, 'espaço de largura zero é apontado')
    # máquina
    maq = checar_maquina('No mundo de hoje, é importante ressaltar que a sua jornada é transformadora. '
                         'Não é apenas um produto, é uma experiência única. O resultado?\nConcorda?')
    ok(maq['veredito'] == 'REESCREVER', 'texto de máquina pede REESCREVER')
    ok(checar_maquina('Vendi 41 organizadores em outubro, 12 a mais que em setembro. A tampa nova resolveu.')['veredito'] == 'LIMPO',
       'texto específico é LIMPO')
    ok(checar_maquina('texto\u200bcom invisível')['invisiveis'], 'máquina aponta invisível')
    # perfil
    pf = nota_perfil({k: 2 for k, _, _ in PESOS_PERFIL})
    ok(pf['nota'] == 100 and sum(p[1] for p in PESOS_PERFIL) == 100, 'perfil 100 e pesos somam 100')
    pz = nota_perfil(dict({k: 2 for k, _, _ in PESOS_PERFIL}, bio=0, fixados=1))
    ok(pz['nota'] == 75 and pz['refazer_nesta_ordem'][0] == 'bio', 'perfil ordem dos pontos perdidos')
    try:
        nota_perfil({'bio': 2})
        ok(False, 'perfil incompleto recusa')
    except ValueError:
        ok(True, 'perfil incompleto recusa')
    # bombou
    tab = ('conta\tseguidores\tmediana\tviews\tgancho\n'
           '@loja_a\t12 mil\t4 mil\t1,2 mi\tEsse erro me custou R$ 3.200\n'
           '@loja_a\t12 mil\t4 mil\t3,9 mil\tDicas de organização\n'
           '@loja_b\t30k\t10k\t48k\tPare de comprar pote. Faça isso\n'
           '@loja_b\t30k\t10k\t9k\tOi gente tudo bem\n'
           '@loja_c\t5 mil\t2 mil\t2,1 mil\t5 erros que travam a sua loja\n'
           '@loja_c\t5 mil\t2 mil\t1.500\tBom dia\n')
    rb = analisar_bombou(tab)
    ok(rb['n'] == 6 and rb['posts'][0]['multiplo'] == 300.0, 'bombou: 1,2 mi sobre 4 mil = 300x')
    ok(rb['posts'][0]['sinal'] == 'fora da curva', 'bombou: sinal fora da curva')
    ok(rb['amostra'] == 'não sustenta conclusão', 'bombou: amostra pequena dita')
    ok(analisar_bombou('conta,views,gancho\n@x,10k,Pare de rolar, sério, olha isso\n')['posts'][0]['gancho'].count(',') == 2,
       'bombou: vírgula no gancho em CSV')
    # gravação segura
    import tempfile
    d = tempfile.mkdtemp()
    alvo = os.path.join(d, 'saida.md')
    gravar_seguro(alvo, 'a', False)
    for ruim, nome in ((alvo, 'não sobrescreve'), (os.path.join(d, 'x.txt'), 'só .md'),
                       (os.path.join(d, 'nao', 'x.md'), 'não cria pasta'), (os.path.join(d, '.claude', 'x.md'), 'recusa .claude')):
        try:
            gravar_seguro(ruim, 'b', False)
            ok(False, nome)
        except SystemExit:
            ok(True, nome)
    gravar_seguro(alvo, 'c', True)
    ok(open(alvo, encoding='utf-8').read() == 'c', 'sobrescreve só com a opção')
    os.remove(alvo)
    os.rmdir(d)
    # funil (v1.19)
    rf = analisar_funil([('EP1', 1578, 60, 8), ('EP2', 117, 2, 0), ('EP3', 900, 30, 2)])
    ok(rf['posts'][0]['taxa_visita_pct'] == 3.8 and rf['posts'][0]['taxa_seguir_pct'] == 13.3, 'funil: taxas do EP1')
    ok(rf['posts'][0]['seguidores_por_1000'] == 5.07, 'funil: 8 em 1.578 = 5,07 por 1.000')
    ok(any('abaixo' in x for x in rf['leitura']), 'funil: geral abaixo da referência dito')
    rm = analisar_funil([('A', 1000, 40, 6), ('B', 1000, 20, 3), ('C', 1000, 50, 2)])
    onde_c = ' '.join(rm['posts'][2]['abaixo_da_mediana_em'])
    ok('perfil' in onde_c and 'Reel' not in onde_c, 'funil: vazamento no perfil apontado (C)')
    ok('Reel' in ' '.join(rm['posts'][1]['abaixo_da_mediana_em']), 'funil: vazamento no Reel apontado (B)')
    ok('seguiu direto' in ' '.join(analisar_funil([('X', 100, 1, 3)])['posts'][0]['avisos']), 'funil: seguir direto no Reel')
    try:
        ler_post_funil('EP1=1578/60')
        ok(False, 'funil: formato errado recusa')
    except ValueError:
        ok(True, 'funil: formato errado recusa')
    # página de série (v1.19)
    boa = checar_pagina('Regras das 3h • Terror animado',
                        '🗳️ Você decide o que acontece\n⏰ Episódios às 8h, 18h e 20h\n👇 Comece pelo EP. 1 fixado',
                        ['Comece aqui', 'Skinwalker EP1', 'Festa EP1'], ['Comece aqui', 'Skinwalker', 'Festa do Pijama'],
                        ['Skinwalker', 'Festa do Pijama'])
    ok(boa['falhas'] == 0, 'pagina: o padrão do @regrasdas3h passa')
    sem3h = checar_pagina('Contos de Terror • Você Decide',
                          '🩸 Terror animado em que VOCÊ decide\n⏰ Episódios às 8h, 18h e 20h\n👇 Comece pelos fixados',
                          ['Comece aqui', 'Ainda não acabou', 'Aconteceu com você'],
                          ['Comece aqui', 'Skinwalker', 'Festa do Pijama', 'Depois do Flash', 'Votações'],
                          ['Skinwalker', 'Festa do Pijama', 'Depois do Flash'])
    ok(sem3h['falhas'] == 0, 'pagina: nome e bio sem as 3h (17/12/2026 22h49) passam')
    velha = checar_pagina('Regras das 3h', 'Histórias de terror às 3h. Uma regra por vídeo. Você decide o que acontece. '
                          'Comenta 1, 2 ou 3.', [], [], ['Skinwalker'])
    nomes_falha = {i['item'] for i in velha['itens'] if i['estado'] == 'FALHA'}
    ok({'nome', 'bio_quando', 'bio_inicio', 'bio_sem_voto', 'fixados', 'destaques'} <= nomes_falha,
       'pagina: a bio antiga falha onde deve (\"às 3h\" é o mundo da história, não o horário do episódio)')
    ok(checar_pagina('x' * 31 + ' terror', 'b')['itens'][0]['estado'] == 'AVISO', 'pagina: nome acima de 30 é aviso')
    ok(checar_pagina('x' * 31, 'b')['itens'][0]['estado'] == 'FALHA', 'pagina: nome sem gênero falha')
    cortou = checar_pagina('Regras das 3h • Animações de Terror',
                           'Séries de terror animadas. Você escolhe o que acontece.\n'
                           'As histórias acontecem às 3h. Episódios às 8h, 18h e 20h.\n👇 Comece pelo EP. 1 fixado')
    ok([i for i in cortou['itens'] if i['item'] == 'bio_linhas'][0]['estado'] == 'FALHA',
       'pagina: a bio de 140 letras que cortou no print de 17/12/2026 falha')
    ok(linhas_na_tela('Séries de terror animadas. Você escolhe o que acontece.') == 2, 'pagina: linha de 55 letras quebra em 2')
    # entrada grande
    try:
        ler_texto('x' * (LIMITE_ENTRADA + 1))
        ok(False, 'recusa entrada grande')
    except SystemExit:
        ok(True, 'recusa entrada grande')
    for f in falhas:
        print('FALHOU:', f)
    print(f'{total} conferências, {len(falhas)} falha(s)')
    return 1 if falhas else 0


# ---------------------------------------------------------------- linha de comando

def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv[:1] == ['--testar']:
        return testar()
    p = argparse.ArgumentParser(prog='kit_instagram.py', description='Kit de Instagram do PARKER (sem rede).')
    sub = p.add_subparsers(dest='cmd', required=True)
    g = sub.add_parser('gancho', help='nota de 0 a 100 para ganchos')
    g.add_argument('texto', nargs='+', help='gancho entre aspas, arquivo (um por linha) ou -')
    sub.add_parser('formulas', help='as 26 fórmulas de gancho')
    b = sub.add_parser('batidas', help='folha de tempos do roteiro')
    b.add_argument('texto', help='roteiro (arquivo, - ou texto)')
    b.add_argument('--ppm', type=float, default=PPM_PADRAO, help='palavras por minuto (padrão 150)')
    b.add_argument('--alvo', type=float, help='duração desejada em segundos')
    l = sub.add_parser('legenda', help='corte e checagem da legenda')
    l.add_argument('texto', help='legenda (arquivo, - ou texto)')
    l.add_argument('--corte', type=int, default=CORTE_LEGENDA, help='caracteres antes do "mais" (padrão 125)')
    l.add_argument('--palavras', help='palavras de busca separadas por vírgula')
    l.add_argument('--publi', action='store_true', help='é parceria paga ou publicidade')
    l.add_argument('--fixado', action='store_true', help='é comentário fixado: cobra o pedido de seguir na última linha (v1.24)')
    m = sub.add_parser('maquina', help='guia de texto sem cara de máquina')
    m.add_argument('texto', help='texto (arquivo, - ou texto)')
    pf = sub.add_parser('perfil', help='nota do perfil de 0 a 100')
    pf.add_argument('notas', nargs='+', help='item=nota (0, 1 ou 2): ' + ' '.join(x[0] for x in PESOS_PERFIL))
    fu = sub.add_parser('funil', help='taxa de visita e taxa de seguir por Reel (desde a v1.19)')
    fu.add_argument('posts', nargs='+', help='nome=alcance/visitas/seguidores, ex.: EP1=1578/60/8')
    pg = sub.add_parser('pagina', help='confere a página contra o padrão de página de série (desde a v1.19)')
    pg.add_argument('--nome', required=True, help='campo nome do perfil')
    pg.add_argument('--bio', required=True, help='bio (arquivo, - ou texto)')
    pg.add_argument('--fixados', help='os posts fixados, separados por vírgula')
    pg.add_argument('--destaques', help='nomes dos destaques, separados por vírgula')
    pg.add_argument('--series', help='séries ativas da página, separadas por vírgula')
    pg.add_argument('--generos', help='palavras de gênero aceitas no nome (padrão: terror, série, história...)')
    bo = sub.add_parser('bombou', help='o que saiu da curva numa lista de posts')
    bo.add_argument('arquivo', help='CSV ou TSV com cabeçalho (conta, seguidores, mediana, views, gancho...) ou -')
    bo.add_argument('--saida', help='grava o relatório em arquivo .md (na pasta do projeto)')
    bo.add_argument('--sobrescrever', action='store_true', help='permite trocar um arquivo que já existe')
    for s in sub.choices.values():
        s.add_argument('--json', action='store_true', help='saída em JSON')
    a = p.parse_args(argv)
    {'gancho': cmd_gancho, 'formulas': cmd_formulas, 'batidas': cmd_batidas, 'legenda': cmd_legenda,
     'maquina': cmd_maquina, 'perfil': cmd_perfil, 'bombou': cmd_bombou, 'funil': cmd_funil,
     'pagina': cmd_pagina}[a.cmd](a)
    return 0


if __name__ == '__main__':
    sys.exit(main())
