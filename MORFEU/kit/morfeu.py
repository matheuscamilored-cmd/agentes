#!/usr/bin/env python3
"""MORFEU kit v1.0 (21/12/2026): monta o prompt de vídeo com IA pela receita, soma o custo do plano,
confere o clipe que voltou, guarda a lição e junta as tomadas. Nada aqui gera vídeo nem gasta crédito:
quem gera é a ferramenta (OpenArt MCP, Estúdio de Vídeo, Higgsfield MCP), só depois do OK com UM número.

uso:
  python3 morfeu.py receitas [camera|efeitos|modelos|emocoes]
  python3 morfeu.py ver <id>
  python3 morfeu.py sugerir --emocao tensao | --genero terror
  python3 morfeu.py montar --sujeito "..." [--efeito ID] [--camera ID[,ID]] [--tempos 0-3,3-5] [--modelo ID]
                           [--acao "..."] [--cena "..."] [--estilo "..."] [--luz "..."] [--plano ID] [--angulo ID]
                           [--lente "85mm f/1.4"] [--duracao N] [--formato 9:16] [--resolucao 720p]
                           [--modo text2video|image2video|element2video] [--foto] [--fim] [--tipo pessoa|personagem|produto|cena]
                           [--som "..."] [--sem-som] [--fala "..."] [--idioma "Brazilian Portuguese"] [--evitar "a, b"] [--foco]
                           [--blocos "0-5: ... | 5-10: ..."] [--rascunho] [--anuncio] [--json]
  python3 morfeu.py plano plano.json [--teto N] [--saida plano_montado.json]
  python3 morfeu.py conferir clip.mp4 [--duracao N] [--formato 9:16] [--som] [--tomada-unica] [--saida pasta] [--json]
  python3 morfeu.py licao --modelo ID --receita ID --nota N --licao "causa -> efeito" --prova "arquivo ou link" [--caderno arq]
  python3 morfeu.py licoes [--modelo ID] [--receita ID] [--caderno arq]
  python3 morfeu.py juntar a.mp4 b.mp4 ... --saida final.mp4 [--formato 9:16] [--trilha som.wav] [--sem-som]
  python3 morfeu.py --testar
"""
import argparse, datetime, json, math, os, re, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RECEITAS = os.path.join(os.path.dirname(AQUI), 'receitas')
CADERNO = os.path.join(os.path.dirname(AQUI), 'caderno', 'LICOES.md')
VERSAO = '1.0'
DIAS_PRECO_VELHO = 14
TAMANHOS = {'9:16': (1080, 1920), '16:9': (1920, 1080), '1:1': (1080, 1080), '4:5': (1080, 1350),
            '4:3': (1440, 1080), '3:4': (1080, 1440)}


def carregar():
    r = {}
    for nome in ('camera', 'efeitos', 'modelos', 'emocoes'):
        with open(os.path.join(RECEITAS, nome + '.json'), encoding='utf-8') as f:
            r[nome] = json.load(f)
    r['mov'] = {m['id']: m for m in r['camera']['movimentos']}
    r['ang'] = {a['id']: a for a in r['camera']['angulos']}
    r['pla'] = {p['id']: p for p in r['camera']['planos']}
    r['efe'] = {e['id']: e for e in r['efeitos']['efeitos']}
    r['mod'] = {m['id']: m for m in r['modelos']['modelos']}
    r['img'] = {m['id']: m for m in r['modelos']['imagens']}
    r['emo'] = {e['id']: e for e in r['emocoes']['emocoes']}
    r['gen'] = {g['id']: g for g in r['emocoes']['generos']}
    return r


def palavras(t):
    return len(re.findall(r"[\w'’-]+", t))


def frase(t, sujeito):
    return t.replace('{sujeito}', sujeito)


def cap(t):
    t = t.strip()
    return t[:1].upper() + t[1:] if t else t


REF = {'pessoa': 'the person', 'personagem': 'the character', 'produto': 'the product'}


def negativos_em_frase(lista):
    itens = [i.strip() for i in re.split(r'[,;]', lista or '') if i.strip()]
    return ('No ' + ', no '.join(itens) + '.') if itens else ''


def preco_velho(r, hoje=None):
    hoje = hoje or datetime.date.today()
    d = datetime.date.fromisoformat(r['modelos']['data_precos'])
    return (hoje - d).days > DIAS_PRECO_VELHO, (hoje - d).days


def custo(modelo, dur, res, som):
    """Devolve (creditos ou None, como foi calculado)."""
    p = modelo['preco']
    if p['tipo'] == 'por_segundo':
        c = p['creditos_por_segundo'].get(res)
        if c is None:
            return None, f'sem preço por segundo para {res}: confirme com openart_model_cost'
        return c * dur, f'{c} créditos/s x {dur} s ({res}), conferido'
    if p['tipo'] == 'tabela_5s':
        c = p['creditos_5s'].get(res)
        if c is None:
            return None, f'sem preço para {res}: confirme com openart_model_cost'
        v = math.ceil(c * dur / 5)
        nota = 'conferido' if dur == 5 else 'estimado pela tabela de 5 s: confirme com openart_model_cost'
        return v, f'{c} créditos por 5 s ({res}) -> {v} para {dur} s, {nota}'
    return p['creditos'], f"{p['creditos']} créditos na {p.get('config', 'config padrão')}: confirme a config exata"


def montar(r, a):
    """a: dict com as opções do montar. Devolve dict com prompt, params, custo, avisos e erros."""
    erros, avisos = [], []
    sujeito = (a.get('sujeito') or '').strip()
    if not sujeito:
        erros.append('falta --sujeito (quem ou o que aparece, em inglês)')
        sujeito = 'the subject'
    efeito = None
    if a.get('efeito'):
        efeito = r['efe'].get(a['efeito'])
        if not efeito:
            erros.append(f"efeito desconhecido: {a['efeito']}")
    cams = [c for c in (a.get('camera') or (efeito['camera'] if efeito else '')).split(',') if c]
    for c in cams:
        if c not in r['mov']:
            erros.append(f'movimento desconhecido: {c}')
    cams = [c for c in cams if c in r['mov']]
    # modelo: o pedido, o rascunho barato, o primeiro do efeito, o primeiro bom do movimento, o Vivix
    if a.get('rascunho'):
        mid = 'vivix-w1'
    elif a.get('modelo'):
        mid = a['modelo']
    elif efeito:
        mid = efeito['modelos'][0]
    elif cams:
        mid = r['mov'][cams[0]]['modelos_bons'][0]
    else:
        mid = 'vivix-w1'
    modelo = r['mod'].get(mid)
    if not modelo:
        erros.append(f'modelo desconhecido: {mid} (veja "receitas modelos")')
        return {'erros': erros, 'avisos': avisos}
    if mid == 'smart-shot':
        erros.append('Smart Shot faz o plano de filmagem (imagem), não a tomada: use openart_generate_video com ele à parte')
    # câmera: uma; duas só se combinam ou com tempo; três nunca
    tempos = [t for t in (a.get('tempos') or '').split(',') if t]
    if len(cams) > 2:
        erros.append('três movimentos numa tomada: divida em tomadas (regra um_movimento)')
    if len(cams) == 2:
        c1, c2 = cams
        combina = c2 in r['mov'][c1]['combina_com'] or c1 in r['mov'][c2]['combina_com']
        if not combina and len(tempos) != 2:
            erros.append(f'{c1} e {c2} não combinam na mesma tomada: divida, ou dê --tempos 0-3,3-5 para fazer em fases')
        if modelo.get('um_movimento') and len(tempos) != 2:
            avisos.append(f"{modelo['nome']} segura melhor um movimento só: prefira duas tomadas")
    if tempos and len(tempos) != len(cams):
        erros.append('--tempos precisa de um intervalo para cada movimento')
    for t in tempos:
        if not re.fullmatch(r'\d+(\.\d+)?-\d+(\.\d+)?', t):
            erros.append(f'tempo mal escrito: {t} (use 0-3)')
    for c in cams:
        if c != 'parada' and mid not in r['mov'][c]['modelos_bons'] and not efeito:
            avisos.append(f"{c} não está entre os bons do {modelo['nome']} ({', '.join(r['mov'][c]['modelos_bons'])})")
    # modo e quadros
    entrada = efeito['entrada'] if efeito else ''
    modo = a.get('modo') or ('image2video' if (a.get('foto') or entrada.startswith('foto')) else
                             'element2video' if entrada == 'elemento' else 'text2video')
    if modo not in modelo['modos']:
        erros.append(f"{modelo['nome']} não faz {modo} (faz {', '.join(modelo['modos'])})")
    quer_fim = a.get('fim') or entrada == 'foto+fim'
    if quer_fim and not modelo.get('endFrame'):
        erros.append(f"{modelo['nome']} não aceita quadro final: troque de modelo")
    if efeito and mid not in efeito['modelos']:
        avisos.append(f"o efeito {efeito['id']} foi provado para {', '.join(efeito['modelos'])}, não para {mid}")
    # duração
    fim_tempos = max([float(t.split('-')[1]) for t in tempos if re.fullmatch(r'\d+(\.\d+)?-\d+(\.\d+)?', t)] or [0])
    blocos = [b for b in (a.get('blocos') or '').split('|') if b.strip()]
    fim_blocos = 0
    for b in blocos:
        mb = re.fullmatch(r'\s*(\d+)-(\d+)\s*:\s*(.+)', b, re.S)
        if not mb:
            erros.append(f'bloco mal escrito: {b[:30]} (use 0-5: descrição | 5-10: descrição)')
        else:
            fim_blocos = max(fim_blocos, int(mb.group(2)))
    if a.get('duracao'):
        dur = float(a['duracao'])
    elif fim_blocos:
        dur = fim_blocos
    elif fim_tempos:
        dur = fim_tempos
    elif efeito:
        dur = efeito['duracao']
    elif cams:
        dur = r['mov'][cams[0]]['segundos'][-1]
    else:
        dur = modelo['duracao']['seguras'][0]
    dur = int(dur) if float(dur).is_integer() else dur
    d = modelo['duracao']
    if dur < d['min'] or dur > d['max']:
        if a.get('duracao'):
            erros.append(f"{modelo['nome']} faz de {d['min']} a {d['max']} s, não {dur} s")
        else:
            dur = min(max(dur, d['min']), d['max'])
    if dur not in d['seguras']:
        avisos.append(f"{dur} s não está nas durações seguras do {modelo['nome']} ({d['seguras']}): pode ser recusado ou cortado")
    if fim_tempos and fim_tempos > dur:
        erros.append(f'--tempos vai até {fim_tempos:g} s e a tomada tem {dur} s')
    if blocos and not modelo.get('multi_tomada'):
        erros.append(f"{modelo['nome']} não faz várias tomadas num clipe: use Seedance 2.0 ou Kling 3.0, ou gere separado e junte")
    if fim_blocos and fim_blocos > dur:
        erros.append(f'os blocos vão até {fim_blocos} s e a tomada tem {dur} s')
    for c in cams:
        lo, hi = r['mov'][c]['segundos']
        if dur < lo and not tempos:
            avisos.append(f'{c} pede pelo menos {lo} s para o movimento terminar')
    if a.get('anuncio') and dur > 15:
        erros.append('anúncio vai até 15 s')
    # resolução e formato
    res = a.get('resolucao') or modelo['resolucao_padrao']
    if modelo['resolucoes'] and res not in modelo['resolucoes']:
        erros.append(f"{modelo['nome']} faz {', '.join(modelo['resolucoes'])}, não {res}")
    fmt = a.get('formato') or '9:16'
    if modelo['params']['formato'] is None:
        if modo == 'image2video':
            avisos.append(f"{modelo['nome']} segue o formato da foto: gere a foto já em {fmt}")
        elif a.get('formato') and modelo['formatos'] == []:
            avisos.append(f"{modelo['nome']} não tem campo de formato no text2video: confira o que sai")
    elif fmt not in modelo['formatos']:
        erros.append(f"{modelo['nome']} faz {', '.join(modelo['formatos'])}, não {fmt}")
    # som
    tem_som_nativo = bool(modelo['params']['som']) or 'nativo' in modelo['som'] or 'sincroniz' in modelo['som']
    quer_som = not a.get('sem_som')
    # o prompt, na ordem da casa: trava, sujeito, ação, câmera, plano/ângulo/lente, cena, estilo/luz, cláusulas, som, cauda
    partes = []
    tipo = a.get('tipo') or (efeito['tipo'] if efeito else ('cena' if modo == 'text2video' else 'produto'))
    fixas = []  # trava e cauda: não contam no orçamento de palavras da cena
    if modo in ('image2video', 'element2video'):
        trava = r['efeitos']['travas'].get(tipo)
        if not trava:
            erros.append(f'tipo sem trava: {tipo} (pessoa, personagem, produto, cena)')
        else:
            partes.append(trava)
            fixas.append(trava)
    # depois da 1ª vez, o sujeito vira "the product", "the person"... (prompt curto e sem repetir)
    ref = REF.get(tipo, sujeito)
    if a.get('acao'):
        partes.append(cap(frase(a['acao'], sujeito)).rstrip('.') + '.')
    elif efeito:
        partes.append(cap(frase(efeito['acao'], sujeito)).rstrip('.') + '.')
    elif not blocos:
        partes.append(cap(sujeito).rstrip('.') + '.')
    for b in blocos:
        mb = re.fullmatch(r'\s*(\d+)-(\d+)\s*:\s*(.+)', b, re.S)
        if mb:
            i0, i1 = int(mb.group(1)), int(mb.group(2))
            partes.append(f'[00:{i0:02d}-00:{i1:02d}] ' + cap(frase(mb.group(3), sujeito)).rstrip('.') + '.')
    if cams:
        fr = [frase(r['mov'][c]['frase'], ref) for c in cams]
        if len(tempos) == len(cams) and tempos:
            fr = [f'from {t}s {x}' for t, x in zip(tempos, fr)]
            partes.append(cap(', then '.join(fr)) + '.')
        else:
            partes.append(cap(' while '.join(fr)) + '.')
    enq = []
    if a.get('plano'):
        if a['plano'] in r['pla']:
            enq.append(frase(r['pla'][a['plano']]['frase'], ref))
        else:
            erros.append(f"plano desconhecido: {a['plano']}")
    if a.get('angulo'):
        if a['angulo'] in r['ang']:
            enq.append(frase(r['ang'][a['angulo']]['frase'], ref))
        else:
            erros.append(f"ângulo desconhecido: {a['angulo']}")
    if a.get('lente'):
        enq.append(f"shot on a {a['lente']} lens")
    if enq:
        partes.append(cap(', '.join(enq)) + '.')
    if a.get('cena'):
        partes.append(cap(a['cena']).rstrip('.') + '.')
    est = ', '.join(x for x in (a.get('estilo'), a.get('luz')) if x)
    if est:
        partes.append(cap(est).rstrip('.') + '.')
    cl = r['camera']['clausulas']
    if a.get('foco') and 'rack-focus' not in cams and 'focus locked' not in ' '.join(enq):
        partes.append(cap(frase(cl['foco_travado'], ref)) + '.')
    if 'olho-de-peixe' not in cams and tipo == 'produto':
        partes.append(cap(cl['sem_distorcao']) + '.')
    if not tempos and not blocos:
        partes.append(cap(cl['tomada_unica']) + '.')
    # fala e som
    if a.get('fala'):
        n = palavras(a['fala'])
        if n < 4 or n > 10:
            avisos.append(f'fala com {n} palavras: o certo é 4 a 10 por tomada (boca sincroniza melhor)')
        if not tem_som_nativo:
            erros.append(f"{modelo['nome']} não faz fala com boca: use Veo 3.1 ou Seedance, ou narre na montagem")
        if tipo == 'pessoa':
            avisos.append('pessoa falando: se for pessoa real, só pela MÍSTICA (consentimento)')
        idioma = a.get('idioma') or 'Brazilian Portuguese'
        fala = a['fala'].strip()
        if fala[-1:] not in '.!?':
            fala += '.'
        partes.append(f'The person says in {idioma}, clearly and naturally: "{fala}"')
    if quer_som and tem_som_nativo:
        partes.append('Audio: ' + (a.get('som') or 'natural ambient sound that matches the action, no music') + '.')
    elif a.get('som') and not tem_som_nativo:
        avisos.append(f"{modelo['nome']} não obedece direção de som: ponha o som na montagem (juntar --trilha)")
    neg = negativos_em_frase(', '.join(x for x in ((efeito or {}).get('negativo'), a.get('evitar')) if x))
    if neg:
        partes.append(neg)
        fixas.append(neg)
    partes.append(r['efeitos']['cauda_negativa'])
    fixas.append(r['efeitos']['cauda_negativa'])
    prompt = ' '.join(p.strip() for p in partes if p.strip())
    n = palavras(prompt)
    n_cena = n - sum(palavras(x) for x in fixas)
    alvo = (120, 280) if blocos else (40, 90)
    if n_cena > alvo[1] + 15:
        avisos.append(f'cena com {n_cena} palavras (fora a trava e a cauda): alvo {alvo[0]}-{alvo[1]}; corte o que o modelo já vê na foto')
    elif n_cena < alvo[0] - 15:
        avisos.append(f'cena com {n_cena} palavras: alvo {alvo[0]}-{alvo[1]}; diga mais da ação, do lugar e da luz')
    # params do formulário (nomes da OpenArt)
    p = modelo['params']
    params = {'prompt': prompt}
    if p['duracao']:
        params[p['duracao']] = dur
    if p['resolucao'] and res:
        params[p['resolucao']] = res
    if p['formato']:
        params[p['formato']] = fmt
    if p['som']:
        params[p['som']] = bool(quer_som)
    params.update(modelo.get('extras', {}))
    if modo in ('image2video', 'element2video'):
        params['startFrame'] = '<handle da foto: upload:<id> ou resource:<id>>'
    if quer_fim:
        params['endFrame'] = '<handle do quadro final>'
    cr, como = custo(modelo, dur, res, quer_som)
    velho, dias = preco_velho(r)
    if velho:
        avisos.append(f'[VELHO] preços de {dias} dias atrás: leia openart_model_cost antes de pedir o OK')
    return {'versao_kit': VERSAO, 'modelo': mid, 'modo': modo, 'duracao': dur, 'resolucao': res, 'formato': fmt,
            'camera': cams, 'efeito': efeito['id'] if efeito else None, 'tipo': tipo, 'palavras': n, 'palavras_cena': n_cena,
            'prompt': prompt, 'params': params, 'creditos': cr, 'custo': como, 'avisos': avisos, 'erros': erros}


def imprimir_montagem(m):
    if m.get('prompt'):
        print(f"MODELO {m['modelo']} · {m['modo']} · {m['duracao']} s · {m['resolucao']} · {m['formato']} · "
              f"{m['palavras']} palavras ({m['palavras_cena']} da cena)")
        print('\nPROMPT\n' + m['prompt'])
        print('\nPARAMS (formulário da OpenArt)\n' + json.dumps(m['params'], ensure_ascii=False, indent=1))
        print(f"\nCUSTO {m['creditos'] if m['creditos'] is not None else '?'} créditos ({m['custo']})")
    for a in m['avisos']:
        print('AVISO ' + a)
    for e in m['erros']:
        print('ERRO  ' + e)


def chaves_montar(t):
    return {k.replace('-', '_'): v for k, v in t.items()}


def plano(r, caminho, teto=None, saida=None):
    with open(caminho, encoding='utf-8') as f:
        pl = json.load(f)
    teto = teto if teto is not None else pl.get('teto')
    base = {k: v for k, v in pl.items() if k in ('formato', 'modelo', 'estilo', 'luz', 'tipo', 'sujeito', 'anuncio')}
    tomadas, total, erros, sem_preco = [], 0, [], []
    for i, t in enumerate(pl.get('tomadas', []), 1):
        m = montar(r, {**base, **chaves_montar(t)})
        m['n'] = i
        m['nome'] = t.get('nome', f'tomada {i}')
        tomadas.append(m)
        if m['erros']:
            erros.append(f"tomada {i}: " + '; '.join(m['erros']))
        if m.get('creditos') is None:
            sem_preco.append(i)
        else:
            total += m['creditos']
    dur = sum(m.get('duracao', 0) for m in tomadas)
    if pl.get('anuncio') and dur > 15:
        erros.append(f'anúncio com {dur} s somados: até 15 s')
    passa = teto is None or total <= teto
    res = {'titulo': pl.get('titulo', ''), 'tomadas': tomadas, 'total_creditos': total, 'duracao_total': dur,
           'teto': teto, 'cabe_no_teto': passa, 'sem_preco': sem_preco, 'erros': erros}
    if saida:
        with open(saida, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    return res


# ---------- conferência do clipe ----------

def sonda(clip):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', clip],
                         capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(f'ffprobe não abriu {clip}: {out.stderr.strip()[:200]}')
    j = json.loads(out.stdout)
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), None)
    au = any(s['codec_type'] == 'audio' for s in j['streams'])
    if not v:
        raise SystemExit('o arquivo não tem vídeo')
    num, den = (v.get('avg_frame_rate') or '0/1').split('/')
    fps = float(num) / float(den) if float(den) else 0
    dur = float(j['format'].get('duration') or v.get('duration') or 0)
    return {'largura': int(v['width']), 'altura': int(v['height']), 'fps': round(fps, 2), 'duracao': round(dur, 2),
            'som': au, 'codec': v.get('codec_name')}


def quadros_cinza(clip, w=96, fps=8):
    import numpy as np
    info = sonda(clip)
    h = max(2, int(round(info['altura'] * w / info['largura'] / 2)) * 2)
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', f'fps={fps},scale={w}:{h},format=gray',
                          '-f', 'rawvideo', '-'], capture_output=True)
    q = np.frombuffer(out.stdout, dtype=np.uint8)
    n = q.size // (w * h)
    return q[:n * w * h].reshape(n, h, w), fps


def cortes_scdet(clip, limiar=10):
    """Cortes pelo detector do ffmpeg (scdet). Pega o corte entre cenas da mesma paleta, que a diferença média não pega."""
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', clip, '-an', '-vf', f'scdet=threshold={limiar}',
                          '-f', 'null', '-'], capture_output=True, text=True, errors='replace')
    return [round(float(t), 2) for t in re.findall(r'lavfi\.scd\.time:\s*([\d.]+)', out.stderr)]


def conferir(clip, esperado=None, saida=None):
    import numpy as np
    esperado = esperado or {}
    info = sonda(clip)
    falhas, avisos = [], []
    q, fps = quadros_cinza(clip)
    if len(q) < 2:
        return {'arquivo': clip, 'info': info, 'falhas': ['menos de 2 quadros'], 'avisos': [], 'passou': False}
    lum = q.reshape(len(q), -1).mean(axis=1)
    dif = np.abs(np.diff(q.astype(np.int16), axis=0)).reshape(len(q) - 1, -1).mean(axis=1)
    med = float(np.median(dif))
    # primeiro quadro e escuro
    # cena escura com luz focada (14.5) tem média baixa e não é preta: o rosto ou a fresta continuam acesos
    apagado = (lum < 16) & ((q.reshape(len(q), -1) > 60).mean(axis=1) < 0.02)
    if apagado[0]:
        falhas.append('primeiro quadro preto (o feed mostra o 1º quadro: ele precisa ser a cena)')
    pretos = float(apagado.mean())
    if pretos > 0.15:
        avisos.append(f'{pretos:.0%} dos quadros quase pretos')
    # movimento e congelado
    parado = dif < 0.6
    maior, run = 0, 0
    for p in parado:
        run = run + 1 if p else 0
        maior = max(maior, run)
    if med < 0.6:
        (falhas if esperado.get('movimento', True) else avisos).append('o clipe quase não se mexe (movimento pedido não aconteceu?)')
    elif maior / fps >= 1.0:
        avisos.append(f'trecho congelado de {maior / fps:.1f} s')
    # corte que ninguém pediu
    limiar = max(30.0, 5 * med + 10)
    cortes = [round((i + 1) / fps, 2) for i, x in enumerate(dif) if x > limiar]
    cortes = sorted(cortes + [t for t in cortes_scdet(clip) if all(abs(t - c) > 0.2 for c in cortes)])
    if cortes:
        (falhas if esperado.get('tomada_unica') else avisos).append(f'corte ou salto em {cortes} s')
    # piscar de luz (mais de 3 trocas fortes por segundo)
    dl = np.diff(lum)
    fortes = np.where(np.abs(dl) > 12)[0]
    trocas = sum(1 for a, b in zip(fortes, fortes[1:]) if np.sign(dl[a]) != np.sign(dl[b]) and b - a <= fps / 3)
    if trocas >= 3:
        avisos.append(f'luz piscando ({trocas} trocas fortes): risco para quem tem fotossensibilidade')
    # o que foi pedido
    if esperado.get('duracao') and abs(info['duracao'] - float(esperado['duracao'])) > 0.6:
        avisos.append(f"duração {info['duracao']} s, pedida {esperado['duracao']} s")
    if esperado.get('formato') in TAMANHOS:
        w, h = TAMANHOS[esperado['formato']]
        if abs(info['largura'] / info['altura'] - w / h) > 0.02:
            falhas.append(f"formato {info['largura']}x{info['altura']}, pedido {esperado['formato']}")
    if esperado.get('som') and not info['som']:
        falhas.append('pediu som e o clipe veio mudo')
    if info['fps'] and info['fps'] < 20:
        avisos.append(f"{info['fps']} quadros por segundo: pode travar no celular")
    folha = None
    if saida:
        os.makedirs(saida, exist_ok=True)
        base = os.path.splitext(os.path.basename(clip))[0]
        folha = os.path.join(saida, base + '_folha.jpg')
        taxa = 9 / max(info['duracao'], 0.5)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clip, '-vf',
                        f'fps={taxa:.4f},scale=320:-2,tile=3x3:padding=4:color=white', '-frames:v', '1',
                        '-q:v', '4', folha], check=False)
        if not os.path.exists(folha):
            folha = None
    rel = {'arquivo': clip, 'info': info, 'movimento_mediano': round(med, 2), 'cortes': cortes,
           'quadros_pretos': round(pretos, 3), 'folha': folha, 'falhas': falhas, 'avisos': avisos,
           'passou': not falhas,
           'nota': 'A conferência por número só pega o técnico. A nota de 30 (6 critérios) é de quem olha a folha e o clipe.'}
    if saida:
        with open(os.path.join(saida, os.path.splitext(os.path.basename(clip))[0] + '_conferencia.json'), 'w',
                  encoding='utf-8') as f:
            json.dump(rel, f, ensure_ascii=False, indent=1)
    return rel


# ---------- caderno de lições ----------

def licao(modelo, receita, nota, texto, prova, caderno=CADERNO, data=None):
    data = data or datetime.date.today().isoformat()
    nota = int(nota)
    if not 6 <= nota <= 30:
        raise SystemExit('nota vai de 6 a 30 (6 critérios de 1 a 5)')
    if '->' not in texto and '→' not in texto:
        raise SystemExit('lição é causa -> efeito (ex.: "mão perto do rosto -> dedo derrete; mão apoiada fora do quadro")')
    linha = f'- {data} · {modelo} · {receita} · nota {nota}/30\n  LIÇÃO: {texto.strip()}\n  PROVA: {prova.strip()}\n'
    os.makedirs(os.path.dirname(caderno), exist_ok=True)
    novo = not os.path.exists(caderno)
    with open(caderno, 'a', encoding='utf-8') as f:
        if novo:
            f.write('# Caderno de lições do MORFEU\n\n')
        f.write(linha)
    return linha


def licoes(modelo=None, receita=None, caderno=CADERNO):
    if not os.path.exists(caderno):
        return []
    blocos = re.split(r'\n(?=- \d{4}-\d{2}-\d{2} · )', open(caderno, encoding='utf-8').read())
    saida = []
    for b in blocos:
        m = re.match(r'- (\d{4}-\d{2}-\d{2}) · ([^·]+) · ([^·]+) · ', b)
        if not m:
            continue
        mm, rr = m.group(2).strip(), m.group(3).strip()
        if modelo and mm not in (modelo, 'todos'):
            continue
        if receita and rr not in (receita, 'todas'):
            continue
        saida.append(b.strip())
    return saida


# ---------- juntar ----------

def juntar(clipes, saida, formato=None, trilha=None, sem_som=False):
    if not clipes:
        raise SystemExit('nenhum clipe para juntar')
    info0 = sonda(clipes[0])
    w, h = TAMANHOS.get(formato, (info0['largura'] - info0['largura'] % 2, info0['altura'] - info0['altura'] % 2))
    tmp = tempfile.mkdtemp(prefix='morfeu_juntar_')
    partes = []
    try:
        for i, c in enumerate(clipes):
            inf = sonda(c)
            p = os.path.join(tmp, f'{i:03d}.mp4')
            vf = (f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black,'
                  f'fps=30,format=yuv420p,setsar=1')
            cmd = ['ffmpeg', '-v', 'error', '-y', '-i', c]
            if not inf['som']:
                cmd += ['-f', 'lavfi', '-t', str(inf['duracao']), '-i', 'anullsrc=r=48000:cl=stereo']
                mapa = ['-map', '0:v:0', '-map', '1:a:0']
            else:
                mapa = ['-map', '0:v:0', '-map', '0:a:0']
            cmd += ['-vf', vf, *mapa, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac',
                    '-ar', '48000', '-ac', '2', '-shortest', p]
            subprocess.run(cmd, check=True)
            partes.append(p)
        lista = os.path.join(tmp, 'lista.txt')
        with open(lista, 'w') as f:
            f.writelines(f"file '{p}'\n" for p in partes)
        junto = os.path.join(tmp, 'junto.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-c', 'copy', junto],
                       check=True)
        if trilha:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', junto, '-i', trilha, '-map', '0:v', '-map', '1:a',
                            '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-shortest', saida],
                           check=True)
        elif sem_som:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', junto, '-an', '-c:v', 'copy', saida], check=True)
        else:
            shutil.copyfile(junto, saida)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return sonda(saida)


# ---------- teste do kit (sem rede, sem crédito) ----------

def testar():
    import numpy as np  # noqa: F401  (o conferir precisa)
    r = carregar()
    ok, ruins = 0, []

    def confere(cond, nome):
        nonlocal ok
        if cond:
            ok += 1
        else:
            ruins.append(nome)

    # 1. receitas: ids únicos e referências que existem
    for nome, lista in (('movimentos', r['camera']['movimentos']), ('efeitos', r['efeitos']['efeitos']),
                        ('modelos', r['modelos']['modelos'])):
        ids = [x['id'] for x in lista]
        confere(len(ids) == len(set(ids)), f'ids repetidos em {nome}')
    for m in r['camera']['movimentos']:
        confere(all(c in r['mov'] for c in m['combina_com']), f"combina_com de {m['id']}")
        confere(all(x in r['mod'] for x in m['modelos_bons']), f"modelos_bons de {m['id']}")
    for e in r['efeitos']['efeitos']:
        confere(e['camera'] in r['mov'], f"câmera do efeito {e['id']}")
        confere(all(x in r['mod'] for x in e['modelos']), f"modelos do efeito {e['id']}")
        confere(e['tipo'] in r['efeitos']['travas'], f"tipo do efeito {e['id']}")
    for e in r['emocoes']['emocoes']:
        confere(all(c in r['mov'] for c in e['camera'] + e['evitar']), f"câmera da emoção {e['id']}")
    # 2. montar cada efeito em cada modelo dele e cada movimento em cada modelo bom
    for e in r['efeitos']['efeitos']:
        for mid in e['modelos']:
            m = montar(r, {'sujeito': 'the woman in the photo', 'efeito': e['id'], 'modelo': mid})
            confere(not m['erros'], f"efeito {e['id']} em {mid}: {m['erros']}")
            confere(m['prompt'].endswith(r['efeitos']['cauda_negativa']), f"cauda do efeito {e['id']}")
    for mv in r['camera']['movimentos']:
        for mid in mv['modelos_bons']:
            m = montar(r, {'sujeito': 'a ceramic coffee mug on a wooden table', 'camera': mv['id'], 'modelo': mid})
            confere(not m['erros'], f"movimento {mv['id']} em {mid}: {m['erros']}")
            confere(m['creditos'] is not None, f"preço de {mid}")
    # 3. regras que precisam recusar
    m = montar(r, {'sujeito': 'x', 'camera': 'dolly-in,orbita-360,chicote'})
    confere(any('três' in x for x in m['erros']), 'três movimentos recusados')
    m = montar(r, {'sujeito': 'x', 'camera': 'crash-zoom-in,pan-lento', 'modelo': 'kling-v3'})
    confere(any('não combinam' in x for x in m['erros']), 'par que não combina recusado')
    m = montar(r, {'sujeito': 'x', 'camera': 'crash-zoom-in,pan-lento', 'tempos': '0-2,2-5', 'modelo': 'kling-v3'})
    confere(not m['erros'] and 'then' in m['prompt'], 'par em fases com --tempos')
    m = montar(r, {'sujeito': 'x', 'modelo': 'veo3-1', 'duracao': 12})
    confere(any('de 4 a 8' in x for x in m['erros']), 'duração fora do modelo recusada')
    m = montar(r, {'sujeito': 'x', 'modelo': 'kling-4-flash', 'fim': True, 'foto': True})
    confere(any('quadro final' in x for x in m['erros']), 'quadro final sem suporte recusado')
    m = montar(r, {'sujeito': 'x', 'modelo': 'vivix-w1', 'fala': 'Olha só o que chegou hoje aqui'})
    confere(any('fala com boca' in x for x in m['erros']), 'fala em modelo sem som recusada')
    m = montar(r, {'sujeito': 'a young woman', 'modelo': 'veo3-1', 'fala': 'Olha só o que chegou hoje aqui',
                   'camera': 'parada'})
    confere(not m['erros'] and '"Olha só o que chegou hoje aqui."' in m['prompt'] and 'Audio:' in m['prompt'], 'fala no Veo')
    m = montar(r, {'sujeito': 'x', 'modelo': 'byte-plus-seedance-2', 'duracao': 7})
    confere(any('seguras' in x for x in m['avisos']), 'duração insegura do Seedance avisada')
    m = montar(r, {'sujeito': 'x', 'modelo': 'pixverseV6', 'foto': True, 'tipo': 'produto', 'camera': 'prato-giratorio'})
    confere(m['prompt'].startswith('Keep the exact same product') and 'aspectRatio' not in m['params'],
            'trava de produto e PixVerse sem formato')
    m = montar(r, {'sujeito': 'x', 'modelo': 'vivix-w1', 'duracao': 8, 'resolucao': '720p'})
    confere(m['creditos'] == 40, 'preço por segundo do Vivix (5 x 8 = 40)')
    m = montar(r, {'sujeito': 'x', 'modelo': 'minimax-h3-swift', 'duracao': 5, 'resolucao': '480p'})
    confere(m['creditos'] == 40 and m['params'].get('enhancePrompt') is False, 'MiniMax 480p 5 s = 40, sem reescrever')
    m = montar(r, {'sujeito': 'a barista', 'modelo': 'byte-plus-seedance-2-mini', 'camera': 'mao-livre',
                   'blocos': '0-4: the barista smiles at the camera | 4-8: close on the hands pouring milk'})
    confere(not m['erros'] and '[00:00-00:04]' in m['prompt'] and m['duracao'] == 8, f"blocos no Seedance ({m['erros']})")
    m = montar(r, {'sujeito': 'x', 'modelo': 'vivix-w1', 'blocos': '0-4: a | 4-8: b'})
    confere(any('várias tomadas' in x for x in m['erros']), 'blocos em modelo de uma tomada recusados')
    m = montar(r, {'sujeito': 'a matte black 3D-printed lamp', 'modelo': 'vivix-w1', 'foto': True, 'tipo': 'produto',
                   'camera': 'micro-aproximacao'})
    confere('3D-printed' in m['prompt'] and m['prompt'].count('3D-printed lamp') == 1, 'sujeito sem repetir e sem perder maiúscula')
    m = montar(r, {'sujeito': 'x', 'modelo': 'kling-v3', 'formato': '4:5'})
    confere(any('4:5' in x for x in m['erros']), 'formato que o modelo não faz recusado')
    m = montar(r, {'sujeito': 'x', 'modelo': 'kling-v3', 'duracao': 20, 'anuncio': True})
    confere(any('15 s' in x for x in m['erros']), 'anúncio acima de 15 s recusado')
    velho, _ = preco_velho(r, datetime.date.fromisoformat(r['modelos']['data_precos']) + datetime.timedelta(days=15))
    confere(velho, 'preço de 15 dias marcado [VELHO]')
    tmp = tempfile.mkdtemp(prefix='morfeu_teste_')
    try:
        # 4. plano soma UM número e respeita o teto
        pl = {'titulo': 'teste', 'formato': '9:16', 'teto': 100, 'anuncio': True,
              'tomadas': [{'nome': 'gancho', 'sujeito': 'x', 'modelo': 'vivix-w1', 'duracao': 5, 'camera': 'crash-zoom-in'},
                          {'nome': 'meio', 'sujeito': 'x', 'modelo': 'minimax-h3-swift', 'duracao': 5, 'resolucao': '480p',
                           'camera': 'parada'},
                          {'nome': 'fim', 'sujeito': 'x', 'modelo': 'vivix-w1', 'duracao': 5, 'camera': 'micro-aproximacao'}]}
        cam = os.path.join(tmp, 'plano.json')
        json.dump(pl, open(cam, 'w'))
        p = plano(r, cam)
        confere(p['total_creditos'] == 25 + 40 + 25 and p['cabe_no_teto'] and not p['erros'], f"plano soma 90 ({p['total_creditos']})")
        p = plano(r, cam, teto=80)
        confere(not p['cabe_no_teto'], 'plano acima do teto marcado')
        pl['tomadas'].append({'sujeito': 'x', 'modelo': 'vivix-w1', 'duracao': 5})
        json.dump(pl, open(cam, 'w'))
        p = plano(r, cam)
        confere(any('15 s' in e for e in p['erros']), 'anúncio de 20 s somados recusado')
        # 5. clipes sintéticos para o conferidor
        ff = ['ffmpeg', '-v', 'error', '-y']
        mov = os.path.join(tmp, 'movendo.mp4')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'testsrc2=s=360x640:r=24:d=5', '-f', 'lavfi', '-i',
                             'sine=f=440:d=5', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p',
                             '-c:a', 'aac', '-shortest', mov], check=True)
        preto = os.path.join(tmp, 'comeca_preto.mp4')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'color=black:s=360x640:r=24:d=1', '-f', 'lavfi', '-i',
                             'testsrc2=s=360x640:r=24:d=3', '-filter_complex', '[0:v][1:v]concat=n=2:v=1[v]', '-map',
                             '[v]', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', preto], check=True)
        parado = os.path.join(tmp, 'parado.mp4')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'smptebars=s=360x640:r=24:d=4', '-c:v', 'libx264', '-preset',
                             'ultrafast', '-pix_fmt', 'yuv420p', parado], check=True)
        corte = os.path.join(tmp, 'corte.mp4')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'testsrc2=s=360x640:r=24:d=2', '-f', 'lavfi', '-i',
                             'testsrc=s=360x640:r=24:d=2', '-filter_complex',
                             '[0:v]setsar=1[a];[1:v]setsar=1,negate[b];[a][b]concat=n=2:v=1[v]', '-map', '[v]',
                             '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', corte], check=True)
        c = conferir(mov, {'duracao': 5, 'formato': '9:16', 'som': True, 'tomada_unica': True}, os.path.join(tmp, 'conf'))
        confere(c['passou'] and c['info']['som'] and abs(c['info']['duracao'] - 5) < 0.2, f"clipe bom passa ({c['falhas']})")
        confere(c['folha'] and os.path.getsize(c['folha']) > 5000, 'folha de contato 3x3 gravada')
        c = conferir(preto, {})
        confere(any('primeiro quadro preto' in x for x in c['falhas']), 'primeiro quadro preto pego')
        foco = os.path.join(tmp, 'luz_focada.mp4')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'color=black:s=360x640:r=24:d=3', '-f', 'lavfi', '-i',
                             'testsrc2=s=90x90:r=24:d=3', '-filter_complex', '[0:v][1:v]overlay=130:200[v]', '-map', '[v]',
                             '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', foco], check=True)
        c = conferir(foco, {})
        confere(not any('preto' in x for x in c['falhas'] + c['avisos']), f"luz focada não é quadro preto ({c['falhas']})")
        c = conferir(parado, {})
        confere(any('não se mexe' in x for x in c['falhas']), 'clipe parado pego')
        c = conferir(corte, {'tomada_unica': True})
        confere(any('corte' in x for x in c['falhas']), f"corte pego ({c['cortes']}, mediana {c['movimento_mediano']})")
        # corte entre duas cenas da mesma paleta: a diferença média não pega, o scdet pega
        irmas = os.path.join(tmp, 'mesma_paleta.mp4')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'testsrc2=s=360x640:r=24:d=2', '-f', 'lavfi', '-i',
                             'testsrc2=s=360x640:r=24:d=2', '-filter_complex',
                             '[1:v]hflip,vflip[b];[0:v][b]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264',
                             '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', irmas], check=True)
        c = conferir(irmas, {'tomada_unica': True})
        confere(len(c['cortes']) == 1 and abs(c['cortes'][0] - 2) < 0.2, f"corte entre cenas parecidas pego uma vez só ({c['cortes']})")
        confere(cortes_scdet(mov) == [], f'scdet não inventa corte em tomada única ({cortes_scdet(mov)})')
        c = conferir(mov, {'formato': '16:9'})
        confere(any('formato' in x for x in c['falhas']), 'formato errado pego')
        c = conferir(parado, {'som': True})
        confere(any('mudo' in x for x in c['falhas']), 'clipe mudo pego')
        # 6. juntar normaliza e soma a duração
        final = os.path.join(tmp, 'final.mp4')
        inf = juntar([mov, parado], final, '9:16')
        confere(abs(inf['duracao'] - 9) < 0.3 and inf['som'] and (inf['largura'], inf['altura']) == (1080, 1920),
                f"juntar 5 + 4 s em 1080x1920 ({inf})")
        trilha = os.path.join(tmp, 'trilha.wav')
        subprocess.run(ff + ['-f', 'lavfi', '-i', 'sine=f=220:d=12', trilha], check=True)
        inf = juntar([mov, parado], os.path.join(tmp, 'final_trilha.mp4'), '9:16', trilha=trilha)
        confere(abs(inf['duracao'] - 9) < 0.4 and inf['som'], 'juntar com trilha corta no fim do vídeo')
        # 7. caderno
        cad = os.path.join(tmp, 'LICOES.md')
        licao('vivix-w1', 'crash-zoom-in', 21, 'zoom rápido em 5 s -> rosto borra; 8 s e "smooth"', 'teste', cad, '2026-12-21')
        licao('kling-v3', 'pegar-fogo', 25, 'fogo perto do rosto -> pele parece queimar; fogo nas bordas da roupa', 'teste',
              cad, '2026-12-21')
        confere(len(licoes(caderno=cad)) == 2 and len(licoes('kling-v3', caderno=cad)) == 1, 'caderno grava e filtra')
        try:
            licao('x', 'y', 40, 'a -> b', 'p', cad)
            confere(False, 'nota fora de 6-30 recusada')
        except SystemExit:
            confere(True, '')
        try:
            licao('x', 'y', 20, 'sem causa e efeito', 'p', cad)
            confere(False, 'lição sem causa -> efeito recusada')
        except SystemExit:
            confere(True, '')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f'{ok + len(ruins)} conferências, {len(ruins)} falhas')
    for x in ruins:
        print('FALHA ' + x)
    return 0 if not ruins else 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--testar':
        sys.exit(testar())
    ap = argparse.ArgumentParser(description='Kit do MORFEU (vídeo com IA). Não gera nem gasta crédito.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('receitas'); s.add_argument('qual', nargs='?', default='')
    s = sub.add_parser('ver'); s.add_argument('id')
    s = sub.add_parser('sugerir'); s.add_argument('--emocao'); s.add_argument('--genero')
    s = sub.add_parser('montar')
    for o in ('sujeito', 'efeito', 'camera', 'tempos', 'blocos', 'modelo', 'acao', 'cena', 'estilo', 'luz', 'plano', 'angulo',
              'lente', 'formato', 'resolucao', 'modo', 'tipo', 'som', 'fala', 'idioma', 'evitar'):
        s.add_argument('--' + o)
    s.add_argument('--duracao', type=float)
    for o in ('foto', 'fim', 'sem-som', 'foco', 'rascunho', 'anuncio', 'json'):
        s.add_argument('--' + o, action='store_true')
    s = sub.add_parser('plano'); s.add_argument('arquivo'); s.add_argument('--teto', type=int); s.add_argument('--saida')
    s.add_argument('--json', action='store_true')
    s = sub.add_parser('conferir'); s.add_argument('clipe'); s.add_argument('--duracao', type=float)
    s.add_argument('--formato'); s.add_argument('--som', action='store_true'); s.add_argument('--tomada-unica', action='store_true')
    s.add_argument('--parado', action='store_true', help='clipe parado de propósito'); s.add_argument('--saida')
    s.add_argument('--json', action='store_true')
    s = sub.add_parser('licao')
    for o in ('modelo', 'receita', 'licao', 'prova'):
        s.add_argument('--' + o, required=True)
    s.add_argument('--nota', type=int, required=True); s.add_argument('--caderno', default=CADERNO)
    s = sub.add_parser('licoes'); s.add_argument('--modelo'); s.add_argument('--receita'); s.add_argument('--caderno', default=CADERNO)
    s = sub.add_parser('juntar'); s.add_argument('clipes', nargs='+'); s.add_argument('--saida', required=True)
    s.add_argument('--formato'); s.add_argument('--trilha'); s.add_argument('--sem-som', action='store_true')
    a = ap.parse_args()
    r = carregar()
    if a.cmd == 'receitas':
        if a.qual in ('', 'camera'):
            print('CÂMERA: ' + ', '.join(r['mov']))
        if a.qual in ('', 'efeitos'):
            print('EFEITOS: ' + ', '.join(f"{e['id']} ({e['categoria']})" for e in r['efeitos']['efeitos']))
        if a.qual in ('', 'modelos'):
            for m in r['modelos']['modelos']:
                print(f"MODELO {m['id']}: {m['uso']}")
        if a.qual in ('', 'emocoes'):
            print('EMOÇÕES: ' + ', '.join(r['emo']) + '\nGÊNEROS: ' + ', '.join(r['gen']))
        velho, dias = preco_velho(r)
        print(f"preços de {r['modelos']['data_precos']}" + (f' [VELHO, {dias} dias]' if velho else ''))
    elif a.cmd == 'ver':
        for k in ('mov', 'efe', 'mod', 'img', 'emo', 'gen', 'ang', 'pla'):
            if a.id in r[k]:
                print(json.dumps(r[k][a.id], ensure_ascii=False, indent=1))
                break
        else:
            sys.exit(f'não achei {a.id}')
    elif a.cmd == 'sugerir':
        x = r['emo'].get(a.emocao) if a.emocao else r['gen'].get(a.genero)
        if not x:
            sys.exit('emoção ou gênero desconhecido: ' + ', '.join(list(r['emo']) + list(r['gen'])))
        print(json.dumps(x, ensure_ascii=False, indent=1))
    elif a.cmd == 'montar':
        m = montar(r, vars(a))
        print(json.dumps(m, ensure_ascii=False, indent=1)) if a.json else imprimir_montagem(m)
        sys.exit(1 if m['erros'] else 0)
    elif a.cmd == 'plano':
        p = plano(r, a.arquivo, a.teto, a.saida)
        if a.json:
            print(json.dumps(p, ensure_ascii=False, indent=1))
        else:
            for t in p['tomadas']:
                print(f"{t['n']}. {t['nome']}: {t.get('modelo')} {t.get('duracao')} s -> {t.get('creditos')} créditos")
            print(f"TOTAL {p['total_creditos']} créditos, {p['duracao_total']} s"
                  + (f" (teto {p['teto']}: {'cabe' if p['cabe_no_teto'] else 'PASSA DO TETO'})" if p['teto'] is not None else ''))
            if p['sem_preco']:
                print(f"sem preço: tomadas {p['sem_preco']} (confirme com openart_model_cost antes do OK)")
            for e in p['erros']:
                print('ERRO  ' + e)
        sys.exit(1 if p['erros'] or not p['cabe_no_teto'] else 0)
    elif a.cmd == 'conferir':
        esp = {'duracao': a.duracao, 'formato': a.formato, 'som': a.som, 'tomada_unica': a.tomada_unica,
               'movimento': not a.parado}
        c = conferir(a.clipe, esp, a.saida)
        if a.json:
            print(json.dumps(c, ensure_ascii=False, indent=1))
        else:
            i = c['info']
            print(f"{a.clipe}: {i['largura']}x{i['altura']} · {i['duracao']} s · {i['fps']} fps · "
                  f"{'com som' if i['som'] else 'mudo'} · movimento {c['movimento_mediano']}")
            for x in c['falhas']:
                print('FALHA ' + x)
            for x in c['avisos']:
                print('AVISO ' + x)
            if c['folha']:
                print('folha de contato: ' + c['folha'])
            print('passou na conferência técnica' if c['passou'] else 'não passou')
        sys.exit(0 if c['passou'] else 1)
    elif a.cmd == 'licao':
        print(licao(a.modelo, a.receita, a.nota, a.licao, a.prova, a.caderno), end='')
    elif a.cmd == 'licoes':
        for b in licoes(a.modelo, a.receita, a.caderno):
            print(b)
    elif a.cmd == 'juntar':
        i = juntar(a.clipes, a.saida, a.formato, a.trilha, a.sem_som)
        print(f"{a.saida}: {i['largura']}x{i['altura']} · {i['duracao']} s · {'com som' if i['som'] else 'mudo'}")


if __name__ == '__main__':
    main()
