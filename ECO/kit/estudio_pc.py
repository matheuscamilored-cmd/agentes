#!/usr/bin/env python3
"""ECO no PC (v1.2, 30/12/2026): fala pelo Estúdio de Voz do Matheus (D:\\Estudio de Voz, painel em 127.0.0.1:8897).
Só biblioteca padrão, sem rede para fora e sem mexer no programa dele: usa a mesma porta que a tela usa.

  python estudio_pc.py vozes
  python estudio_pc.py guardar <id> <ref.wav> <ficha.json>          põe uma voz inventada na lista do Estúdio
  python estudio_pc.py vigia                                        mede o PC: folgado ou lento
  python estudio_pc.py falar <id> <roteiro.txt> [--motor chatterbox|qwen] [--tomadas 2] [--saida pasta] [--emocao 0.5]
        prepara o roteiro com o eco.py (número, moeda, sigla, pausa, blocos de ideia), pede cada fala, confere as palavras, mede o sotaque e grava tomadas.json e escolhas.json.
        Antes de cada fala olha o PC. Lento em duas medidas seguidas: para e deixa o resto em falta_kaggle.json.
  python estudio_pc.py medir <pasta>                                confere e escolhe de novo as tomadas de uma pasta já gravada
"""
import ctypes, json, os, re, shutil, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path
RAIZ = Path(os.environ.get('ESTUDIO_DE_VOZ', r'D:\Estudio de Voz')); URL = os.environ.get('ESTUDIO_URL', 'http://127.0.0.1:8897')


def chama(rota, dados=None, espera=15):
    r = urllib.request.Request(URL + '/api/' + rota, None if dados is None else json.dumps(dados).encode('utf-8'), {'X-Estudio': '1', 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=espera) as f:
            return json.loads(f.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        raise SystemExit('O Estúdio recusou: ' + json.loads(e.read().decode('utf-8')).get('erro', str(e)))


CPU_MAX, RAM_MIN = 85, 1.5      # acima de 85% do processador ou abaixo de 1,5 GB livres, o PC de 16 GB começa a travar


def vigia(espera=3):
    """Mede processador e memória livre pelo próprio Windows. Devolve {'cpu', 'ram', 'lento', 'por'}."""
    def tempos():
        v = [ctypes.c_ulonglong() for _ in range(3)]; ctypes.windll.kernel32.GetSystemTimes(*[ctypes.byref(x) for x in v]); return [x.value for x in v]
    class M(ctypes.Structure):
        _fields_ = [('n', ctypes.c_ulong), ('uso', ctypes.c_ulong)] + [(c, ctypes.c_ulonglong) for c in ('total', 'livre', 'a', 'b', 'c', 'd', 'e')]
    a = tempos(); time.sleep(espera); b = tempos(); parado, tudo = b[0] - a[0], (b[1] - a[1]) + (b[2] - a[2])
    m = M(); m.n = ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    cpu, ram = round(100 * (1 - parado / max(1, tudo))), round(m.livre / 2 ** 30, 1)
    por = [p for p, c in (('processador em %d%%' % cpu, cpu > CPU_MAX), ('só %.1f GB de memória livre' % ram, ram < RAM_MIN)) if c]
    return {'cpu': cpu, 'ram': ram, 'lento': bool(por), 'por': por}


def lento():
    """Um pico não conta: só vale lento em duas medidas, com 10 s entre elas."""
    v = vigia()
    if v['lento']:
        time.sleep(10); v = vigia()
    return v


def liga():
    """Se o painel estiver fechado, abre sem janela; ele se fecha sozinho depois de 7 minutos parado."""
    for k in range(20):
        try:
            return chama('estado', espera=5)
        except (OSError, SystemExit):
            if k == 0:
                py = json.loads((RAIZ / 'programa' / 'caminhos.json').read_text(encoding='utf-8'))['python']
                subprocess.Popen([py, str(RAIZ / 'programa' / 'estudio.py'), '--sem-janela'], creationflags=0x08000008 if os.name == 'nt' else 0)
            time.sleep(1.5)
    raise SystemExit('O Estúdio de Voz não abriu.')


def guardar(ident, ref, ficha):
    if not re.fullmatch(r'[a-z0-9-]{3,40}', ident):
        raise SystemExit('id só com letra minúscula, número e traço')
    f = json.loads(Path(ficha).read_text(encoding='utf-8')); d = RAIZ / 'vozes' / ident
    if d.exists():
        raise SystemExit('já existe uma voz com esse id: ' + str(d))
    falta = [c for c in ('nome', 'genero', 'uso', 'descricao', 'instrucao', 'texto') if not f.get(c)]
    if falta:
        raise SystemExit('falta na ficha: ' + ', '.join(falta))
    d.mkdir(parents=True); shutil.copy(ref, d / 'ref.wav')
    (d / 'voz.json').write_text(json.dumps(dict(f, id=ident, criada=time.strftime('%Y-%m-%d %H:%M')), ensure_ascii=False, indent=1), encoding='utf-8'); print('guardada:', f['nome'], '->', d)


def falar(ident, roteiro, motor='chatterbox', tomadas=2, saida='.', emocao=None):
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import eco
    voz = next((v for v in liga()['vozes'] if v['id'] == ident), None)
    if not voz:
        raise SystemExit('voz que o Estúdio não tem: ' + ident)
    plano = eco.preparar(Path(roteiro).read_text(encoding='utf-8'), 'qwen3' if motor == 'qwen' else 'chatterbox', eco._carregar('pronuncia.json'), juntar_ate=170)
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True); T, falta = [], []
    for a in plano['avisos']:
        print('aviso:', a)
    for f in plano['falas']:
        for k in range(1, tomadas + 1):
            v = {'lento': True} if falta else lento()
            if v['lento']:
                if not falta:
                    print('PC lento (%s): parei aqui, o resto vai para o Kaggle' % ', '.join(v['por']), flush=True)
                falta.append({'frase': f['i'], 'tomada': k, 'texto': f['texto'], 'voz': ident, 'motor': motor}); continue
            t = time.time(); nome = 'eco %02d %d %d' % (f['i'], k, int(t) % 100000)
            chama('falar', {'voz': ident, 'texto': f['texto'], 'motor': motor, 'nome': nome, 'emocao': f['params'].get('exaggeration', 0.5) if emocao is None else emocao})
            while True:
                time.sleep(2); e = chama('estado')
                if e.get('erro'):
                    raise SystemExit('O Estúdio parou: ' + e['erro'])
                a = next((x for x in e['audios'] if x['nome'] == nome), None)
                if a:
                    break
                if time.time() - t > 900:
                    raise SystemExit('passou de 15 minutos numa fala só')
            arq = saida / ('f%02d_t%d.wav' % (f['i'], k)); shutil.copy(RAIZ / 'audios' / a['arquivo'], arq)
            T.append({'frase': f['i'], 'arquivo': str(arq), 'texto': f['texto'], 'dur': a['dur'], 'dur_esperada': f['segundos_esperados'], 'pausa_depois': f['pausa_depois'], 'pausas_soltas': eco.pausas_soltas(str(arq), f['texto'])[0], 'levou': round(time.time() - t, 1)})
            print('fala %d, tomada %d: %.1f s de voz em %.0f s' % (f['i'], k, a['dur'], T[-1]['levou']), flush=True)
    grava = lambda n, d: (saida / n).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    grava('tomadas.json', T)
    if falta:
        grava('falta_kaggle.json', falta)
    if T:
        medir(saida)


def onda16k(arquivo):
    """O .wav de 16 bits do Estúdio em 16 kHz, sem passar pelo PyAV (versão nova dele quebra o faster-whisper: "metadata_errors")."""
    import numpy as np, wave
    with wave.open(str(arquivo), 'rb') as w:
        sr, c, b = w.getframerate(), w.getnchannels(), w.getsampwidth(); x = w.readframes(w.getnframes())
    if b != 2:
        raise ValueError('esperava .wav de 16 bits: %s' % arquivo)
    x = np.frombuffer(x, '<i2').astype('float32').reshape(-1, c).mean(1) / 32768
    if sr > 16000:                                                       # tira o que passa de 8 kHz antes de reduzir
        k = np.sinc(np.arange(-32, 33) * 16000 / sr) * np.hamming(65); x = np.convolve(x, k / k.sum(), 'same')
    n = int(len(x) * 16000 / sr); return np.interp(np.arange(n) * sr / 16000, np.arange(len(x)), x).astype('float32')


def medir(saida):
    """Palavras (faster-whisper small, no processador), sotaque e escolha. O que faltar instalado é avisado, não inventado."""
    aqui = Path(__file__).resolve().parent; sys.path.insert(0, str(aqui)); import eco
    saida = Path(saida); J = saida / 'tomadas.json'; T = json.loads(J.read_text(encoding='utf-8'))
    try:
        if os.name == 'nt' and lento()['lento']:
            raise RuntimeError('PC lento agora; rode "medir" nesta pasta quando ele folgar')
        from faster_whisper import WhisperModel
        M = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=3); D = eco._carregar('pronuncia.json')
        for t in T:
            t['ouvido'] = ' '.join(x.text.strip() for x in M.transcribe(onda16k(t['arquivo']), language='pt', beam_size=5)[0]); t.update(eco.conferir(t['texto'], t['ouvido'], D))
        J.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding='utf-8'); print('palavras conferidas')
    except Exception as e:
        print('palavras NÃO conferidas:', str(e)[:200])
    if (aqui.parent / 'modelos' / 'sotaque' / 'model.safetensors').exists() and any(t.get('sotaque') is None for t in T):
        py = json.loads((RAIZ / 'programa' / 'caminhos.json').read_text(encoding='utf-8'))['python']
        r = subprocess.run([py, str(aqui / 'sotaque.py'), '--json', str(J)], capture_output=True, text=True)
        print('sotaque medido' if r.returncode == 0 else 'sotaque não medido: ' + r.stderr[-300:])
        T = json.loads(J.read_text(encoding='utf-8'))
    E = eco.escolher(T); (saida / 'escolhas.json').write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding='utf-8')
    for e in E:
        t = next(t for t in T if t['arquivo'] == e['arquivo'])
        print('fala %d: %s, nota %d, palavras erradas %s, sotaque %s%s' % (e['frase'], Path(e['arquivo']).name, e['nota'], '%.0f%%' % (100 * t['wer']) if 'wer' in t else '?', t.get('sotaque'), '' if e['passou'] else ' REFAZER: ' + '; '.join(e['motivos'])))


if __name__ == '__main__':
    a = sys.argv[1:]
    def opc(n, p):
        if n in a:
            i = a.index(n); v = a[i + 1]; del a[i:i + 2]; return v
        return p
    motor, tomadas, saida, emocao = opc('--motor', 'chatterbox'), int(opc('--tomadas', 2)), opc('--saida', 'saida'), opc('--emocao', None)
    if a[:1] == ['vozes']:
        for v in liga()['vozes']:
            print('%-22s %-22s %s' % (v['id'], v['nome'], v.get('uso', '')))
    elif a[:1] == ['vigia']:
        v = vigia(); print('processador %d%%, memória livre %.1f GB: %s' % (v['cpu'], v['ram'], 'LENTO, usar o Kaggle' if v['lento'] else 'folgado'))
    elif a[:1] == ['guardar'] and len(a) == 4:
        guardar(*a[1:])
    elif a[:1] == ['falar'] and len(a) == 3:
        falar(a[1], a[2], motor, tomadas, saida, None if emocao is None else float(emocao))
    elif a[:1] == ['medir'] and len(a) == 2:
        medir(a[1])
    else:
        print(__doc__)
