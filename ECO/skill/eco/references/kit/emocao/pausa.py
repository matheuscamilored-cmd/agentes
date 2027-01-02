#!/usr/bin/env python3
"""pausa.py receita.json SAIDA.wav   |   pausa.py --testar

Medo, suspense e choro (ECO 9.2.5 a 9.2.7). Recorta a fala em trechos e refaz a pausa, o ritmo, o tom e o volume de
cada um. O que fica entre os trechos vira silêncio: nem suspiro, nem ofego. Só o choro aceita UMA fungada de nariz.
NÃO FAZ TREMOR (regra do Matheus, 02/01/2027: "zero nada tremendo"): receita com "treme" é recusada.

{"voz": "tomada.wav", "lufs": -19, "trechos": [
  {"de": 0.8, "ate": 1.7, "ritmo": 0.93, "tom": -1, "ganho": -1, "pausa": 0.9, "fmin": 60, "fmax": 650}]}

de, ate  segundos na tomada          ritmo  abaixo de 1 = mais devagar      tom  semitons (negativo = mais grave)
ganho    dB                          pausa  silêncio depois, em segundos       some segundos do fim sumindo (padrão 0,045)
fmin, fmax  faixa da voz: narrador grave 50 e 300; mulher jovem 140 e 750
funga    ["fungada.wav", -11]  só no choro, uma na fala inteira: o arquivo e quantos dB em relação à voz
Na receita: "lufs" (padrão -19).

O volume é UM ganho fixo para a fala inteira: sem corte de grave, sem compressor e sem nivelador (ECO 9.2.8). Trecho só com de, ate e pausa
sai com o som exato da gravação.
EM REVISÃO (02/01/2027): "ritmo" e "tom" remontam a voz, e são suspeitos do "eco robotizado" que o Matheus ouviu (ECO 9.2.7).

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
    """ritmo e tom de um pedaço, pela voz da própria pessoa (Praat, overlap-add)"""
    import numpy as np
    import parselmouth as pm
    from parselmouth.praat import call
    r, s = t.get('ritmo', 1), t.get('tom', 0)
    if r != 1 or s:
        m = call(pm.Sound(y, SR), 'To Manipulation', .01, t.get('fmin', 60), t.get('fmax', 650))
        if s:
            p = call(m, 'Extract pitch tier')
            n = call(p, 'Get number of points')
            pontos = [(call(p, 'Get time from index', i + 1), call(p, 'Get value at index', i + 1)) for i in range(n)]
            if n:
                call(p, 'Remove points between', 0, len(y) / SR + 1)
                for a, b in pontos:
                    call(p, 'Add point', a, b * 2 ** (s / 12))
                call([p, m], 'Replace pitch tier')
        if r != 1:
            d = call('Create DurationTier', 'd', 0, len(y) / SR)
            call(d, 'Add point', 0, 1 / r)
            call([d, m], 'Replace duration tier')
        y = call(m, 'Get resynthesis (overlap-add)').values[0]
    y = y * 10 ** (t.get('ganho', 0) / 20)
    a, b = min(int(.008 * SR), len(y) // 4), min(int(t.get('some', .045) * SR), len(y) // 3)
    y[:a] *= np.linspace(0, 1, a)
    y[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 1.5      # o fim some sozinho, sem corte seco
    return y


def forca(y):
    """volume da parte que soa, sem contar o silêncio"""
    import numpy as np
    return 20 * np.log10(np.sqrt((y[np.abs(y) > np.abs(y).max() * .05] ** 2).mean()) + 1e-9)


def silencio(t, nivel):
    """a pausa depois do trecho; no choro, com a fungada de nariz dentro"""
    import numpy as np
    p = np.zeros(int(t.get('pausa', .3) * SR))
    if t.get('funga'):
        s = ler(t['funga'][0])
        k = np.where(np.abs(s) > np.abs(s).max() * .06)[0]
        s = s[max(0, k[0] - 480):k[-1] + 960]
        s = s * 10 ** ((nivel + t['funga'][1] - forca(s)) / 20)
        b = min(2880, len(s) // 2)
        s[:min(480, b)] *= np.linspace(0, 1, min(480, b))
        s[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
        i = int(.14 * SR)
        p = np.r_[p, np.zeros(max(0, i + len(s) + int(.1 * SR) - len(p)))]
        p[i:i + len(s)] += s
    return p


def volume(z):
    """volume da fala em LUFS, medido pelo ffmpeg"""
    import re
    import numpy as np
    import soundfile as sf
    pico = max(1e-9, np.abs(z).max())
    with tempfile.TemporaryDirectory() as d:
        sf.write(os.path.join(d, 'z.wav'), (z * .5 / pico).astype('float32'), SR, subtype='FLOAT')
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', os.path.join(d, 'z.wav'), '-af', 'ebur128', '-f', 'null', '-'],
                           capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]) + 20 * np.log10(pico / .5)


def montar(receita, saida):
    import numpy as np
    import soundfile as sf
    if any(t.get('treme') for t in receita['trechos']):
        raise SystemExit('RECUSADO: "treme" na receita. Voz da casa não leva tremor (ECO 9.2.7); se ela já veio tremida, use o firme.py')
    if sum(bool(t.get('funga')) for t in receita['trechos']) > 1:
        raise SystemExit('RECUSADO: mais de uma fungada na fala (ECO 9.2.7)')
    voz, partes = ler(receita['voz']), []
    nivel = forca(voz)
    for t in receita['trechos']:
        if not 0 <= t['de'] < t['ate'] <= len(voz) / SR + .05:
            raise SystemExit(f"RECUSADO: trecho {t['de']} a {t['ate']} fora da tomada ({len(voz) / SR:.2f} s)")
        partes += [trecho(voz[int(t['de'] * SR):int(t['ate'] * SR)].copy(), t), silencio(t, nivel)]
    z = np.concatenate(partes)
    z = z * 10 ** ((receita.get('lufs', -19) - volume(z)) / 20)
    z *= min(1, .89 / max(1e-9, np.abs(z).max()))
    sf.write(saida, z, SR, subtype='PCM_24')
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
        f = os.path.join(d, 'f.wav')
        sf.write(f, np.random.default_rng(1).normal(0, .05, SR // 4), SR)
        montar({'voz': e, 'trechos': [{'de': 0, 'ate': 1, 'pausa': .6, 'funga': [f, -11]}, {'de': 1, 'ate': 2}]}, s)
        y, _ = sf.read(s)
        dif = forca(y[int(1.18 * SR):int(1.33 * SR)]) - forca(y[int(.2 * SR):int(.8 * SR)])
        assert -14 < dif < -8, f'fungada a {dif:.1f} dB da voz'
        for ruim in ([{'de': 1, 'ate': 9}], [{'de': 0, 'ate': 1, 'treme': .3}],
                     [{'de': 0, 'ate': 1, 'funga': [f, -11]}, {'de': 1, 'ate': 2, 'funga': [f, -11]}]):
            try:
                montar({'voz': e, 'trechos': ruim}, s)
            except SystemExit:
                continue
            raise AssertionError(f'devia recusar {ruim}')
        g = sum(np.sin(2 * np.pi * 65 * k * t) / k for k in range(1, 30)) * .1
        sf.write(e, g, SR, subtype='FLOAT')
        montar({'voz': e, 'trechos': [{'de': 0, 'ate': 2, 'pausa': 0}]}, s)
        y, _ = sf.read(s)
        m = slice(SR // 2, SR)
        assert np.corrcoef(y[m], g[m])[0, 1] > .99999, 'só a pausa não pode mudar o som da voz'
    print('pausa.py: 8 de 8 conferências passaram')


if __name__ == '__main__':
    if sys.argv[1:] == ['--testar']:
        testar()
    elif len(sys.argv) == 3:
        with open(sys.argv[1], encoding='utf-8') as f:
            print(sys.argv[2], round(montar(json.load(f), sys.argv[2]), 2), 's')
    else:
        raise SystemExit(__doc__)
