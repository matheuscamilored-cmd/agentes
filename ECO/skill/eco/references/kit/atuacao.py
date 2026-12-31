#!/usr/bin/env python3
"""ECO: atuação da voz, por número (ECO v1.3, seção 9.2). Pede numpy e o ffmpeg; sem rede.

  python3 atuacao.py medir a.wav [b.wav ...]          uma linha por arquivo
  python3 atuacao.py medir fala.wav --texto "Eu seguro ela. Corre."     acrescenta sílabas por segundo
  python3 atuacao.py sussurro fala.wav                sussurro | duvida | fala normal (sai com 1 se não for sussurro)
  python3 atuacao.py contra neutra.wav fala.wav [...] quanto cada tomada se afasta da fala neutra da MESMA voz
  python3 atuacao.py --testar

Sussurro é ar: a corda vocal não vibra. 'corda' é a parte da fala em que ela vibra com força. Medido em 31/12/2026: em 16 sussurros
de gente (banco CC0), 13 ficaram em 0,25 ou menos e o mais alto deu 0,41; em 33 áudios gerados na casa, 32 deram 0,45 ou mais e um
grito deu 0,38. A fala que o Matheus reprovou por "parece alguém falando normal", feita com uma voz chamada "sussurro", deu 0,75.
Só o sussurro tem piso. Tom, melodia e ritmo mostram diferença entre tomadas; nenhum número diz se a emoção convence: isso é do ouvido.
"""
import re
import subprocess
import sys

import numpy as np

SR = 16000
SUSSURRO, NORMAL = 0.25, 0.45


def ler(arquivo):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(arquivo), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    if p.returncode or not p.stdout:
        raise SystemExit('não consegui ler %s: %s' % (arquivo, p.stderr.decode('utf-8', 'replace').strip()[:200]))
    return np.frombuffer(p.stdout, '<f4').astype(float)


def silabas(texto):
    return len(re.findall(r'[aeiouáéíóúâêôãõàüy]+', texto.lower()))


def medir(x, texto=''):
    n, h, N = int(.04 * SR), int(.01 * SR), 2048
    if len(x) < 5 * n:
        raise SystemExit('áudio curto demais para medir (menos de 0,2 s)')
    q = np.lib.stride_tricks.sliding_window_view(x - x.mean(), n)[::h]
    q = q - q.mean(1, keepdims=True)
    db = 20 * np.log10(np.sqrt((q ** 2).mean(1)) + 1e-9)
    ativo = db > np.percentile(db, 97) - 30
    w = np.hanning(n)
    ac = np.fft.irfft(np.abs(np.fft.rfft(q * w, N)) ** 2)[:, :n]
    ww = np.fft.irfft(np.abs(np.fft.rfft(w, N)) ** 2)[:n]
    a = ac / (ac[:, :1] + 1e-12) / (ww / ww[0] + 1e-9)
    lo, hi = SR // 900, SR // 70
    p = a[:, lo:hi]
    forte = ativo & (p.max(1) > .8)
    r = {'corda': round(float(forte.sum() / ativo.sum()), 2), 'tom_hz': None, 'melodia_st': None,
         'volume_db': round(float(np.percentile(db[ativo], 90) - np.percentile(db[ativo], 10)), 1),
         'fala_s': round(float(ativo.sum() * .01), 2)}
    if forte.sum() >= 10 and r['corda'] > SUSSURRO:   # sussurro não tem tom
        f0 = SR / (lo + p[forte].argmax(1))
        m = np.median(f0)
        st = 12 * np.log2(f0 / m)
        st = st[np.abs(st) < 9]                       # fora disso é quase sempre erro de oitava
        r['tom_hz'] = round(float(m)); r['melodia_st'] = round(float(np.percentile(st, 90) - np.percentile(st, 10)), 1)
    if texto:
        r['silabas_s'] = round(silabas(texto) / r['fala_s'], 1)
    r['sussurro'] = 'sussurro' if r['corda'] <= SUSSURRO else 'fala normal' if r['corda'] >= NORMAL else 'duvida'
    return r


def contra(neutra, tomada):
    d = {'corda': round(tomada['corda'] - neutra['corda'], 2)}
    if neutra['tom_hz'] and tomada['tom_hz']:
        d['tom_st'] = round(float(12 * np.log2(tomada['tom_hz'] / neutra['tom_hz'])), 1)
        d['melodia_st'] = round(tomada['melodia_st'] - neutra['melodia_st'], 1)
    d['volume_db'] = round(tomada['volume_db'] - neutra['volume_db'], 1)
    return d


def testar():
    g = np.random.default_rng(7); t = np.arange(SR * 2) / SR; falhas = 0

    def ok(cond, nome):
        nonlocal falhas
        falhas += not cond; print(('ok    ' if cond else 'FALHA ') + nome)

    env = .5 + .5 * np.sin(2 * np.pi * 3 * t) ** 2
    voz = lambda f: env * sum(np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR * k) / k for k in range(1, 8))
    ar = env * g.normal(size=len(t))
    a, b, c = medir(voz(200.)), medir(ar), medir(voz(200 * 2 ** (np.sin(2 * np.pi * t) * 4 / 12)))
    ok(a['sussurro'] == 'fala normal' and abs(a['tom_hz'] - 200) < 6, 'voz de 200 Hz é fala normal, com o tom certo')
    ok(b['sussurro'] == 'sussurro', 'ar puro é sussurro')
    ok(a['melodia_st'] < 1 < 4 < c['melodia_st'], 'voz reta sem melodia, voz que sobe e desce com melodia')
    ok(abs(contra(a, medir(voz(400.)))['tom_st'] - 12) < 1, 'uma oitava acima dá 12 semitons')
    ok(medir(voz(100.))['tom_hz'] in range(95, 106), 'voz grave de 100 Hz')
    ok(silabas('Eu seguro ela. Corre.') == 8, 'conta as sílabas pelo grupo de vogais')
    print('%d falha(s)' % falhas)
    return 1 if falhas else 0


if __name__ == '__main__':
    A = sys.argv[1:]
    if A == ['--testar']:
        sys.exit(testar())
    texto = ''
    if '--texto' in A:
        i = A.index('--texto'); texto = A[i + 1]; del A[i:i + 2]
    if len(A) < 2 or A[0] not in ('medir', 'sussurro', 'contra') or (A[0] == 'contra' and len(A) < 3):
        sys.exit(__doc__)
    linha = lambda f, d: print(f + '  ' + '  '.join('%s=%s' % kv for kv in d.items()))
    if A[0] == 'contra':
        base = medir(ler(A[1])); linha(A[1], base)
        for f in A[2:]:
            linha(f, contra(base, medir(ler(f))))
    else:
        R = [(f, medir(ler(f), texto)) for f in A[1:]]
        for f, d in R:
            linha(f, d if A[0] == 'medir' else {'corda': d['corda'], 'leitura': d['sussurro']})
        if A[0] == 'sussurro' and any(d['sussurro'] != 'sussurro' for _, d in R):
            sys.exit(1)
