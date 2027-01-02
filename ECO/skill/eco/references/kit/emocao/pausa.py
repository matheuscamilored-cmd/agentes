#!/usr/bin/env python3
"""pausa.py receita.json SAIDA.wav   |   pausa.py --testar

Medo e suspense aprovados de ouvido em 02/01/2027 (ECO 9.2.5 e 9.2.6). Recorta a fala em trechos e refaz a pausa,
o ritmo, o tom e o volume de cada um. Não põe som nenhum: nem suspiro, nem ofego.

{"voz": "tomada.wav", "lufs": -19, "trechos": [
  {"de": 0.8, "ate": 1.7, "ritmo": 0.93, "tom": -1, "ganho": -1, "treme": 0.3, "pausa": 0.9, "fmin": 60, "fmax": 650}]}

de, ate  segundos na tomada          ritmo  abaixo de 1 = mais devagar      tom  semitons (negativo = mais grave)
ganho    dB                          treme  tremor em semitons (0,2 a 0,5)  pausa  silêncio depois, em segundos
fmin, fmax  faixa da voz: narrador grave 50 e 300; mulher jovem 140 e 750

Pede numpy, soundfile, praat-parselmouth (GPL: roda como programa separado) e o ffmpeg.
"""
import json, os, subprocess, sys, tempfile

SR = 48000


def ler(caminho):
    import numpy as np
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', caminho, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, 'float32').astype('float64')


def trecho(y, t):
    """ritmo, tom e tremor de um pedaço, pela voz da própria pessoa (Praat, overlap-add)"""
    import numpy as np
    import parselmouth as pm
    from parselmouth.praat import call
    r, s, treme = t.get('ritmo', 1), t.get('tom', 0), t.get('treme', 0)
    if r != 1 or s or treme:
        m = call(pm.Sound(y, SR), 'To Manipulation', .01, t.get('fmin', 60), t.get('fmax', 650))
        if s or treme:
            p = call(m, 'Extract pitch tier')
            n = call(p, 'Get number of points')
            pontos = [(call(p, 'Get time from index', i + 1), call(p, 'Get value at index', i + 1)) for i in range(n)]
            if n:
                call(p, 'Remove points between', 0, len(y) / SR + 1)
                for a, b in pontos:
                    osc = treme * np.sin(2 * np.pi * 6.6 * a + .7 * np.sin(2 * np.pi * 1.3 * a))
                    call(p, 'Add point', a, b * 2 ** ((s + osc) / 12))
                call([p, m], 'Replace pitch tier')
        if r != 1:
            d = call('Create DurationTier', 'd', 0, len(y) / SR)
            call(d, 'Add point', 0, 1 / r)
            call([d, m], 'Replace duration tier')
        y = call(m, 'Get resynthesis (overlap-add)').values[0]
    y = y * 10 ** (t.get('ganho', 0) / 20)
    a, b = min(int(.008 * SR), len(y) // 4), min(int(.045 * SR), len(y) // 3)
    y[:a] *= np.linspace(0, 1, a)
    y[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 1.5      # o fim some sozinho, sem corte seco
    return y


def montar(receita, saida):
    import numpy as np
    import soundfile as sf
    voz, partes = ler(receita['voz']), []
    for t in receita['trechos']:
        if not 0 <= t['de'] < t['ate'] <= len(voz) / SR + .05:
            raise SystemExit(f"RECUSADO: trecho {t['de']} a {t['ate']} fora da tomada ({len(voz) / SR:.2f} s)")
        partes += [trecho(voz[int(t['de'] * SR):int(t['ate'] * SR)].copy(), t), np.zeros(int(t.get('pausa', .3) * SR))]
    z = np.concatenate(partes)
    with tempfile.TemporaryDirectory() as d:
        bruto = os.path.join(d, 'z.wav')
        sf.write(bruto, z * .5 / max(1e-9, np.abs(z).max()), SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', bruto, '-af',
                        f"highpass=f=70,loudnorm=I={receita.get('lufs', -19)}:TP=-1.5:LRA=20",
                        '-ar', str(SR), '-c:a', 'pcm_s16le', saida], check=True)
    return len(z) / SR


def testar():
    import numpy as np
    import soundfile as sf
    import parselmouth as pm
    with tempfile.TemporaryDirectory() as d:
        t = np.arange(2 * SR) / SR
        x = sum(np.sin(2 * np.pi * 200 * k * t) / k for k in range(1, 9)) * .1
        e, s = os.path.join(d, 'e.wav'), os.path.join(d, 's.wav')
        sf.write(e, x, SR)
        dur = montar({'voz': e, 'trechos': [{'de': 0, 'ate': 1, 'ritmo': .8, 'tom': -2, 'pausa': 1.2},
                                            {'de': 1, 'ate': 2, 'pausa': .2}]}, s)
        assert abs(dur - (1.25 + 1.2 + 1 + .2)) < .03, dur
        y, _ = sf.read(s)
        f = pm.Sound(y[int(.2 * SR):int(1.0 * SR)], SR).to_pitch(.01, 75, 500).selected_array['frequency']
        assert abs(np.median(f[f > 0]) - 200 * 2 ** (-2 / 12)) < 3, np.median(f[f > 0])
        assert np.abs(y[int(1.4 * SR):int(2.3 * SR)]).max() < .001, 'a pausa tem som'
        try:
            montar({'voz': e, 'trechos': [{'de': 1, 'ate': 9}]}, s)
            raise AssertionError('devia recusar trecho fora da tomada')
        except SystemExit:
            pass
    print('pausa.py: 4 de 4 conferências passaram')


if __name__ == '__main__':
    if sys.argv[1:] == ['--testar']:
        testar()
    elif len(sys.argv) == 3:
        with open(sys.argv[1], encoding='utf-8') as f:
            print(sys.argv[2], round(montar(json.load(f), sys.argv[2]), 2), 's')
    else:
        raise SystemExit(__doc__)
