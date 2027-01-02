#!/usr/bin/env python3
"""ECO, kit de voz da casa (v1.1, 30/12/2026). Python 3.8+ da biblioteca padrão, sem rede e sem crédito.

Faz a parte que não precisa de placa de vídeo nem de ouvido:
  preparar   texto -> plano de falas (números e moeda por extenso, dicionário de pronúncia,
             etiquetas da casa traduzidas para o motor, frases cortadas no tamanho do motor, pausas)
  conferir   erro de leitura (WER e CER) entre o texto pedido e o que o Whisper ouviu
  escolher   melhor tomada de cada frase pela nota da casa (leitura, voz igual, naturalidade, duração)
  juntar     comando do ffmpeg que junta as tomadas escolhidas com as pausas
  volume     comando do ffmpeg que deixa o áudio no volume do destino (reels, podcast, audiolivro...)
  orcar      caracteres que o ElevenLabs vai cobrar (o número final vem do estimate_only do conector)
  ficha      molde da ficha de uma voz da casa (o áudio de referência nunca entra no repositório)
  fundo      quantos dB a voz fica acima do ruído (WAV de 16 bits); referência boa: 38 ou mais
  --testar   roda as conferências internas

Uso: python3 eco.py preparar roteiro.txt --motor chatterbox [--ritmo 15.5] [--bloco 170, 0 = frase por frase] [--dicionario ../receitas/pronuncia.json]
"""
import json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RECEITAS = os.path.join(AQUI, '..', 'receitas')

# Tamanho máximo de uma fala por motor (caracteres). Frase maior é cortada na vírgula mais perto do meio.
# Chatterbox e Kokoro perdem o fio em frase longa; o ElevenLabs aceita muito mais, mas frase curta
# dá tomada melhor e mais barata de refazer.
TETO_MOTOR = {'chatterbox': 300, 'kokoro': 400, 'qwen3': 500, 'voxcpm2': 500, 'libra': 400,
              'elevenlabs': 800, 'piper': 400}
# Fala de narração em pt-BR: perto de 14 caracteres por segundo (medido nas amostras da casa de 24/12;
# reconferir com o caderno). Serve só para pegar tomada cortada ou que repetiu pedaço.
CARACTERES_POR_SEGUNDO = 14.0

UNIDADES = ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze',
            'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove']
DEZENAS = ['', '', 'vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta', 'noventa']
CENTENAS = ['', 'cento', 'duzentos', 'trezentos', 'quatrocentos', 'quinhentos', 'seiscentos', 'setecentos',
            'oitocentos', 'novecentos']


def _ate_mil(n, fem=False):
    if n == 0:
        return ''
    if n == 100:
        return 'cem'
    partes = []
    c, r = divmod(n, 100)
    if c:
        cen = CENTENAS[c]
        if fem and c >= 2:
            cen = cen[:-2] + 'as'
        partes.append(cen)
    if r:
        if r < 20:
            u = UNIDADES[r]
            if fem and r in (1, 2):
                u = 'uma' if r == 1 else 'duas'
            partes.append(u)
        else:
            d, u = divmod(r, 10)
            partes.append(DEZENAS[d] + (' e ' + (('uma' if u == 1 else 'duas') if fem and u in (1, 2) else UNIDADES[u]) if u else ''))
    return ' e '.join(partes)


def por_extenso(n, fem=False):
    """Inteiro de 0 a 999.999.999 por extenso, no português do Brasil."""
    n = int(n)
    if n < 0:
        return 'menos ' + por_extenso(-n, fem)
    if n == 0:
        return 'zero'
    if n > 999_999_999:
        raise ValueError('número grande demais para o extenso da casa: ' + str(n))
    milhoes, resto = divmod(n, 1_000_000)
    milhares, unid = divmod(resto, 1000)
    grupos = []
    if milhoes:
        grupos.append((_ate_mil(milhoes) + (' milhão' if milhoes == 1 else ' milhões'), milhoes * 1_000_000))
    if milhares:
        grupos.append(('mil' if milhares == 1 else _ate_mil(milhares, fem) + ' mil', milhares * 1000))
    if unid:
        grupos.append((_ate_mil(unid, fem), unid))
    texto = grupos[0][0]
    for i in range(1, len(grupos)):
        g, valor = grupos[i]
        # "e" antes do último grupo quando ele é menor que 100 ou centena redonda (mil e cem, dois milhões e
        # quinhentos mil); senão, só espaço (mil duzentos e cinquenta), com vírgula depois de milhão.
        if i == len(grupos) - 1 and (valor < 100 or valor % 100 == 0 and valor < 1000 or valor % 100_000 == 0):
            texto += ' e ' + g
        elif texto.endswith(('milhão', 'milhões')):
            texto += ', ' + g
        else:
            texto += ' ' + g
    return texto


def _dinheiro(m):
    inteiro = int(m.group(1).replace('.', ''))
    cent = int((m.group(2) or '0').ljust(2, '0')[:2])
    partes = []
    if inteiro:
        ext = por_extenso(inteiro)
        de = ' de' if inteiro % 1_000_000 == 0 else ''
        partes.append(ext + de + (' real' if inteiro == 1 else ' reais'))
    if cent:
        partes.append(por_extenso(cent) + (' centavo' if cent == 1 else ' centavos'))
    if not partes:
        return 'zero real'
    return ' e '.join(partes)


def _decimal(m):
    a, b = m.group(1).replace('.', ''), m.group(2)
    return por_extenso(int(a)) + ' vírgula ' + (' '.join(UNIDADES[int(ch)] for ch in b) if b.startswith('0') else por_extenso(int(b)))


def _hora(m):
    h, mi = int(m.group(1)), int(m.group(2) or 0)
    if h > 23 or mi > 59:
        return m.group(0)
    t = por_extenso(h, fem=True)
    if mi and h % 10 == 3 and h != 13:
        t += ' horas'   # "três e dezessete" soa "treze e dezessete" (rodada 1, 30/12/2026)
    if mi:
        t += ' e ' + por_extenso(mi)
    return t


MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro',
         'novembro', 'dezembro']


def _data(m):
    d, mes = int(m.group(1)), int(m.group(2))
    if not (1 <= d <= 31 and 1 <= mes <= 12):
        return m.group(0)
    t = ('primeiro' if d == 1 else por_extenso(d)) + ' de ' + MESES[mes - 1]
    if m.group(3):
        t += ' de ' + por_extenso(int(m.group(3)))
    return t


def normalizar(texto, dicionario=None):
    """Deixa o texto do jeito que se fala: dicionário primeiro, depois moeda, hora, data, %, número."""
    t = texto
    for escrito, falado in sorted((dicionario or {}).items(), key=lambda kv: -len(kv[0])):
        if escrito.startswith('_'):
            continue
        t = re.sub(r'(?<![\w])' + re.escape(escrito) + r'(?![\w])', falado, t)
    t = re.sub(r'R\$\s?(\d{1,3}(?:\.\d{3})*|\d+)(?:,(\d{1,2}))?', _dinheiro, t)
    t = re.sub(r'\b(\d{1,2})h(\d{2})?\b', _hora, t)
    t = re.sub(r'\b(\d{1,2})/(\d{1,2})(?:/(\d{4}))?\b', _data, t)
    t = re.sub(r'(\d+(?:,\d+)?)\s?%', lambda m: m.group(1) + ' por cento', t)
    t = re.sub(r'\b(\d{1,3}(?:\.\d{3})+|\d+),(\d+)\b', _decimal, t)
    t = re.sub(r'\b(\d{1,3}(?:\.\d{3})+)\b', lambda m: por_extenso(int(m.group(1).replace('.', ''))), t)
    t = re.sub(r'\b(\d+)º', lambda m: m.group(1) + 'º', t)
    t = re.sub(r'\b(\d{1,9})\b', lambda m: por_extenso(int(m.group(1))), t)
    return re.sub(r'[ \t]+', ' ', t).strip()


ETIQUETA = re.compile(r'\[(\w+)(?:\s+([\d.,]+))?\]')


def _carregar(nome):
    with open(os.path.join(RECEITAS, nome), encoding='utf-8') as f:
        return json.load(f)


def _frases(texto):
    """Corta em frases, sem perder a pontuação (ela dá a entonação)."""
    pedacos = re.split(r'(?<=[.!?…])\s+', texto.strip())
    return [p.strip() for p in pedacos if p.strip()]


def _cortar(frase, teto):
    if len(frase) <= teto:
        return [frase]
    meio = len(frase) // 2
    virgulas = [m.start() for m in re.finditer(r'[,;:]\s', frase)]
    if virgulas:
        c = min(virgulas, key=lambda i: abs(i - meio)) + 1
    else:
        espacos = [m.start() for m in re.finditer(r'\s', frase)]
        if not espacos:
            return [frase]
        c = min(espacos, key=lambda i: abs(i - meio))
    return _cortar(frase[:c].strip(), teto) + _cortar(frase[c:].strip(), teto)


def preparar(texto, motor='chatterbox', dicionario=None, etiquetas=None, ritmo=CARACTERES_POR_SEGUNDO, juntar_ate=0):
    """Devolve a lista de falas: texto que vai ao motor, instrução de estilo, parâmetros, pausa depois.
    ritmo: caracteres por segundo DA VOZ (letras da referência / segundos de fala dela); 14 só sem referência.
    juntar_ate: junta as frases que andam juntas até esse tanto de letras (170 na narração, seção 9.1): frase curta gerada
    sozinha sai toda com a mesma melodia. [pausa] e etiqueta separam os blocos. 0 = frase por frase."""
    if motor not in TETO_MOTOR:
        raise ValueError('motor desconhecido: %s (conheço: %s)' % (motor, ', '.join(sorted(TETO_MOTOR))))
    etiquetas = etiquetas if etiquetas is not None else _carregar('etiquetas.json')
    tab = etiquetas['etiquetas']
    pausa_max = etiquetas['pausa']['max_s']
    avisos = []
    # 0) linha com "#" é anotação do roteiro (HERGÉ, ARISTÓTELES): nunca vai para a voz; "# atuacao:" vai junto do plano (9.2)
    atuacoes = [m.group(1).strip() for m in re.finditer(r'^[ \t]*#[ \t]*atua[cç][aã]o:(.*)$', texto, re.M | re.I)]
    texto = re.sub(r'^[ \t]*#.*(?:\n|$)', '', texto, flags=re.M)
    # 1) pausas viram corte: o texto entre duas pausas é um bloco
    blocos, pos = [], 0
    for m in ETIQUETA.finditer(texto):
        if m.group(1) == 'pausa':
            s = float((m.group(2) or '0.5').replace(',', '.'))
            if s > pausa_max:
                avisos.append('pausa de %.1f s cortada para %.1f s' % (s, pausa_max))
                s = pausa_max
            blocos.append((texto[pos:m.start()], s))
            pos = m.end()
    blocos.append((texto[pos:], 0.0))
    falas = []
    for bloco, pausa in blocos:
        frases = _frases(bloco)
        for j, fr in enumerate(frases):
            achadas = [m.group(1) for m in ETIQUETA.finditer(fr)]
            desconhecidas = [e for e in achadas if e not in tab]
            if desconhecidas:
                raise ValueError('etiqueta que a casa não tem: [%s]. Use uma de: %s' % (desconhecidas[0], ', '.join(sorted(tab))))
            if len(achadas) > 2:
                avisos.append('frase com %d etiquetas (teto 2): "%s"' % (len(achadas), fr[:50]))
            limpa = normalizar(ETIQUETA.sub('', fr), dicionario)
            limpa = re.sub(r'\s+([,.!?])', r'\1', limpa).strip()
            instr, params, no_texto = [], {}, []
            for e in achadas:
                alvo = tab[e][motor] if motor in tab[e] else 'sem'
                if alvo == 'sem':
                    avisos.append('[%s] não existe no %s: saiu do texto' % (e, motor))
                elif alvo.startswith('exaggeration='):
                    params['exaggeration'] = float(alvo.split('=')[1])
                elif motor == 'elevenlabs':
                    no_texto.append(alvo)
                elif motor == 'voxcpm2':
                    instr.append(alvo.strip('()'))
                else:
                    instr.append(alvo)
            if motor == 'elevenlabs' and no_texto:
                limpa = ' '.join(no_texto) + ' ' + limpa
            if motor == 'voxcpm2' and instr:
                limpa = '(' + ', '.join(instr) + ') ' + limpa
                instr = []
            for k, pedaco in enumerate(_cortar(limpa, TETO_MOTOR[motor])):
                if not re.search(r'\w', pedaco):
                    continue
                ultimo = (j == len(frases) - 1)
                falas.append({'i': len(falas) + 1, 'texto': pedaco, 'instrucao': ', '.join(instr),
                              'params': dict(params), 'pausa_depois': 0.0,
                              'segundos_esperados': round(len(re.sub(r'^\([^)]*\) |\[[^\]]*\]', '', pedaco)) / ritmo, 1)})
            if falas:
                falas[-1]['pausa_depois'] = max(falas[-1]['pausa_depois'], 0.26)
        if falas and pausa:
            falas[-1]['pausa_depois'] = pausa
    if juntar_ate:
        juntas = []
        for f in falas:
            a = juntas[-1] if juntas else None
            solta = lambda x: not x['texto'].startswith(('(', '['))
            if a and a['pausa_depois'] == 0.26 and solta(a) and solta(f) and (a['instrucao'], a['params']) == (f['instrucao'], f['params']) \
                    and len(a['texto']) + 1 + len(f['texto']) <= min(juntar_ate, TETO_MOTOR[motor]):
                a.update(texto=a['texto'] + ' ' + f['texto'], pausa_depois=f['pausa_depois'],
                         segundos_esperados=round(a['segundos_esperados'] + f['segundos_esperados'], 1))
            else:
                juntas.append(f)
        falas = [dict(f, i=k, pausa_depois=0.6 if f['pausa_depois'] == 0.26 else f['pausa_depois']) for k, f in enumerate(juntas, 1)]
    if falas:
        falas[-1]['pausa_depois'] = 0.0
    if '[sussurro]' in texto and motor in ('chatterbox', 'voxcpm2', 'qwen3'):
        avisos.append('[sussurro] pede, mas não garante: meça a tomada com atuacao.py sussurro (9.2)')
    plano = {'motor': motor, 'falas': falas, 'avisos': avisos}
    if atuacoes:
        plano['atuacoes'] = atuacoes
    return plano


def _palavras(t):
    t = unicodedata.normalize('NFC', t.lower())
    t = re.sub(r"[^\w\s]", ' ', t)
    return t.split()


def _distancia(a, b):
    ant = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        atual = [i]
        for j, y in enumerate(b, 1):
            atual.append(min(ant[j] + 1, atual[j - 1] + 1, ant[j - 1] + (x != y)))
        ant = atual
    return ant[-1]


FALADO = {'pra': 'para', 'pras': 'para as', 'pro': 'para o', 'pros': 'para os', 'tá': 'está', 'tô': 'estou',
          'cê': 'você', 'né': 'não é'}


def _comparavel(t, dicionario=None):
    """Mesmo jeito de escrever dos dois lados: o Whisper devolve "39,90 reais", "3:17", "whatsapp" e "pra",
    e nada disso é erro de leitura. (v1.1, achado no primeiro ensaio da rodada 1)"""
    t = re.sub(r'(?<!\$)(?<!\$ )\b(\d[\d.]*(?:,\d{1,2})?) (?:reais|real)\b', r'R$ \1', t)
    t = re.sub(r'\b(\d{1,2})(?::| h | horas e )(\d{2})\b', r'\1h\2', t)
    t = normalizar(t, dicionario).lower()
    t = normalizar(t, {k.lower(): v for k, v in (dicionario or {}).items() if len(k) > 2 and not k.startswith('_')})
    return [q for p in _palavras(t) for q in FALADO.get(p, p).split()]


def conferir(alvo, ouvido, dicionario=None):
    """WER e CER entre o texto pedido (normalizado do mesmo jeito) e a transcrição do Whisper."""
    a = _comparavel(ETIQUETA.sub('', alvo), dicionario)
    o = _comparavel(ouvido, dicionario)
    wer = _distancia(a, o) / max(1, len(a))
    ca, co = ''.join(a), ''.join(o)
    cer = _distancia(list(ca), list(co)) / max(1, len(ca))
    return {'wer': round(wer, 4), 'cer': round(cer, 4), 'palavras': len(a)}


# Régua da tomada (de 0 a 100). Pisos calibrados na rodada 1 (30/12/2026: 150 tomadas, 4 motores, 3 vozes inventadas,
# 36 estragos de propósito). Mudam pelo caderno, com o OK do Matheus.
#   wer 0,10: 149 de 150 tomadas boas ficaram em 0,0625 ou menos; toda cortada (>= 0,167) e repetida (>= 0,308) passou disso.
#   sim 0,55: a maior parecença entre vozes diferentes foi 0,49. Fala curta (< 2,5 s) ou com etiqueta muda o timbre: 0,40.
#   mos 2,3: com chiado a 10 dB a nota foi de 1,29 a 2,18. Acima disso só compara tomadas DA MESMA voz (voz aguda pontua menos).
PISOS = {'wer': 0.10, 'sim': 0.55, 'sim_curta': 0.40, 'mos': 2.3, 'fundo_referencia': 38, 'sotaque': 40, 'sotaque_referencia': 80}


def nota_tomada(t):
    """t: {'wer', 'sim' (0-1, voz igual à ficha), 'mos' (1-5, UTMOS), 'sotaque' (100 Brasil, 0 Portugal,
    sotaque.py), 'dur', 'dur_esperada', 'etiquetada'}.
    Campos que faltam não pontuam nem reprovam (a conferência diz o que não mediu)."""
    pontos, peso, motivos = 0.0, 0.0, []
    if t.get('wer') is not None:
        pontos += 40 * max(0.0, 1 - t['wer'] / 0.25); peso += 40
        if t['wer'] > PISOS['wer']:
            motivos.append('leitura errada (WER %.0f%%)' % (100 * t['wer']))
    if t.get('sim') is not None:
        curta = t.get('etiquetada') or (t.get('dur') is not None and t['dur'] < 2.5)
        pontos += 25 * max(0.0, min(1.0, (t['sim'] - 0.4) / 0.45)); peso += 25
        if t['sim'] < PISOS['sim_curta' if curta else 'sim']:
            motivos.append('voz diferente da ficha (%.2f)' % t['sim'])
    if t.get('mos') is not None:
        pontos += 25 * max(0.0, min(1.0, (t['mos'] - 2.0) / 2.3)); peso += 25
        if t['mos'] < PISOS['mos']:
            motivos.append('pouco natural (MOS %.1f)' % t['mos'])
    if t.get('sotaque') is not None:
        pontos += 15 * max(0.0, min(1.0, t['sotaque'] / 100.0)); peso += 15
        if t['sotaque'] < PISOS['sotaque']:
            motivos.append('sotaque de Portugal (%d de 100)' % t['sotaque'])
    if t.get('pausas_soltas') is not None:
        pontos += 10 * max(0.0, 1 - t['pausas_soltas'] / 2.0); peso += 10
        if t['pausas_soltas'] > 1:
            motivos.append('%d pausas no meio da frase' % t['pausas_soltas'])
    if t.get('dur') and t.get('dur_esperada'):
        razao = t['dur'] / t['dur_esperada']
        pontos += 10 * max(0.0, 1 - abs(1 - razao) / 0.5); peso += 10
        if razao < 0.6 or razao > 1.6:
            motivos.append('duração estranha (%.1fx o esperado: cortou ou repetiu)' % razao)
    nota = round(100 * pontos / peso) if peso else 0
    return {'nota': nota, 'passou': not motivos and peso > 0, 'motivos': motivos or (['nada medido'] if not peso else [])}


def escolher(tomadas):
    """tomadas: lista de {'frase': i, 'arquivo', ...métricas}. Devolve a melhor de cada frase."""
    por_frase = {}
    for t in tomadas:
        r = nota_tomada(t)
        por_frase.setdefault(t['frase'], []).append(dict(t, **r))
    saida = []
    for i in sorted(por_frase):
        lista = sorted(por_frase[i], key=lambda x: (x['passou'], x['nota']), reverse=True)
        melhor = lista[0]
        saida.append({'frase': i, 'arquivo': melhor['arquivo'], 'nota': melhor['nota'], 'passou': melhor['passou'],
                      'motivos': melhor['motivos'], 'tomadas': len(lista),
                      'refazer': not melhor['passou']})
    return saida


def _energia(arquivo):
    """Força do som em dB a cada 20 ms (WAV PCM de 16 bits)."""
    import array, math, wave
    with wave.open(arquivo, 'rb') as w:
        if w.getsampwidth() != 2:
            raise ValueError('preciso de WAV PCM de 16 bits')
        x = array.array('h', w.readframes(w.getnframes())); canais, taxa = w.getnchannels(), w.getframerate()
    x = x[::canais]; n = max(1, int(0.02 * taxa))
    e = [10 * math.log10(sum(v * v for v in x[i:i + n]) / n / 2 ** 30 + 1e-12) for i in range(0, len(x) - n + 1, n)]
    if not e:
        raise ValueError('áudio vazio')
    return e


def pausas_soltas(arquivo, texto, minimo=0.25):
    """Silêncios de dentro da tomada que sobram depois de dar um para cada pontuação do texto. Foi o que o Matheus recusou na
    primeira narração do Curso ("as pausas dele são pessimas"). WAV PCM de 16 bits. Devolve (sobrando, silêncios em segundos)."""
    e = _energia(arquivo); fala = sorted(e)[int(0.9 * len(e))]; mudo = [x < fala - 32 for x in e]
    while mudo and mudo[0]:
        mudo.pop(0)
    while mudo and mudo[-1]:
        mudo.pop()
    vaos, n = [], 0
    for m in mudo + [False]:
        if m:
            n += 1
        elif n:
            if n * 0.02 >= minimo:
                vaos.append(round(n * 0.02, 2))
            n = 0
    pontos = len(re.findall(r'[,.;:!?…—]+(?=\s)', texto.strip()))
    return max(0, len(vaos) - pontos), vaos


def fundo(arquivo):
    """Quantos dB a voz fica acima do som de fundo (WAV PCM de 16 bits). Referência boa: 38 ou mais.
    Rodada 1: descrição com "gravado no celular" ou "perto do fogão" trouxe o ruído junto (21 a 35 dB) para toda tomada."""
    e = sorted(_energia(arquivo))
    return round(e[int(0.9 * (len(e) - 1))] - e[int(0.05 * (len(e) - 1))])


def _aspas(c):
    return "'" + c.replace("'", "'\\''") + "'"


def comando_juntar(arquivos_pausas, saida):
    """[(arquivo, pausa_depois)] -> comando ffmpeg (concat com silêncio gerado, 48 kHz mono)."""
    if not arquivos_pausas:
        raise ValueError('nada para juntar')
    entradas, filtros, rotulos, n = [], [], [], 0
    for arq, pausa in arquivos_pausas:
        entradas += ['-i', _aspas(arq)]
        filtros.append('[%d:a]aresample=48000,aformat=channel_layouts=mono[a%d]' % (n, n))
        rotulos.append('[a%d]' % n)
        n += 1
        if pausa and pausa > 0:
            filtros.append('anullsrc=r=48000:cl=mono,atrim=0:%.2f[s%d]' % (pausa, n))
            rotulos.append('[s%d]' % n)
    filtros.append('%sconcat=n=%d:v=0:a=1[saida]' % (''.join(rotulos), len(rotulos)))
    return 'ffmpeg -y ' + ' '.join(entradas) + ' -filter_complex ' + _aspas(';'.join(filtros)) + ' -map [saida] ' + _aspas(saida)


def comando_volume(entrada, destino, saida):
    d = _carregar('destinos.json')
    if destino not in d or destino.startswith('_'):
        raise ValueError('destino desconhecido: %s (conheço: %s)' % (destino, ', '.join(k for k in d if not k.startswith('_'))))
    x = d[destino]
    return ('ffmpeg -y -i %s -af loudnorm=I=%s:TP=%s:LRA=%s %s' % (_aspas(entrada), x['I'], x['TP'], x['LRA'], _aspas(saida)),
            x['formato'], x['nota'])


def orcar(texto):
    """Caracteres que o ElevenLabs conta (etiquetas em colchete também contam). O preço em créditos
    muda por modelo e plano: o número que vai ao Matheus sai do estimate_only do conector."""
    plano = preparar(texto, motor='elevenlabs')
    chars = sum(len(f['texto']) for f in plano['falas'])
    return {'caracteres': chars, 'falas': len(plano['falas']),
            'aviso': 'pedir creative_generate_speech com estimate_only e dar UM número; saldo antes e depois (regra de 15/12/2026)'}


def ficha(nome):
    return {
        'nome': nome, 'tipo': 'inventada (Voice Design) | da casa (Kokoro/Libra fixa) | pessoa real (só com a MÍSTICA)',
        'descricao_en': 'A Brazilian ... (idade, timbre, ritmo, sotaque, clima). Inglês: a língua do treino do VoiceDesign.',
        'motor_criacao': 'qwen3-voicedesign | voxcpm2 | elevenlabs-voice-design',
        'motor_fala': 'chatterbox-ptbr | qwen3-base | voxcpm2 | elevenlabs',
        'semente': None, 'parametros': {'exaggeration': 0.6, 'cfg_weight': 0.35},
        'referencia': 'caminho FORA do repositório (cofre da MÍSTICA se for pessoa real; pasta do projeto se inventada)',
        'transcricao_da_referencia': '',
        'licenca': 'licença do motor que gerou a voz e se pode usar em canal monetizado',
        'uso': ['onde a voz pode aparecer'], 'nao_usar': ['onde não pode'],
        'rotulo_ia': True, 'criada_em': '', 'aprovada_por_ouvido': False,
    }


def _testar():
    ok = [0]
    def eq(a, b, msg):
        assert a == b, '%s: esperado %r, veio %r' % (msg, b, a)
        ok[0] += 1
    casos = {0: 'zero', 1: 'um', 15: 'quinze', 21: 'vinte e um', 100: 'cem', 101: 'cento e um', 110: 'cento e dez',
             200: 'duzentos', 999: 'novecentos e noventa e nove', 1000: 'mil', 1001: 'mil e um', 1100: 'mil e cem',
             1250: 'mil duzentos e cinquenta', 2026: 'dois mil e vinte e seis', 10000: 'dez mil',
             100000: 'cem mil', 1000000: 'um milhão', 2500000: 'dois milhões e quinhentos mil', 2300400: 'dois milhões, trezentos mil e quatrocentos',
             1000001: 'um milhão e um'}
    for n, e in casos.items():
        eq(por_extenso(n), e, 'extenso %d' % n)
    eq(por_extenso(2, fem=True), 'duas', 'feminino 2')
    eq(por_extenso(21, fem=True), 'vinte e uma', 'feminino 21')
    eq(por_extenso(-3), 'menos três', 'negativo')
    eq(normalizar('Custa R$ 12,90 hoje'), 'Custa doze reais e noventa centavos hoje', 'moeda')
    eq(normalizar('R$ 1,00'), 'um real', 'um real')
    eq(normalizar('R$ 0,50'), 'cinquenta centavos', 'só centavos')
    eq(normalizar('R$ 2.000.000'), 'dois milhões de reais', 'milhões de reais')
    eq(normalizar('R$ 1.299'), 'mil duzentos e noventa e nove reais', 'milhar')
    eq(normalizar('às 14h30'), 'às catorze e trinta', 'hora')
    eq(normalizar('São 3h17'), 'São três horas e dezessete', 'três e dezessete soa treze')
    eq(normalizar('às 23h10 e às 13h10'), 'às vinte e três horas e dez e às treze e dez', 'vinte e três horas')
    eq(preparar('[sussurro] Não olhe agora.', 'voxcpm2')['falas'][0]['segundos_esperados'], 1.1, 'etiqueta não conta na duração')
    eq(preparar('Não olhe agora.', 'kokoro', ritmo=7)['falas'][0]['segundos_esperados'], 2.1, 'ritmo da voz')
    eq(normalizar('às 9h'), 'às nove', 'hora cheia')
    eq(normalizar('às 1h'), 'às uma', 'uma hora')
    eq(normalizar('dia 1/12'), 'dia primeiro de dezembro', 'data')
    eq(normalizar('25/12/2026'), 'vinte e cinco de dezembro de dois mil e vinte e seis', 'data com ano')
    eq(normalizar('30% off'), 'trinta por cento off', 'porcentagem')
    eq(normalizar('2,5 kg'), 'dois vírgula cinco kg', 'decimal')
    eq(normalizar('1,05'), 'um vírgula zero cinco', 'decimal com zero')
    eq(normalizar('3 dias'), 'três dias', 'inteiro')
    eq(normalizar('PIX na hora', {'PIX': 'píquis'}), 'píquis na hora', 'dicionário')
    eq(normalizar('PIXEL', {'PIX': 'píquis'}), 'PIXEL', 'dicionário respeita a palavra inteira')
    eq(normalizar('5h99'), '5h99', 'hora impossível fica como está')
    p = preparar('Oi, gente! [riso] Hoje tem promoção. [pausa 0.8] Custa R$ 9,90.', 'elevenlabs')
    eq(len(p['falas']), 3, 'três falas')
    eq(p['falas'][1]['texto'], '[laughs] Hoje tem promoção.', 'etiqueta no ElevenLabs')
    eq(p['falas'][1]['pausa_depois'], 0.8, 'pausa vira silêncio')
    eq(p['falas'][2]['texto'], 'Custa nove reais e noventa centavos.', 'moeda no plano')
    eq(p['falas'][-1]['pausa_depois'], 0.0, 'sem pausa no fim')
    p = preparar('[sussurro] Não olha para trás.', 'chatterbox')
    eq(p['falas'][0]['params'], {'exaggeration': 0.3}, 'sussurro vira parâmetro no Chatterbox')
    eq(p['falas'][0]['texto'], 'Não olha para trás.', 'texto limpo no Chatterbox')
    p = preparar('# atuacao: moça, colada em você | sussurro\nEu seguro ela. [pausa 0.3] Corre.', 'voxcpm2')
    eq([f['texto'] for f in p['falas']], ['Eu seguro ela.', 'Corre.'], 'anotação do roteiro não vai para a voz')
    eq(p['atuacoes'], ['moça, colada em você | sussurro'], 'a atuação vai junto do plano')
    p = preparar('[medo] Tem alguém aí?', 'voxcpm2')
    eq(p['falas'][0]['texto'], '(scared, tense, steady voice) Tem alguém aí?', 'instrução no VoxCPM2')
    p = preparar('[calma] Respira fundo.', 'qwen3')
    eq(p['falas'][0]['instrucao'], 'calm and slow', 'instrução no Qwen3')
    p = preparar('[riso] Que bom.', 'kokoro')
    eq(p['falas'][0]['texto'], 'Que bom.', 'Kokoro sem etiqueta')
    assert any('não existe no kokoro' in a for a in p['avisos']); ok[0] += 1
    try:
        preparar('[dancando] oi.', 'chatterbox'); raise AssertionError('aceitou etiqueta inventada')
    except ValueError:
        ok[0] += 1
    try:
        preparar('oi.', 'fish'); raise AssertionError('aceitou motor desconhecido')
    except ValueError:
        ok[0] += 1
    p = preparar('Isto aqui. [pausa 9] Fim.', 'chatterbox')
    eq(p['falas'][0]['pausa_depois'], 3.0, 'pausa longa cortada')
    longa = ('Era uma vez uma casa muito antiga, no fim de uma rua sem saída, onde ninguém entrava depois das três '
             'da manhã, porque diziam que a porta do porão abria sozinha, e quem descia nunca mais voltava igual, '
             'nem os cachorros, nem os gatos, nem as crianças que corriam por ali no verão, quando o sol se punha tarde.')
    p = preparar(longa, 'chatterbox')
    assert len(p['falas']) >= 2 and all(len(f['texto']) <= 300 for f in p['falas']), 'frase longa não foi cortada'; ok[0] += 1
    assert ' '.join(f['texto'] for f in p['falas']).replace(' ', '') == normalizar(longa).replace(' ', ''), 'corte perdeu texto'; ok[0] += 1
    c = conferir('Custa R$ 9,90.', 'custa nove reais e noventa centavos')
    eq(c['wer'], 0.0, 'conferir com moeda')
    d = {'WhatsApp': 'uótsap', 'PIX': 'píquis', 'g': 'gramas'}
    for alvo, ouvido in (('Custa R$ 39,90 e chega em 3 dias.', 'Custa 39,90 reais e chega em três dias.'),
                         ('São 3h17 da manhã.', 'São 3:17 da manhã.'), ('Me chama no WhatsApp.', 'Me chama no whatsapp.'),
                         ('Me chama no uótsap.', 'me chama no WhatsApp'), ('Dá para pagar no PIX.', 'Dá pra pagar no Pix.'),
                         ('Custa R$ 12,90.', 'Custa R$ 12,90.')):
        eq(conferir(alvo, ouvido, d)['wer'], 0.0, 'conferir jeito de escrever: ' + ouvido)
    eq(conferir('Custa R$ 39,90.', 'custa 29,90 reais', d)['wer'] > 0, True, 'conferir ainda pega preço errado')
    c = conferir('O gato subiu no telhado.', 'o gato subiu no telhado')
    eq(c['wer'], 0.0, 'pontuação não conta')
    c = conferir('O gato subiu no telhado.', 'o rato subiu telhado')
    eq(c['wer'], 0.4, 'WER com troca e falta')
    eq(nota_tomada({'wer': 0, 'sim': 0.9, 'mos': 4.5, 'dur': 3, 'dur_esperada': 3})['nota'], 100, 'tomada perfeita')
    r = nota_tomada({'wer': 0.3, 'sim': 0.9, 'mos': 4.5})
    assert not r['passou'] and 'leitura' in r['motivos'][0]; ok[0] += 1
    r = nota_tomada({'wer': 0.0, 'dur': 1.0, 'dur_esperada': 3.0})
    assert not r['passou'] and 'duração' in r['motivos'][0]; ok[0] += 1
    eq(nota_tomada({})['motivos'], ['nada medido'], 'nada medido não passa')
    eq(nota_tomada({'sim': 0.49, 'dur': 4})['passou'], False, 'outra voz não passa')
    eq(nota_tomada({'sim': 0.49, 'dur': 4, 'etiquetada': True})['passou'], True, 'sussurro muda o timbre e passa')
    eq(nota_tomada({'mos': 2.18})['passou'], False, 'chiado não passa')
    eq(nota_tomada({'wer': 0, 'mos': 4.3, 'sotaque': 0})['passou'], False, 'sotaque de Portugal não passa')
    eq(nota_tomada({'wer': 0, 'mos': 4.3, 'sotaque': 97})['passou'], True, 'sotaque do Brasil passa')
    import array, math, tempfile, wave
    with tempfile.TemporaryDirectory() as d:
        for nome, piso in (('limpo', 3), ('sujo', 1500)):
            x = array.array('h', (int((9000 if i // 8000 % 2 else 0) * math.sin(i / 9)) + (i * 7919 % 101 - 50) * piso // 50 for i in range(48000)))
            with wave.open(os.path.join(d, nome + '.wav'), 'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes(x.tobytes())
        eq(fundo(os.path.join(d, 'limpo.wav')) >= PISOS['fundo_referencia'], True, 'referência limpa')
        eq(fundo(os.path.join(d, 'sujo.wav')) < PISOS['fundo_referencia'], True, 'referência com ruído')
        with wave.open(os.path.join(d, 'pausas.wav'), 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
            w.writeframes(array.array('h', [0 if 8000 <= k < 11200 or 20000 <= k < 23200 else int(9000 * math.sin(k / 3)) for k in range(32000)]).tobytes())
        eq(pausas_soltas(os.path.join(d, 'pausas.wav'), 'Um, dois, três.')[0], 0, 'duas pausas, duas vírgulas')
        eq(pausas_soltas(os.path.join(d, 'pausas.wav'), 'Um dois três.')[0], 2, 'duas pausas soltas')
    eq(nota_tomada({'wer': 0, 'pausas_soltas': 2})['passou'], False, 'pausa no meio da frase não passa')
    b = preparar('Oi, gente. Tudo bem com vocês? Hoje eu trouxe uma coisa. [pausa 1] [medo] Escuta isso. Ouviu?', 'chatterbox', juntar_ate=170)['falas']
    eq([f['texto'] for f in b], ['Oi, gente. Tudo bem com vocês? Hoje eu trouxe uma coisa.', 'Escuta isso.', 'Ouviu?'], 'bloco de ideia junta frases e respeita pausa e etiqueta')
    eq((b[0]['pausa_depois'], b[1]['pausa_depois'], b[2]['pausa_depois']), (1.0, 0.6, 0.0), 'pausas entre blocos')
    eq([f['i'] for f in b], [1, 2, 3], 'blocos numerados de novo')
    esc = escolher([{'frase': 1, 'arquivo': 'a.wav', 'wer': 0.2, 'sim': 0.9, 'mos': 4.4},
                    {'frase': 1, 'arquivo': 'b.wav', 'wer': 0.0, 'sim': 0.85, 'mos': 4.0},
                    {'frase': 2, 'arquivo': 'c.wav', 'wer': 0.5, 'sim': 0.6, 'mos': 2.8}])
    eq(esc[0]['arquivo'], 'b.wav', 'escolhe a que passou')
    eq(esc[1]['refazer'], True, 'pede para refazer')
    cmd = comando_juntar([('a.wav', 0.26), ("b'c.wav", 0.0)], 'saida.wav')
    assert 'concat=n=3' in cmd and "'b'\\''c.wav'" in cmd and 'atrim=0:0.26' in cmd, cmd; ok[0] += 1
    cmd, fmt, _ = comando_volume('voz.wav', 'audiolivro', 'final.wav')
    assert 'I=-20' in cmd and 'TP=-3.0' in cmd and 'mono' in fmt; ok[0] += 1
    try:
        comando_volume('a', 'radio', 'b'); raise AssertionError('aceitou destino desconhecido')
    except ValueError:
        ok[0] += 1
    o = orcar('Oi! [riso] Tudo bem?')
    eq(o['caracteres'], len('Oi!') + len('[laughs] Tudo bem?'), 'orçamento conta a etiqueta')
    f = ficha('Sofia')
    assert f['rotulo_ia'] is True and 'FORA do repositório' in f['referencia']; ok[0] += 1
    et = _carregar('etiquetas.json')['etiquetas']
    for nome, motores in et.items():
        for m in ('elevenlabs', 'voxcpm2', 'qwen3', 'chatterbox', 'kokoro'):
            assert m in motores, 'etiqueta %s sem o motor %s' % (nome, m)
            ok[0] += 1
    pron = _carregar('pronuncia.json')
    assert all(isinstance(v, str) and v for k, v in pron.items() if not k.startswith('_')); ok[0] += 1
    print('%d conferências, todas certas.' % ok[0])


def main(argv):
    if not argv or '-h' in argv or '--help' in argv:
        print(__doc__); return 0
    if argv[0] == '--testar':
        _testar(); return 0
    cmd, args = argv[0], argv[1:]
    def opc(nome, padrao=None):
        if nome in args:
            i = args.index(nome); v = args[i + 1]; del args[i:i + 2]; return v
        return padrao
    if cmd == 'preparar':
        motor, ritmo, bloco = opc('--motor', 'chatterbox'), opc('--ritmo', CARACTERES_POR_SEGUNDO), int(opc('--bloco', 170))
        dic_arq = opc('--dicionario', os.path.join(RECEITAS, 'pronuncia.json'))
        with open(dic_arq, encoding='utf-8') as f:
            dic = json.load(f)
        with open(args[0], encoding='utf-8') as f:
            plano = preparar(f.read(), motor, dic, ritmo=float(ritmo), juntar_ate=bloco)
        print(json.dumps(plano, ensure_ascii=False, indent=1)); return 0
    if cmd == 'conferir':
        print(json.dumps(conferir(args[0], args[1], _carregar('pronuncia.json')), ensure_ascii=False)); return 0
    if cmd == 'pausas':
        n, v = pausas_soltas(args[0], args[1]); print('%d pausa(s) fora da pontuação; silêncios de dentro: %s' % (n, v)); return 0
    if cmd == 'fundo':
        d = fundo(args[0]); print('%d dB: %s' % (d, 'limpa' if d >= PISOS['fundo_referencia'] else 'com ruído de fundo, refaça a referência')); return 0
    if cmd == 'escolher':
        with open(args[0], encoding='utf-8') as f:
            print(json.dumps(escolher(json.load(f)), ensure_ascii=False, indent=1)); return 0
    if cmd == 'juntar':
        saida = opc('--saida', 'voz_junta.wav')
        with open(args[0], encoding='utf-8') as f:
            itens = json.load(f)
        print(comando_juntar([(i['arquivo'], i.get('pausa_depois', 0)) for i in itens], saida)); return 0
    if cmd == 'volume':
        c, fmt, nota = comando_volume(args[0], args[1], args[2] if len(args) > 2 else 'final.wav')
        print(c); print('# formato de entrega: %s (%s)' % (fmt, nota)); return 0
    if cmd == 'orcar':
        with open(args[0], encoding='utf-8') as f:
            print(json.dumps(orcar(f.read()), ensure_ascii=False)); return 0
    if cmd == 'ficha':
        print(json.dumps(ficha(args[0] if args else 'nome'), ensure_ascii=False, indent=1)); return 0
    print('comando desconhecido: ' + cmd); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
